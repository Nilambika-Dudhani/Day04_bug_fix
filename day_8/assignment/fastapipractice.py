
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI Practice"}

@app.get("/products/{product_id}")
def get_product(product_id: str):
    return {
        "product_id": product_id,
        "message": "Product details requested"
    }

@app.get("/search")
def search_product(q: str):
    return {
        "search_query": q,
        "message": "Search completed"
    }

@app.get("/about")
def about():
    return {
        "framework": "FastAPI",
        "purpose": "Building APIs with Python"
    }
