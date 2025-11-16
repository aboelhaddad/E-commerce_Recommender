from fastapi import FastAPI, Depends, HTTPException
from schemas.product_schema import ProductSchema
from database.connection_handler import get_db, Base, engine
from models.product_model import Product
from sqlalchemy.orm import Session
from api.likes_api import router as likes_router
from api.auth_api import router as auth_router
from api.products_api import router as products_router

from api.recommendations_api import router as recommendation_router
from fastapi.middleware.cors import CORSMiddleware

#sweep the DB  !!!!
#Base.metadata.drop_all(bind=engine)
#!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!#

# Create tables
Base.metadata.create_all(bind=engine)



app = FastAPI(title = "E-Commerce Recommender")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



# @app.get("/")
# def root():
#     return {"message": "Welcome to our Store"}



# @app.get("/api/products")
# def get_products(db: Session = Depends(get_db)):
#     products = db.query(Product).all()
#     return products



# @app.post("/api/products")
# def add_product(product: ProductSchema, db: Session = Depends(get_db)):
#     # Check if ID exists
#     existing = db.query(Product).filter(Product.id == product.id).first()
#     if existing:
#         raise HTTPException(status_code=400, detail="Product with this ID already exists")

#     new_product = Product(**product.model_dump())
#     db.add(new_product)
#     db.commit()
#     db.refresh(new_product)
#     return new_product


app.include_router(likes_router)
app.include_router(auth_router)
app.include_router(recommendation_router)
app.include_router(products_router)
