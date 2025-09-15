from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import schemas, crud
from app.database import SessionLocal

router = APIRouter(prefix="/orders", tags=["Orders"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.Order)
def create_order(order: schemas.OrderCreate, db: Session = Depends(get_db)):
    return crud.orders.create_order(db, order)

@router.get("/{user_id}", response_model=list[schemas.Order])
def get_user_orders(user_id: int, db: Session = Depends(get_db)):
    return crud.orders.get_orders(db, user_id)

