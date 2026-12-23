"""
main.py - the pages of the PyKart API.

Each function below runs when someone opens its URL.
The line above each function (starting with @app.get) is the URL. Don't change those lines.
The real work is done by the helper functions in store.py.
"""
from fastapi import FastAPI

from data import products, cart
from store import (make_greeting, clean_id, line_total, calculate_gst, coupon_percent,
                   apply_discount, delivery_charge, cart_subtotal, cart_items)

app = FastAPI(title="PyKart API")


# No bug here - this page works
@app.get("/")
def home():
    return {"message": "PyKart API is running. Open /docs to see every page."}


# Ticket 1
@app.get("/welcome")
def welcome(name: str):
    message = make_greeting(name)
    return {"message": message}


# Ticket 2
@app.get("/products/{product_id}")
def get_product(product_id: str):
    product_id=clean_id(product_id)
    if product_id in products:
        return products[product_id]
    return {"error": "Product not found"}


# Ticket 3
@app.get("/price/{product_id}")
def price_with_gst(product_id: str):
    
    product_id = clean_id(product_id)
    
    if product_id not in products:
        return {"error": "Product not found"}

    price = products[product_id]["price"]
    gst = calculate_gst(price)

    return {"product": products[product_id]["name"], "price": price,
            "gst": gst, "price_with_gst": round(price + gst, 2)}


# Ticket 4
@app.get("/checkout/{product_id}")
def checkout(product_id: str, quantity: int = 1, coupon: str = ""):
    product_id = clean_id(product_id)
    if product_id not in products:
        return {"error": "Product not found"}

    subtotal = line_total(product_id, quantity)
    percent = coupon_percent(coupon)
    
    after_discount = apply_discount(subtotal, percent)
    
    delivery = delivery_charge(after_discount)
    
    total = round(after_discount + delivery, 2)
    
    return {"subtotal": subtotal, "discount_percent": percent,
            "after_discount": after_discount, "delivery": delivery, "total": total}


# Ticket 5
@app.get("/cart")
def view_cart():
    subtotal = cart_subtotal(cart)
    delivery = delivery_charge(subtotal)
  
    return {"items": cart_items(cart), "subtotal": subtotal,
            "delivery": delivery, "total": subtotal + delivery}
