import uuid
import logging
import traceback
from flask import Blueprint, request, jsonify
from agent import agent_graph

logger = logging.getLogger(__name__)

chat_bp = Blueprint("chat", __name__)

# 簡單的 in-memory session 儲存 (production 應改用 Redis/DB)
sessions: dict[str, list[dict]] = {}


@chat_bp.post("/api/chat")
def chat():
    """
    接收使用者問題，執行 LangGraph agent，回傳回覆與推理步驟
    Request body: { "question": "...", "session_id": "..." (optional) }
    """
    data = request.get_json()
    if not data or "question" not in data:
        return jsonify({"error": "缺少 question 參數"}), 400

    question = data["question"].strip()
    if not question:
        logger.warning("收到空問題的請求")
        return jsonify({"error": "問題不能為空"}), 400

    # Session 管理
    session_id = data.get("session_id") or str(uuid.uuid4())
    history = sessions.get(session_id, [])
    
    logger.info(f"Session {session_id} 收到問題: {question}")

    # 執行 LangGraph
    try:
        initial_state = {
            "question": question,
            "messages": history.copy(),
            "sources": [],
            "thought_steps": [],
            "needs_search": False,
            "final_answer": "",
            "search_query": None,
            "session_id": session_id,
        }

        logger.debug(f"開始執行 agent_graph.invoke，session: {session_id}")
        result = agent_graph.invoke(initial_state)
        logger.info(f"Agent 執行完成，session: {session_id}")

        # 更新 session 歷史
        sessions[session_id] = result.get("messages", history)

        return jsonify({
            "session_id": session_id,
            "answer": result.get("final_answer", ""),
            "sources": result.get("sources", []),
            "thought_steps": result.get("thought_steps", []),
            "needs_search": result.get("needs_search", False),
        })

    except Exception as e:
        logger.error(f"Agent 執行失敗：{str(e)}\n{traceback.format_exc()}")
        return jsonify({"error": f"Agent 執行失敗：{str(e)}"}), 500


@chat_bp.get("/api/history/<session_id>")
def get_history(session_id: str):
    """取得對話歷史"""
    history = sessions.get(session_id, [])
    return jsonify({"session_id": session_id, "messages": history})


@chat_bp.delete("/api/history/<session_id>")
def clear_history(session_id: str):
    """清除對話歷史"""
    sessions.pop(session_id, None)
    return jsonify({"message": "已清除對話歷史"})


@chat_bp.get("/api/sessions")
def list_sessions():
    """列出所有 session（開發用）"""
    return jsonify({
        "sessions": [
            {"session_id": sid, "message_count": len(msgs)}
            for sid, msgs in sessions.items()
        ]
    })
