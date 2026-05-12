from datetime import UTC, datetime, timedelta
from typing import Literal

import jwt
from fastapi import Header, HTTPException

from app.settings import settings

Role = Literal["admin", "editor", "viewer"]


def create_access_token(
    role: Role, subject: str = "test-user", expires_minutes: int | None = None
) -> str:
    ttl = expires_minutes if expires_minutes is not None else settings.access_token_minutes
    now = datetime.now(UTC)
    payload = {
        "sub": subject,
        "role": role,
        "iat": now,
        "nbf": now,
        "exp": now + timedelta(minutes=ttl),
        "iss": "aec-app",
        "aud": "aec-app-api",
    }
    return jwt.encode(payload, settings.jwt_secret_key, algorithm=settings.jwt_algorithm)


def _role_from_authorization(authorization: str | None) -> Role:
    if not authorization:
        raise HTTPException(status_code=401, detail="Missing credentials")
    scheme, _, token = authorization.partition(" ")
    if scheme.lower() != "bearer" or not token:
        raise HTTPException(status_code=401, detail="Invalid authorization header")
    try:
        payload = jwt.decode(
            token,
            settings.jwt_secret_key,
            algorithms=[settings.jwt_algorithm],
            audience='aec-app-api',
            issuer='aec-app',
            options={'require': ['exp', 'iat', 'nbf', 'sub', 'role', 'iss', 'aud']},
        )
    except jwt.InvalidTokenError as exc:
        raise HTTPException(status_code=401, detail="Invalid token") from exc
    role = payload.get('role')
    if role not in {'admin', 'editor', 'viewer'}:
        raise HTTPException(status_code=401, detail="Invalid token role")
    return role


def require_role(authorization: str | None = Header(default=None)) -> Role:
    return _role_from_authorization(authorization)


def require_write_role(role: Role) -> None:
    if role not in {"admin", "editor"}:
        raise HTTPException(status_code=403, detail="Forbidden")


def require_admin_role(role: Role) -> None:
    if role != "admin":
        raise HTTPException(status_code=403, detail="Forbidden")
