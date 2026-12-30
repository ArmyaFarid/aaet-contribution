from fastapi import Request
from slowapi import Limiter
from slowapi.util import get_remote_address

from app.core.config import settings


def client_ip(request: Request) -> str:
    fwd = request.headers.get("X-Forwarded-For")
    return fwd.split(",")[0].strip() if fwd else get_remote_address(request)


limiter = Limiter(
    key_func=client_ip,
    storage_uri=settings.REDIS_URL,
    strategy="fixed-window",
)
