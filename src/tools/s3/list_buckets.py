from fastmcp import FastMCP
from typing import Any, Dict
from ...clients import get_client
from ...errors import handle_aws_error

def register(mcp: FastMCP) -> None:

    @mcp.tool(
        name="list_s3_buckets",
        description="List S3 buckets in the configured AWS account."
    )
    def list_s3_buckets() -> Dict[str, Any]:
        """
        List all S3 buckets available to the configured AWS identity.
        """

        try:
            s3 = get_client("s3")
            response = s3.list_buckets()

            return {
                "success": True,
                "buckets": [
                    {
                        "name": bucket["Name"],
                        "creation_date": bucket["CreationDate"].isoformat(),
                    }
                    for bucket in response.get("Buckets", [])
                ],
            }
        except Exception as error:
            return handle_aws_error(error)