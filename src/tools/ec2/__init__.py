from fastmcp import FastMCP
from . import list_ec2

def register_ec2_tools(mcp: FastMCP) -> None:
    list_ec2.register(mcp)