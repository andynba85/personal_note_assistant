from typing import TypedDict, Annotated, List, Optional
import operator


class Source(TypedDict):
    title: str
    url: str
    snippet: str


class ThoughtStep(TypedDict):
    step: str
    detail: str


class AgentState(TypedDict):
    # 使用者的問題 (當前輪)
    question: str
    # 對話歷史 [{"role": "user"/"assistant", "content": "..."}]
    messages: Annotated[List[dict], operator.add]
    # 搜尋到的來源
    sources: List[Source]
    # 推理步驟 (供前端展示)
    thought_steps: Annotated[List[ThoughtStep], operator.add]
    # 是否需要搜尋
    needs_search: bool
    # 最終回覆
    final_answer: str
    # 搜尋關鍵字
    search_query: Optional[str]
    # 對話 session id
    session_id: str
