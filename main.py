from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from models import Cat
from db import load_database

DATABASE = load_database()
app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
def home(request: Request) -> HTMLResponse:
    cats = DATABASE.get_all()
    cats_count = len(cats)
    return templates.TemplateResponse(
        request=request, 
        name="index.html", 
        context={"cats_count": cats_count, "cats": cats}
    )

@app.get("/info", response_class=HTMLResponse)
def info(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(request=request, name="info.html")    

@app.get("/new", response_class=HTMLResponse)
def new_cat(request: Request):
    return templates.TemplateResponse(request=request, name="new_cat.html")

@app.post("/new")
def create_cat(
    name: str = Form(...),
    photo: str = Form(...),
    age: int = Form(...)
):
    all_cats = DATABASE.get_all()
    new_id = max(c.id for c in all_cats) + 1 if all_cats else 1
    new = Cat(id=new_id, name=name, photo=photo, age=age)
    DATABASE.add_cat(new)
    return RedirectResponse(url="/", status_code=303)

@app.get("/{id}", response_class=HTMLResponse)
def cat_detail(request: Request, id: int) -> HTMLResponse:
    cat = DATABASE.get_by_id(id)
    if not cat:
        raise HTTPException(status_code=404, detail="Котика не знайдено")
    return templates.TemplateResponse(
        request=request, 
        name="cat.html", 
        context={"cat_id": id, "cat": cat}
    )





