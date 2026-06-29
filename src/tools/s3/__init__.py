from fastmcp import FastMCP
from . import list_buckets

def register_s3_tools(mcp: FastMCP) -> None:
    list_buckets.register(mcp)