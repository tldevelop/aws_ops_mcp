from fastmcp import FastMCP
from .config import settings
from .tools import register_tools

def create_server() -> FastMCP:
    mcp = FastMCP(
        name=settings.mcp_server_name,
        on_duplicate_tools="error"
    )

    register_tools(mcp)

    return mcp

def main():
    mcp = create_server()
    mcp.run()

if __name__ == "__main__":
    main()