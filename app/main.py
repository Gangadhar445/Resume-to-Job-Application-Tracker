from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from starlette.middleware.sessions import SessionMiddleware

from fastapi.templating import Jinja2Templates

from app.database import Base, engine

import app.models

from app.routes.auth import router as auth_router

from app.routes.jobs import router as jobs_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Resume Job Tracker",
    version="1.0.0"
)

app.add_middleware(
    SessionMiddleware,
    secret_key="change_this_secret_key"
)

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

templates = Jinja2Templates(
    directory="app/templates"
)

app.include_router(auth_router)

app.include_router(jobs_router)