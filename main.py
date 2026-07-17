from fastapi import FastAPI, Depends
from models import Product
from database import session, engine
import database_model
from sqlalchemy.orm import Session

app = FastAPI()

database_model.Base.metadata.create_all(bind=engine)

@app.get('/')
def greet():
    return "Welcome back Pratik"    

products=[
    Product(id=1,name="Laptop",description="High-performance laptop",price=50000.0,quantity=10),
    Product(id=2,name="Smartphone",description="Latest model smartphone",price=30000.0,quantity=20),
    Product(id=3,name="Headphones",description="Noise-cancelling headphones",price=5000.0,quantity=15),
    Product(id=4,name="Smartwatch",description="Feature-rich smartwatch",price=10000.0,quantity=5),
    Product(id=5,name="Tablet",description="Portable tablet device",price=20000.0,quantity=8)
]

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()


def init_db():
    db = session()

    count = db.query(database_model.Product).count()

    if count == 0:
        for product in products:
            db.add(database_model.Product(**product.model_dump()))
        db.commit()

init_db()


@app.get('/health')
def health_check():
    return {"status": "ok"}

@app.get('/products')
def get_products(db:Session = Depends(get_db)):

    db_products = db.query(database_model.Product).all()

    return db_products

@app.get('/products/search')
def search_products(name: str, db: Session = Depends(get_db)):
    db_products = (
        db.query(database_model.Product)
        .filter(database_model.Product.name.ilike(f"%{name}%"))
        .all()
    )
    return db_products

@app.get('/product/{id}')
def get_product_by_id(id:int,db:Session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id==id).first()
    if db_product:
        return db_product

    return "product not found"

@app.post('/product')
def add_product(product:Product):
    products.append(product)

    return "Product added successfully"

@app.put('/product')
def update_product(id:int,product:Product):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = product
            return "Product updated successfully"
    return "product not found"

@app.delete('/product')
def delete_product(id:int):
    for i in range(len(products)):
        if products[i].id == id:
            del products[i]
            return "Product deleted successfully"
    return "product not found"