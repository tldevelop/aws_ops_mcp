from botocore.exceptions import ClientError, NoCredentialsError, ProfileNotFound
from typing import Dict


def handle_aws_error(error: Exception) -> Dict[str, bool|str|None]:
    if isinstance(error, ClientError):
        return {
            "success": False,
            "error_type": "ClientError",
            "message": error.response.get("Error", {}).get("Message"),
            "code": error.response.get("Error", {}).get("Code"),
        }

    if isinstance(error, NoCredentialsError):
        return {
            "success": False,
            "error_type": "NoCredentialsError",
            "message": "AWS credentials were not found.",
        }

    if isinstance(error, ProfileNotFound):
        return {
            "success": False,
            "error_type": "ProfileNotFound",
            "message": str(error),
        }

    return {
        "success": False,
        "error_type": type(error).__name__,
        "message": str(error),
    }