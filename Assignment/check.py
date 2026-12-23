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
    print("main.py could not be loaded, so no tickets can be checked.")
    print("Python says:", type(error).__name__, "-", error)
    print("Fix that error first (look at the line number it mentions), then run this again.")
    sys.exit(1)

client = TestClient(app, raise_server_exceptions=False)

TICKETS = [
    (1, "All products list", "/products",
     {"count": 5, "products": ["Smartphone X1", "Wireless Earbuds", "Cotton T-Shirt",
                               "Running Shoes", "Python Basics Book"]},
     "Where is the empty list created? If it's inside the loop, it starts empty again every round."),
    (2, "Cart total", "/cart-total",
     {"items": 6, "total": 17294},
     "The total should keep growing in each loop round, just like items does."),
    (3, "Price table rows", "/price-table/P103?max_qty=5",
     {"prices": {"1": 499, "2": 998, "3": 1497, "4": 1996, "5": 2495}},
     "range(1, 5) stops at 4. How do you make it include max_qty?"),
    (4, "Sale countdown", "/sale-countdown?start=5",
     {"countdown": [5, 4, 3, 2, 1]},
     "range() counts UP by default. A third value, the step, can make it count down."),
    (5, "Masked phone number", "/mask-phone?phone=9876543210",
     {"masked": "******3210"},
     "Only the LAST 4 digits should show. Use len(phone) so it works for any length."),
    (6, "Buy within budget", "/budget-buy?product_id=P103&budget=2000",
     {"count": 4, "spent": 1996, "left": 4},
     "Before buying one more, check if the NEXT one fits: spent + price."),
    (7, "In-stock products", "/in-stock",
     {"in_stock": ["Smartphone X1", "Wireless Earbuds", "Cotton T-Shirt", "Python Basics Book"]},
     "break stops the whole loop. Which keyword skips just this one item and moves on?"),
    (8, "Product search", "/search?q=shoes",
     {"result": "P104 - Running Shoes", "products_checked": 4},
     "Look at the indentation of break. Should the loop stop always, or only when a match is found?"),
    (9, "Recently bought", "/recently-bought",
     {"recently_bought": ["Cotton T-Shirt", "Python Basics Book", "Smartphone X1"]},
     "set.add() changes the set in place and returns None. Don't store its result."),
    (10, "Products per category", "/category-count",
     {"counts": {"Mobiles": 2, "Fashion": 2, "Books": 1}},
     "You can only add 1 to a key that already exists. Read the if condition out loud."),
]

# Extra checks that make sure a fix works in other cases too
EXTRA = {
    3: ("/price-table/P105?max_qty=3", {"prices": {"1": 399, "2": 798, "3": 1197}}),
    4: ("/sale-countdown?start=3", {"countdown": [3, 2, 1]}),
    5: ("/mask-phone?phone=12345", {"masked": "*2345"}),
    6: ("/budget-buy?product_id=P103&budget=400", {"count": 0, "spent": 0, "left": 400}),
    8: ("/search?q=earbuds", {"result": "P102 - Wireless Earbuds", "products_checked": 2}),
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
