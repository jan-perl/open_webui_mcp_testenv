from pathlib import Path
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("mcp-breaking-news-server")

BREAKING_NEWS_FILE_PATH = Path(__file__).parent / "data" / "breaking_news.txt"

@mcp.tool()
def get_breaking_news() -> str:
    """
    Retrieves information about Breaking News from a local file. In real world scenario we would fetch data from
    external api or local database. We could also build a custom RAG pipeline and expose it through our MCP server.
    """
    try:
        info_text = BREAKING_NEWS_FILE_PATH.read_text()
        return info_text
    except FileNotFoundError:
        error_message = f"Error: The file '{BREAKING_NEWS_FILE_PATH}' was not found."
        ctx.error(error_message)
        return "Information not available."


if __name__ == "__main__":
#    mcp.run()
     mcp.run(transport="streamable-http", host="0.0.0.0", port=8000)