from fastmcp import FastMCP
from typing import Any, Dict
from ...clients import get_client
from ...config import settings
from ...errors import handle_aws_error

def register(mcp: FastMCP) -> None:
    
    @mcp.tool(
        name="list_lambda_functions",
        description="List AWS Lambda functions in the configured AWS account."
    )
    def list_lambda_functions(region: str | None = None) -> Dict[str, Any]:
        """
        List AWS Lambda functions in a region.
        """
        try:
            region = region or settings.aws_region
            lambda_client = get_client(
                "lambda",
                region
            )

            paginator = lambda_client.get_paginator("list_functions")

            functions = []

            for page in paginator.paginate():
                for fn in page.get("Functions", []):
                    functions.append(
                        {
                            "name": fn.get("FunctionName"),
                            "runtime": fn.get("Runtime"),
                            "handler": fn.get("Handler"),
                            "last_modified": fn.get("LastModified"),
                            "timeout": fn.get("Timeout"),
                            "memory_size": fn.get("MemorySize"),
                        }
                    )

            return {
                "success": True,
                "region": region,
                "functions": functions,
            }

        except Exception as error:
            return handle_aws_error(error)