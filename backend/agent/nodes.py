import os
import json
import logging
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from .state import AgentState, Source, ThoughtStep
from .tools import get_search_tool
from dotenv import load_dotenv

logger = logging.getLogger(__name__)

load_dotenv()

llm = ChatOpenAI(
    model="gpt-4o",
    temperature=0.3,
    api_key=os.getenv("OPENAI_API_KEY"),
)

ROUTER_SYSTEM = """你是一個智慧助理的決策器。
根據使用者的問題，判斷是否需要搜尋最新網路資訊。

如果問題需要最新時事、特定事實、近期資料，回覆 JSON:
{"needs_search": true, "search_query": "優化後的搜尋關鍵字"}

如果問題是一般知識、閒聊、或對話歷史中已有答案，回覆 JSON:
{"needs_search": false, "search_query": null}

只回覆 JSON，不要其他文字。"""

SUMMARIZE_SYSTEM = """你是一個資訊整理專家。
根據以下搜尋結果，用繁體中文整理出重點摘要。
每個來源用一段話說明其主要內容，條列重點，讓使用者快速掌握資訊。"""

ANSWER_SYSTEM = """你是一個友善、專業的個人 AI 助理，具備以下能力：
1. 自動搜尋網路資訊並整理摘要
2. 多步驟推理，回答複雜問題
3. 記憶對話歷史，回答後續問題

使用繁體中文回答，語氣自然、清晰。
如果有搜尋結果，請整合資訊並列出重點。
如果引用了某個來源，可使用 [來源名稱] 標注。"""


def router_node(state: AgentState) -> dict:
    """判斷是否需要搜尋網路"""
    question = state["question"]
    messages = state.get("messages", [])

    # 建構歷史訊息上下文
    history_text = ""
    if messages:
        recent = messages[-6:]  # 最近3輪對話
        history_text = "\n".join(
            [f"{m['role'].upper()}: {m['content']}" for m in recent]
        )

    prompt = f"""對話歷史（最近幾輪）：
{history_text if history_text else "（無歷史）"}

當前問題：{question}"""

    response = llm.invoke([
        SystemMessage(content=ROUTER_SYSTEM),
        HumanMessage(content=prompt)
    ])
    logger.info(f"[Router Node] LLM 回應: {response.content}")

    try:
        result = json.loads(response.content)
        needs_search = result.get("needs_search", False)
        search_query = result.get("search_query")
    except (json.JSONDecodeError, AttributeError):
        needs_search = True
        search_query = question

    step_detail = f"搜尋關鍵字：「{search_query}」" if needs_search else "使用既有知識回答"

    return {
        "needs_search": needs_search,
        "search_query": search_query,
        "thought_steps": [ThoughtStep(
            step="🔍 分析問題",
            detail=f"需要搜尋網路資訊。{step_detail}" if needs_search else f"直接回答，{step_detail}"
        )],
    }


def search_node(state: AgentState) -> dict:
    """執行網路搜尋"""
    query = state.get("search_query") or state["question"]
    search_tool = get_search_tool()

    logger.info(f"[Search Node] 執行網頁搜尋，關鍵字: '{query}'")

    try:
        results = search_tool.invoke(query)
    except Exception as e:
        logger.error(f"[Search Node] 搜尋失敗: {str(e)}")
        return {
            "sources": [],
            "thought_steps": [ThoughtStep(step="⚠️ 搜尋失敗", detail=str(e))],
        }

    sources: list[Source] = []
    for r in results:
        sources.append(Source(
            title=r.get("title", "無標題"),
            url=r.get("url", ""),
            snippet=r.get("content", "")[:300],
        ))

    return {
        "sources": sources,
        "thought_steps": [ThoughtStep(
            step="🌐 網路搜尋",
            detail=f"找到 {len(sources)} 筆資料：{', '.join(s['title'][:20] for s in sources[:3])}..."
        )],
    }


def summarize_node(state: AgentState) -> dict:
    """整理並摘要搜尋結果"""
    sources = state.get("sources", [])
    if not sources:
        return {"thought_steps": [ThoughtStep(step="📋 整理結果", detail="無搜尋結果可整理")]}

    sources_text = "\n\n".join([
        f"【來源 {i+1}】{s['title']}\n網址：{s['url']}\n內容：{s['snippet']}"
        for i, s in enumerate(sources)
    ])

    response = llm.invoke([
        SystemMessage(content=SUMMARIZE_SYSTEM),
        HumanMessage(content=f"問題：{state['question']}\n\n搜尋結果：\n{sources_text}")
    ])

    return {
        "thought_steps": [ThoughtStep(
            step="📋 整理摘要",
            detail=f"已整理 {len(sources)} 個來源的資訊"
        )],
        # 將摘要暫存在 state，後續 answer_node 使用
        "search_summary": response.content,
    }


def answer_node(state: AgentState) -> dict:
    """生成最終回覆"""
    question = state["question"]
    messages = state.get("messages", [])
    sources = state.get("sources", [])
    search_summary = state.get("search_summary", "")

    # 建構對話歷史
    lc_messages = [SystemMessage(content=ANSWER_SYSTEM)]
    for m in messages[-8:]:  # 最近4輪
        if m["role"] == "user":
            lc_messages.append(HumanMessage(content=m["content"]))
        elif m["role"] == "assistant":
            lc_messages.append(AIMessage(content=m["content"]))

    # 加入當前問題（含搜尋摘要）
    user_content = question
    if search_summary:
        user_content += f"\n\n[已搜尋到以下資訊，請整合後回答]\n{search_summary}"

    lc_messages.append(HumanMessage(content=user_content))

    response = llm.invoke(lc_messages)
    answer = response.content

    return {
        "final_answer": answer,
        "thought_steps": [ThoughtStep(step="✅ 生成回覆", detail="已完成回覆")],
        "messages": [
            {"role": "user", "content": question},
            {"role": "assistant", "content": answer},
        ],
    }
