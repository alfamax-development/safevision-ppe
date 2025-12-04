# app/main.py

from fastapi import FastAPI, Request, Form, Depends
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette import status

from .auth import USERNAME, PASSWORD, create_session, require_login

app = FastAPI(title="SafeVision PPE Portal")

# Statik dosyalar (CSS vs.)
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Template engine
templates = Jinja2Templates(directory="app/templates")


@app.get("/", response_class=HTMLResponse)
async def root(request: Request):
    # ana sayfa -> login'e yönlendir
    return RedirectResponse(url="/login", status_code=status.HTTP_302_FOUND)


@app.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse(
        "login.html",
        {"request": request, "error": None},
    )


@app.post("/login", response_class=HTMLResponse)
async def login(
    request: Request,
    username: str = Form(...),
    password: str = Form(...),
):
    if username == USERNAME and password == PASSWORD:
        token = create_session(username)
        response = RedirectResponse(
            url="/dashboard", status_code=status.HTTP_303_SEE_OTHER
        )
        # Cookie 1 gün geçerli olsun
        response.set_cookie(
            "sv_session",
            token,
            max_age=60 * 60 * 24,
            httponly=True,
            secure=False,  # prod'da True + HTTPS
            samesite="lax",
        )
        return response

    # Hatalı giriş
    return templates.TemplateResponse(
        "login.html",
        {
            "request": request,
            "error": "Kullanıcı adı veya şifre hatalı.",
        },
    )


@app.get("/logout")
async def logout():
    response = RedirectResponse(url="/login", status_code=status.HTTP_303_SEE_OTHER)
    response.delete_cookie("sv_session")
    return response


@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard(request: Request, user: str = Depends(require_login)):
    # Şimdilik sadece basit bir placeholder.
    # Sonra buraya kameraları, YOLO eventlerini vs. koyacağız.
    return templates.TemplateResponse(
        "dashboard.html",
        {
            "request": request,
            "username": user,
        },
    )

