# PyKart Bug Fix Day

Today you're a developer at PyKart. The PyKart API, the backend that powers the store, has gone live with **10 bugs**, and customers are complaining. Your job is to find and fix them.

Today's bugs are all about **loops**: `for` loops over lists, sets and dictionaries, `range()`, `while` loops, `break` and `continue`. You'll also see the things you learned earlier (string methods, `if` / `else`, operators) inside those loops. **Each bug is fixed by changing or moving just one line**, and every bug is in a different part of the API.

The API is built with **FastAPI**, the same tool real companies use to build backends in Python. You don't need to understand all of FastAPI today. You only fix the Python code inside the functions.

---

## What's in this folder

| File | What it is |
| :---- | :---- |
| `main.py` | The PyKart API, with the 10 bugs. **This is the only file you edit.** |
| `check.py` | A checker that tells you which tickets you've fixed. Don't edit it. |
| `requirements.txt` | The list of packages the project needs. |
| `README.md` | This guide. |

## What you need

- Python 3.10 or newer (you installed it on Day 1\)  
- VS Code  
- This folder, unzipped

---

## Step 1: Open the project in VS Code

1. Unzip the folder you downloaded.  
2. In VS Code, click **File → Open Folder** and choose the `pykart-bugfix` folder.  
3. Open a terminal: **Terminal → New Terminal**. It opens at the bottom of VS Code, already inside the project folder.

## Step 2: Create a virtual environment (one time only)

A virtual environment is a private box of packages just for this project, so it doesn't mix with other projects.

**Windows:**

```
python -m venv venv
venv\Scripts\activate
```

**Mac / Linux:**

```
python3 -m venv venv
source venv/bin/activate
```

When it works, you'll see `(venv)` at the start of the terminal line. **Every time you open a new terminal for this project, run the activate line again** (the second line above).

> **Windows error "running scripts is disabled on this system"?** Run this once, then try activating again: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` Or switch the terminal to Command Prompt: click the down-arrow next to the **\+** in the terminal panel and pick **Command Prompt**.

## Step 3: Install the packages (one time only)

With `(venv)` showing, run:

```
pip install -r requirements.txt
```

This installs FastAPI and the server that runs it. It takes a minute or two.

## Step 4: Run the API

```
python -m uvicorn main:app --reload
```

You should see:

```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

Your API is now running on your own computer.

