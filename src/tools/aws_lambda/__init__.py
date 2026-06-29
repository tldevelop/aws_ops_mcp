from fastmcp import FastMCP
from . import list_lambda

def register_lambda_tools(mcp: FastMCP) -> None:
    list_lambda.register(mcp)