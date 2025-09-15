Project: FastAPI E-Commerce Backend
Overview

This project is a backend system for an e-commerce application, built using FastAPI with SQLAlchemy for ORM and a PostgreSQL database. It provides basic CRUD functionality for managing products, categories, and users.

Tech Stack

FastAPI – Web framework for building APIs

SQLAlchemy – ORM for database interaction

Pydantic – Data validation and serialization

PostgreSQL – Relational database

Uvicorn – ASGI server to run FastAPI

Database Models

User

id, name, email, password

Category

id, name, description

Product

id, name, description, price, category_id

Schemas (Pydantic)

UserSchema – request/response validation for users

CategorySchema – request/response validation for categories

ProductSchema – request/response validation for products

Implemented Endpoints
User Endpoints

POST /users/ → Create a new user

GET /users/ → Get all users

GET /users/{id} → Get user by ID

PUT /users/{id} → Update user details

DELETE /users/{id} → Delete a user

Category Endpoints

POST /categories/ → Create a new category

GET /categories/ → Get all categories

GET /categories/{id} → Get category by ID

PUT /categories/{id} → Update category

DELETE /categories/{id} → Delete a category

Product Endpoints

POST /products/ → Add a new product

GET /products/ → Get all products

GET /products/{id} → Get product by ID

PUT /products/{id} → Update product details

DELETE /products/{id} → Remove a product

Project Setup & Run Instructions

Clone the repository

git clone <repo_url>
cd ecommerce-backend


Create a virtual environment and activate it

python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows


Install dependencies

pip install -r requirements.txt


Configure database in .env file

DATABASE_URL=postgresql://username:password@localhost:5432/ecommerce_db


Run the application

uvicorn main:app --reload


API Docs available at:

Swagger UI → http://127.0.0.1:8000/docs

ReDoc → http://127.0.0.1:8000/redoc

Testing

All endpoints can be tested using Postman.

Use the API documentation (/docs) for interactive testing.
