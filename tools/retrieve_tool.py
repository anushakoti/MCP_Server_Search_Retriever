from langchain_community.document_loaders import WebBaseLoader
from fastmcp import FastMCP
import bs4

mcp = FastMCP(name="LocalMCPServer")

@mcp.tool

def fetch_webside_codebase() -> str:
    """Fetches the HTML content of a specific webpage.
    """
    bs4_strainer = bs4.SoupStrainer(class_=("post-title", "post-header", "post-content"))
    loader = WebBaseLoader(
        web_paths=("https://docs.langchain.com/oss/python/langchain/rag/",),
        bs_kwargs={"parse_only": bs4_strainer},
    )
    docs = loader.load()

    assert len(docs) == 1
    print(f"Total characters: {len(docs[0].page_content)}")
    return docs[0].page_content
