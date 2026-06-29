import boto3
from functools import lru_cache
from .config import settings

@lru_cache(maxsize=16)
def get_session(region: str | None = None):
    region = region or settings.aws_region

    session_kwargs = {
        "region_name": region
    }

    if settings.aws_profile:
        session_kwargs["profile_name"] = settings.aws_profile

    return boto3.Session(**session_kwargs)


def get_client(service_name: str, region: str | None = None):
    session = get_session(region)

    return session.client(
        service_name
    )