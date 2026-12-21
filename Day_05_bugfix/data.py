"""
data.py - PyKart's store data.

No database yet, so everything lives in dictionaries.
Names in CAPITALS are settings that don't change while the app runs.
"""

products = {
    "P101": {"name": "Smartphone X1", "category": "Mobiles", "price": 14999, "stock": 10},
    "P102": {"name": "Wireless Earbuds", "category": "Mobiles", "price": 1999, "stock": 4},
    "P103": {"name": "Cotton T-Shirt", "category": "Fashion", "price": 499, "stock": 40},
    "P104": {"name": "Running Shoes", "category": "Fashion", "price": 2499, "stock": 0},
    "P105": {"name": "Python Basics Book", "category": "Books", "price": 399, "stock": 15},
}

# Product ID -> quantity in the customer's cart
cart = {"P101": 1, "P103": 3, "P105": 2}

# Coupon code -> percent off
coupons = {"NEW10": 10, "PYKART20": 20}

GST_PERCENT = 18
FREE_DELIVERY_FROM = 499   # orders of Rs. 499 or more get free delivery
DELIVERY_FEE = 40
