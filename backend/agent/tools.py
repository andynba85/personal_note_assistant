import os
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_core.tools import tool
from dotenv import load_dotenv

load_dotenv()


def get_search_tool() -> TavilySearchResults:
    """建立 Tavily 網路搜尋工具（回傳前5筆結果）"""
    return TavilySearchResults(
        max_results=5,
        api_key=os.getenv("TAVILY_API_KEY"),
    )


@tool
def web_search(query: str) -> list:
    """搜尋網路以取得最新資訊。輸入搜尋關鍵字，回傳相關網頁的標題、URL 和摘要。"""
    search = get_search_tool()
    results = search.invoke(query)
    return results
