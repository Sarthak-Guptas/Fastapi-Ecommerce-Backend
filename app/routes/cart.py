from fastapi import APIRouter, Depends, Form
from sqlalchemy.orm import Session
from app import schemas, crud
from app.database import SessionLocal

router = APIRouter(prefix="/cart", tags=["Cart API"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.Cart)
def add_item(
    product_id: int = Form(...),
    quantity: int = Form(...),
    user_id: int = Form(1),  # Hardcoded for now
    db: Session = Depends(get_db)
):
    cart = schemas.CartCreate(product_id=product_id, quantity=quantity, user_id=user_id)
    return crud.cart.add_to_cart(db, cart)

@router.get("/{user_id}", response_model=list[schemas.Cart])
def get_user_cart(user_id: int, db: Session = Depends(get_db)):
    return crud.cart.get_cart(db, user_id)

@router.delete("/{cart_id}")
def delete_cart_item(cart_id: int, db: Session = Depends(get_db)):
    return crud.cart.remove_from_cart(db, cart_id)

