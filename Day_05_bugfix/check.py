"""
PyKart ticket checker.

Run it with:   python check.py
It tests every ticket and tells you which ones are fixed.
You don't need to start the server first, and you don't need to edit this file.
"""
import sys

try:
    from fastapi.testclient import TestClient
except ImportError:
    print("FastAPI is not installed in this environment.")
    print("Activate your virtual environment and run:  pip install -r requirements.txt")
    sys.exit(1)

try:
    from main import app
except Exception as error:
    print("The project could not be loaded, so no tickets can be checked.")
    print("Python says:", type(error).__name__, "-", error)
    print("Fix that error first (look at the file and line number it mentions), then run this again.")
    sys.exit(1)

client = TestClient(app, raise_server_exceptions=False)

TICKETS = [
    (1, "Welcome message", "/welcome?name=asha",
     {"message": "Welcome to PyKart, Asha!"},
     ""),
    (2, "Lowercase product IDs", "/products/p103",
     {"name": "Cotton T-Shirt"},
     ""),
    (3, "Price with GST", "/price/P103",
     {"gst": 89.82, "price_with_gst": 588.82},
     ""),
    (4, "Checkout with coupon", "/checkout/P102?quantity=1&coupon=NEW10",
     {"subtotal": 1999, "after_discount": 1799.1, "delivery": 0, "total": 1799.1},
     ""),
    (5, "Cart total", "/cart",
     {"items": 6, "subtotal": 17294, "delivery": 0, "total": 17294},
     ""),
]

# Extra checks that make sure a fix works in other cases too
EXTRA = {
    1: ("/welcome?name=%20rahul%20sharma%20", {"message": "Welcome to PyKart, Rahul Sharma!"}),
    2: ("/products/P999", {"error": "Product not found"}),
    3: ("/price/P105", {"gst": 71.82, "price_with_gst": 470.82}),
    4: ("/checkout/P103?quantity=2", {"after_discount": 998, "delivery": 0, "total": 998}),
}


def matches(url, expected):
    response = client.get(url)
    if response.status_code != 200:
        return False, f"the page crashed (error {response.status_code}). Check the terminal running the server, or read the code."
    data = response.json()
    for key, value in expected.items():
        if callable(value):
            if not value(data.get(key)):
                return False, f"{key} should not be {data.get(key)!r}"
        elif data.get(key) != value:
            return False, f"expected {key} = {value!r}, got {data.get(key)!r}"
    return True, ""


fixed = 0
print()
print("PyKart ticket checker")
print("=" * 60)
for number, title, url, expected, hint in TICKETS:
    ok, problem = matches(url, expected)
    if ok and number in EXTRA:
        ok, problem = matches(*EXTRA[number])
        if not ok:
            problem = "the main case works, but another case broke: " + problem
    if ok:
        fixed += 1
        print(f"Ticket {number:>2}  PASS  {title}")
    else:
        print(f"Ticket {number:>2}  FAIL  {title}")
        print(f"            Problem: {problem}")
        print(f"            Hint:    {hint}")
print("=" * 60)
print(f"{fixed} of {len(TICKETS)} tickets fixed.")
if fixed == len(TICKETS):
    print("All tickets fixed. Great work! Take a screenshot of this for your mentor.")
print()
