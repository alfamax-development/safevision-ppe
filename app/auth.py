# app/auth.py

from fastapi import Request, HTTPException, status
from fastapi.responses import RedirectResponse
from itsdangerous import URLSafeSerializer
import os

# Basit bir secret key (production'da env'den alman lazım)
SECRET_KEY = os.getenv("SAFEVISION_SECRET", "changeme-safevision-secret")
serializer = URLSafeSerializer(SECRET_KEY, salt="safevision-session")

# Demo kullanıcı bilgileri (ileride DB / LDAP vs.)
USERNAME = os.getenv("SAFEVISION_USER", "admin")
PASSWORD = os.getenv("SAFEVISION_PASS", "admin123")


def create_session(username: str) -> str:
    return serializer.dumps({"username": username})


def verify_session(token: str) -> str | None:
    try:
        data = serializer.loads(token)
        return data.get("username")
    except Exception:
        return None


async def require_login(request: Request):
    token = request.cookies.get("sv_session")
    username = verify_session(token) if token else None
    if not username:
        # login sayfasına yönlendir
        raise HTTPException(
            status_code=status.HTTP_303_SEE_OTHER,
            detail="Login required",
            headers={"Location": "/login"},
        )
    # downstream route'lar için request.state.user
    request.state.user = username
    return username

