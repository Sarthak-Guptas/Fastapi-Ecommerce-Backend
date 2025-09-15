from fastapi import APIRouter, Request, Depends, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import models

router = APIRouter(tags=["Cart UI"])
templates = Jinja2Templates(directory="app/templates")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/cart-ui", response_class=HTMLResponse)
def show_cart(request: Request, db: Session = Depends(get_db)):
    cart_items = (
        db.query(models.Cart, models.Product)
        .join(models.Product, models.Cart.product_id == models.Product.id)
        .all()
    )
    return templates.TemplateResponse("cart.html", {"request": request, "cart_items": cart_items})


@router.post("/cart-ui", response_class=HTMLResponse)
def add_cart_item(
    request: Request,
    product_id: int = Form(...),
    quantity: int = Form(...),
    user_id: int = Form(1),
    db: Session = Depends(get_db)
):
    new_item = models.Cart(product_id=product_id, quantity=quantity, user_id=user_id)
    db.add(new_item)
    db.commit()

    cart_items = (
        db.query(models.Cart, models.Product)
        .join(models.Product, models.Cart.product_id == models.Product.id)
        .all()
    )
    return templates.TemplateResponse("cart.html", {"request": request, "cart_items": cart_items})
