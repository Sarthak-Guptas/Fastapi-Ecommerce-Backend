from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


# User Schemas
class UserBase(BaseModel):
    username: str
    email: str

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    class Config:
        orm_mode = True


# Product Schemas
class ProductBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float

class ProductCreate(ProductBase):
    pass

class Product(ProductBase):
    id: int
    class Config:
        orm_mode = True


# Cart Schemas
class CartBase(BaseModel):
    product_id: int
    quantity: int

class CartCreate(CartBase):
    user_id: int

class Cart(CartBase):
    id: int
    user_id: int
    class Config:
        orm_mode = True


# Order Schemas
class OrderBase(BaseModel):
    total_amount: float

class OrderCreate(OrderBase):
    user_id: int

class Order(OrderBase):
    id: int
    user_id: int
    created_at: datetime
    class Config:
        orm_mode = True

