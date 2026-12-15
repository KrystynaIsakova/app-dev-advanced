import os
import secrets

from dotenv import load_dotenv
from fastapi import Security, HTTPException
from fastapi.security import APIKeyHeader
import time

MAX_REQUESTS = 3
WINDOW_SECONDS = 60

request_counts = {}
current_window = int(time.monotonic() // WINDOW_SECONDS)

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

def check_rate_limit(client_id):

    global current_window

    window = int(time.monotonic() // WINDOW_SECONDS)

    if window != current_window:
        request_counts.clear()
        current_window = window

    count = request_counts.get(client_id, 0)

    if count >= MAX_REQUESTS:
        raise HTTPException(
            status_code=429,
            detail="Too many requests"
        )

    request_counts[client_id] = count + 1