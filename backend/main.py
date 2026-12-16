from fastapi import FastAPI
from models import Product

app = FastAPI() 

products = [
    Product(id=1, name="phone", description="budget phone", price=99, quantity=10),
    Product(id=2, name="Laptop", description="A powerful laptop", price=999.99, quantity=30),
    Product(id=3, name="Pen", description="A blue ink pen", price=1.99, quantity=100),
    Product(id=4, name="Table", description="A wooden table", price=199.99, quantity=20),
]

@app.get('/')
def greet():
    return "Welcome to KAveesha's Home"

@app.get("/products")
def get_all_products():
    return products

@app.get("/product")
def get_products_by_id():
    return products[1]
     
