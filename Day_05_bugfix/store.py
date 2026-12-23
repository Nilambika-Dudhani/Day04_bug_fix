"""
store.py - PyKart's helper functions.

Each function does ONE job and returns its answer.
main.py calls these functions to build each page of the API.
"""
from data import products, coupons, GST_PERCENT, FREE_DELIVERY_FROM, DELIVERY_FEE


def make_greeting(name):
    name = name.strip().title()
    return "Welcome to PyKart, " + name + "!"


def clean_id(product_id):
    return product_id.strip().upper()


def get_price(product_id):
    return products[product_id]["price"]


def line_total(product_id, quantity):
    return get_price(product_id) * quantity


def calculate_gst(amount):
    return(round(amount * GST_PERCENT / 100, 2))



def coupon_percent(code):
    code = code.strip().upper()
    if code in coupons:
        return coupons[code]
    return 0


def apply_discount(amount, percent):
    return round(amount - amount * percent / 100, 2)


def delivery_charge(amount):
    if amount >= FREE_DELIVERY_FROM:
        return 0
    return DELIVERY_FEE


def cart_subtotal(cart):
    subtotal = 0
    for product_id, quantity in cart.items():
        subtotal = subtotal + line_total(product_id, quantity)
    return subtotal


def cart_items(cart):
    count = 0
    for quantity in cart.values():
        count = count + quantity
    return count
