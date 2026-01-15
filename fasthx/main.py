from fastapi import FastAPI, Request, Header, Form
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.encoders import jsonable_encoder

from uuid import uuid4
from typing import Annotated, Union

app = FastAPI()

templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )

@app.get("/todos", response_class=HTMLResponse)
async def list_todos(request: Request, hx_request: Annotated[
    Union[str, None
    ], Header()] = None):
    if hx_request:
        return templates.TemplateResponse(
            request=request, name="todos.html", context={"todos":todos}
        )
    return JSONResponse(content=jsonable_encoder(todos))


# Todo Model

class TODO:
    def __init__(self, text:str):
        self.id = uuid4()
        self.text = text
        self.done = False

#In-memory storage for todos
todos = [{"id": "1234uuu", "text": "TODO # 1", "done": False}]



