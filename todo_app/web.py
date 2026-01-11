from fastapi import FastAPI, Request, Form, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import os

# 기존 DB 로직 재사용
from . import database

app = FastAPI()

# 템플릿 설정
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    todos = database.get_todos()
    return templates.TemplateResponse("index.html", {"request": request, "todos": todos})

@app.post("/add")
async def add_todo(task: str = Form(...), category: str = Form("General")):
    database.add_todo(task, category)
    return RedirectResponse(url="/", status_code=status.HTTP_303_SEE_OTHER)

@app.post("/complete/{index}")
async def complete_todo(index: int):
    database.complete_todo(index)
    return RedirectResponse(url="/", status_code=status.HTTP_303_SEE_OTHER)

@app.post("/delete/{index}")
async def delete_todo(index: int):
    database.delete_todo(index)
    return RedirectResponse(url="/", status_code=status.HTTP_303_SEE_OTHER)
