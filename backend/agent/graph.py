from langgraph.graph import StateGraph, END
from .state import AgentState
from .nodes import router_node, search_node, summarize_node, answer_node


def should_search(state: AgentState) -> str:
    """條件邊：根據 router 的決策選擇下一個節點"""
    if state.get("needs_search"):
        return "search"
    return "answer"


def build_graph() -> StateGraph:
    """建構 LangGraph 工作流程"""
    workflow = StateGraph(AgentState)

    # 加入節點
    workflow.add_node("router", router_node)
    workflow.add_node("search", search_node)
    workflow.add_node("summarize", summarize_node)
    workflow.add_node("answer", answer_node)

    # 設定進入點
    workflow.set_entry_point("router")

    # 條件邊：router → search 或 answer
    workflow.add_conditional_edges(
        "router",
        should_search,
        {
            "search": "search",
            "answer": "answer",
        }
    )

    # 固定邊
    workflow.add_edge("search", "summarize")
    workflow.add_edge("summarize", "answer")
    workflow.add_edge("answer", END)

    return workflow.compile()


# 全域 graph 實例
agent_graph = build_graph()
