from fastmcp import FastMCP
from .s3 import register_s3_tools
from .aws_lambda import register_lambda_tools
from .ec2 import register_ec2_tools

def register_tools(mcp: FastMCP) -> None:
    register_s3_tools(mcp)
    register_lambda_tools(mcp)
    register_ec2_tools(mcp)