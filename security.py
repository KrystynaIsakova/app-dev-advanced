import os
import secrets

from dotenv import load_dotenv
from fastapi import Security, HTTPException
from fastapi.security import APIKeyHeader

load_dotenv()

SERVICE_API_KEYS = os.getenv("SERVICE_API_KEYS").split(',')

if not SERVICE_API_KEYS:
    raise RuntimeError("SERVICE_API_KEY is not configured")


api_key_header = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)


def verify_api_key(api_key: str | None = Security(api_key_header)):
    if api_key not in SERVICE_API_KEYS:
        raise HTTPException(
            status_code=401,
            detail="Missin API credentials or invalid API key"
        )
    return api_key