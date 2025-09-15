from sqlalchemy.orm import Session
from app import models, schemas

def add_to_cart(db: Session, cart: schemas.CartCreate):
    db_cart = models.Cart(**cart.dict())
    db.add(db_cart)
    db.commit()
    db.refresh(db_cart)
    return db_cart

def get_cart(db: Session, user_id: int):
    return db.query(models.Cart).filter(models.Cart.user_id == user_id).all()

def remove_from_cart(db: Session, cart_id: int):
    db_item = db.query(models.Cart).filter(models.Cart.id == cart_id).first()
    if db_item:
        db.delete(db_item)
        db.commit()
    return db_item
