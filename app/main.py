from fastapi import FastAPI, Depends, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from .database import Base, engine
from . import models
from app.routes import cart_ui
from .routes import users, products, cart, orders 
from dotenv import load_dotenv
import os

# Create tables
models.Base.metadata.create_all(bind=engine)

# Load environment variables
load_dotenv()

app = FastAPI(title=os.getenv("APP_NAME", "FastAPI Ecommerce"))

templates = Jinja2Templates(directory="app/templates")

app.include_router(users.router)
app.include_router(products.router)
app.include_router(cart.router)
app.include_router(orders.router)

# Include frontend (HTML) router
app.include_router(cart_ui.router)

@app.get("/", response_class=HTMLResponse)
def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})
