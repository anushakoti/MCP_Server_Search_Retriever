from duckduckgo_search import DDGS
from fastmcp import FastMCP
import json
import sys


mcp = FastMCP(name="LocalMCPServer")

@mcp.tool
def duckduckgo_search(query: str, max_results: int = 5) -> str:
    """
    Performs a web search using DuckDuckGo and returns JSON results.
    """
    # Debug logging: See what the LLM is actually searching for in your terminal
    print(f"DEBUG: Searching for query='{query}'", file=sys.stderr)

    try:
        results = []
        with DDGS() as ddgs:
            # region='wt-wt' means "world-wide"
            ddgs_gen = ddgs.text(query, region='wt-wt', safesearch='moderate', max_results=max_results)

            for r in ddgs_gen:
                results.append({
                    "title": r.get('title'),
                    "link": r.get('href'),
                    "snippet": r.get('body')
                })

        if not results:
            return "No results found."

        return json.dumps(results, indent=2)

    except Exception as e:
        error_msg = f"Search failed: {str(e)}"
        print(error_msg, file=sys.stderr)
        return error_msg
    
