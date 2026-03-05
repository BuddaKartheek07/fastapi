from typing import List 

from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

from models import Product
import database_models
from database import SessionLocal, engine 


app = FastAPI() 

# create tables on startup
database_models.Base.metadata.create_all(bind=engine)


# single database dependency

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/", response_model=dict)
def greet():
    return {"message": "Welcome to FastAPI!"}


# populate initial data if table empty
# (optional; could be removed in production)
def _init_db():
    db = SessionLocal()
    
    count = db.query(database_models.Product).count()

    if count == 0:
        for product in products:
            db.add(database_models.Product(**product.model_dump())) 

        db.commit()


_init_db() 


@app.get("/products")
def get_all_products(db: Session = Depends(get_db)): 
    db_products = db.query(database_models.Product).all()
    return db_products

@app.get("/products/{id}") 
def get__product_by_id(id: int, db: Session = Depends(get_db)): 
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        return db_product       
    return "product not found" 



@app.post("/products")
def add_product(product: Product,  db: Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product  


@app.put("/products") 
def update_product(id: int, product: Product,  db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity  
        db.commit()
        return "Product updated successfully"
    else:  
        return "Product not found"


@app.delete("/products")
def delete_product(id: int, db: Session = Depends(get_db)): 
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
    
        return "Product deleted successfully"
    else:
        return "product not found"  