- Open [**http\://127.0.0.1:8000**](http://127.0.0.1:8000) in your browser. You'll see a welcome message, so the API is running.  
- Open [**http\://127.0.0.1:8000/docs**](http://127.0.0.1:8000/docs). This page lists every part of the API. Click one, click **Try it out**, fill in the boxes and click **Execute** to see what it returns.

`--reload` means the server restarts by itself every time you **save** `main.py`, so you don't need to stop and start it after each fix.

To stop the server, click in the terminal and press **Ctrl \+ C**.

## Step 5: Check your fixes

Keep the server running. Open a **second** terminal with the **\+** button in the terminal panel, activate the virtual environment again (Step 2, second line), then run:

**Windows:**

```
python check.py
```

**Mac / Linux:**

```
python3 check.py
```

You'll see a list like this:

```
Ticket  1  FAIL  All products list
            Problem: expected count = 5, got 1
            Hint:    Where is the empty list created? If it's inside the loop, it starts empty again every round.
Ticket  2  FAIL  Cart total
...
0 of 10 tickets fixed.
```

Fix a ticket, save `main.py`, and run `check.py` again. Your goal is **10 of 10**.

---

## How the code works

Open `main.py`. You'll see three kinds of code:

**1\. The store's data**, in dictionaries and a list you already know:

```py
products = {
    "P101": {"name": "Smartphone X1", "category": "Mobiles", "price": 14999, "stock": 10},
    ...
}
cart = {"P101": 1, "P103": 3, "P105": 2}
recent_orders = ["P103", "P101", "P103", "P105", "P101", "P103"]
```

**2\. A URL line and a function**, for each part of the API:

```py
# Ticket 3
@app.get("/price-table/{product_id}")
def price_table(product_id: str, max_qty: int = 5):
    ...
    return {"product": products[product_id]["name"], "prices": prices}
```

- `@app.get("/price-table/{product_id}")` is the URL. When someone opens `/price-table/P103?max_qty=5`, this function runs with `product_id = "P103"` and `max_qty = 5`. **Don't change these lines.**  
- `def price_table(...):` starts a function. You'll learn functions properly next week. For now, treat the indented code below it as a normal Python program.  
- `product_id: str` means "this value is text". `max_qty: int = 5` means FastAPI turns it into a whole number for you, and uses 5 if the URL doesn't give one.  
- `return {...}` sends a dictionary back to the browser, which shows it as JSON.

**3\. A comment above each function** that says which ticket's bug is inside it, for example `# Ticket 3`. The home page (`/`) has no bug.

### When something crashes

If a page shows `Internal Server Error`, look at the terminal running the server. Python prints a **traceback**. Read it from the **bottom**:

```
  File "C:\...\pykart-bugfix\main.py", line 142, in recently_bought
    unique = unique.add(products[product_id]["name"])
             ^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'add'
```

The last line says **what** went wrong, and the line above it shows **where** (file and line number). This is the most useful debugging skill you'll learn today.

### Tip: print inside the loop

When a loop gives the wrong answer, add a `print()` inside it to watch each round, for example `print("round:", product_id, total)`. The output appears in the terminal running the server. Remove the print once you've found the bug.

---

## The 10 tickets

Each ticket is written like a real bug report from a customer. Try the URL in your browser first to see the bug yourself, then find it in `main.py`.

### Ticket 1: Product list shows only one product

- **Try:** [http\://127.0.0.1:8000/products](http://127.0.0.1:8000/products)  
- **Customer says:** "The shop has 5 products, but the list only shows the Python book."  
- **Expected:** `"count": 5` and all 5 product names.  
- **Topic:** `for` loop over a dictionary, building a list

### Ticket 2: Cart total is far too low

- **Try:** [http\://127.0.0.1:8000/cart-total](http://127.0.0.1:8000/cart-total)  
- **Customer says:** "My cart has a Rs. 14,999 phone in it, but the total says Rs. 798."  
- **Expected:** `"items": 6, "total": 17294`  
- **Topic:** looping over `dict.items()`, running totals

### Ticket 3: Price table is missing a row

- **Try:** [http\://127.0.0.1:8000/price-table/P103?max\_qty=5](http://127.0.0.1:8000/price-table/P103?max_qty=5)  
- **Customer says:** "I asked for prices up to 5 T-shirts but only see 1 to 4."  
- **Expected:** 5 rows, from 1 to 5\.  
- **Topic:** `range()` start and stop

### Ticket 4: Sale countdown is empty

- **Try:** [http\://127.0.0.1:8000/sale-countdown?start=5](http://127.0.0.1:8000/sale-countdown?start=5)  
- **Customer says:** "The flash sale banner should count down 5, 4, 3, 2, 1, but it shows nothing."  
- **Expected:** `"countdown": [5, 4, 3, 2, 1]`. With `start=3`: `[3, 2, 1]`.  
- **Topic:** `range()` with a step

### Ticket 5: Phone number is hidden in the wrong place

- **Try:** [http\://127.0.0.1:8000/mask-phone?phone=9876543210](http://127.0.0.1:8000/mask-phone?phone=9876543210)  
- **Customer says:** "My order receipt should hide my number and show only the last 4 digits. It shows `****543210`."  
- **Expected:** `"masked": "******3210"`. It must work for any length: `12345` becomes `*2345`.  
- **Topic:** looping over a string with `range(len(...))`

### Ticket 6: Budget calculator overspends

- **Try:** [http\://127.0.0.1:8000/budget-buy?product\_id=P103\&budget=2000](http://127.0.0.1:8000/budget-buy?product_id=P103&budget=2000)  
- **Customer says:** "I have Rs. 2000\. It says I can buy 5 T-shirts, but that costs Rs. 2495 and I'm left with \-495\!"  
- **Expected:** `"count": 4, "spent": 1996, "left": 4`. With `budget=400`: `"count": 0`.  
- **Topic:** `while` loop condition

### Ticket 7: In-stock list is missing a product

- **Try:** [http\://127.0.0.1:8000/in-stock](http://127.0.0.1:8000/in-stock)  
- **Customer says:** "The Python book has 15 in stock, but it's not on the In stock page."  
- **Expected:** Smartphone X1, Wireless Earbuds, Cotton T-Shirt and Python Basics Book. Not the Running Shoes (0 left).  
- **Topic:** `break` vs `continue`

### Ticket 8: Search can't find anything

- **Try:** [http\://127.0.0.1:8000/search?q=shoes](http://127.0.0.1:8000/search?q=shoes)  
- **Customer says:** "I searched for shoes and got No product found, but Running Shoes are on the site."  
- **Expected:** `"result": "P104 - Running Shoes", "products_checked": 4`. The search should stop as soon as it finds a match, so it checks 4 products, not 5\.  
- **Topic:** `break` and indentation

### Ticket 9: Recently bought page crashes

- **Try:** [http\://127.0.0.1:8000/recently-bought](http://127.0.0.1:8000/recently-bought)  
- **Customer says:** "The Recently bought section shows Internal Server Error."  
- **Expected:** each product once, sorted: `["Cotton T-Shirt", "Python Basics Book", "Smartphone X1"]`  
- **Topic:** looping over a list into a set

### Ticket 10: Category count page crashes

- **Try:** [http\://127.0.0.1:8000/category-count](http://127.0.0.1:8000/category-count)  
- **Customer says:** "The page that counts products in each category shows Internal Server Error."  
- **Expected:** `{"counts": {"Mobiles": 2, "Fashion": 2, "Books": 1}}`  
- **Topic:** counting with a dictionary inside a loop

---

## Rules

1. Change **only** `main.py`, and only the code inside the functions.  
2. Each bug needs **one line** changed or moved (sometimes just its indentation). If you're rewriting lots of code, stop and re-read the ticket.  
3. Fix one ticket at a time, then run `check.py`.  
4. Don't change the expected outputs or `check.py`. Fix the code, not the test.

## What to submit (by 7:15 PM)

1. A screenshot of `check.py` showing your result.  
2. Your fixed `main.py`, pushed to your GitHub repo in a folder called `day-04-bugfix`.  
3. A file called `fixes.md` in the same folder, with **one line per ticket**: what the bug was and how you fixed it. For example: `Ticket 1: names = [] was inside the loop, so the list was emptied every round. I moved it above the loop.`

Explaining each fix in your own words is as important as the fix itself. It's what you'll do in real code reviews.

---

## Troubleshooting

| Problem | Fix |
| :---- | :---- |
| `'python' is not recognized` | On Mac, use `python3`. On Windows, reinstall Python and tick **"Add python.exe to PATH"**. |
| `running scripts is disabled on this system` | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, or use Command Prompt (see Step 2). |
| `No module named fastapi` or `No module named uvicorn` | The virtual environment isn't active (no `(venv)` shown). Activate it, then run `pip install -r requirements.txt`. |
| `address already in use` or port 8000 busy | Another server is still running. Press Ctrl \+ C in that terminal, or run with `--port 8001` and use `http://127.0.0.1:8001`. |
| My fix doesn't show up | Save the file (Ctrl \+ S). The server reloads only after you save. |
| `IndentationError` after editing | Python uses spaces to group code. Make sure your line lines up with the lines around it. |
| `check.py` says main.py could not be loaded | There's a typo in `main.py`. The message shows the line number. Fix that first. |
| The browser shows `Internal Server Error` | Read the traceback in the server terminal, from the bottom up (see "When something crashes"). |

Stuck for more than 15 minutes on one ticket? Move to the next one and ask your mentor.