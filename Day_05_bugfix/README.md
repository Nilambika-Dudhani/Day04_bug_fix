# PyKart Bug Fix Day 5: Functions

PyKart's developers have split the API into **three files**, the way real projects are organised. They used functions everywhere, but made **5 mistakes** with them. Customers are complaining, and your job is to find and fix each bug.

Every bug is about today's topic: defining functions, calling them, parameters and arguments, `return`, and `print` vs `return`. You'll also see loops, `if` and string methods inside the functions. **Each bug is fixed by changing one line.**

This time the bugs are harder to find: the page that breaks is not always where the bug is. You'll need to follow a function call from one file to another.

---

## What's in this folder

| File | What it is |
|---|---|
| `main.py` | The pages of the API. Each page calls helper functions from `store.py`. |
| `store.py` | Helper functions that do the real work: prices, GST, discounts, delivery, cart totals. |
| `data.py` | The store's data: products, the cart, coupons and settings. |
| `check.py` | A checker that tells you which tickets you've fixed. Don't edit it. |
| `requirements.txt` | The list of packages the project needs. |
| `README.md` | This guide. |

The bugs are in `main.py` and `store.py`. `data.py` has no bugs, but you'll need to read it.

## What you need

- Python 3.10 or newer (you installed it on Day 1)
- VS Code
- This folder, unzipped

---

## Step 1: Open the project in VS Code

1. Unzip the folder you downloaded.
2. In VS Code, click **File → Open Folder** and choose the `pykart-functions` folder.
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

> **Windows error "running scripts is disabled on this system"?** Run this once, then try activating again:
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`
> Or switch the terminal to Command Prompt: click the down-arrow next to the **+** in the terminal panel and pick **Command Prompt**.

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

- Open **http://127.0.0.1:8000** in your browser. You'll see a welcome message, so the API is running.
- Open **http://127.0.0.1:8000/docs**. This page lists every part of the API. Click one, click **Try it out**, fill in the boxes and click **Execute** to see what it returns.

`--reload` means the server restarts by itself every time you **save** any `.py` file, so you don't need to stop and start it after each fix.

To stop the server, click in the terminal and press **Ctrl + C**.

## Step 5: Check your fixes

Keep the server running. Open a **second** terminal with the **+** button in the terminal panel, activate the virtual environment again (Step 2, second line), then run:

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
Ticket  1  FAIL  Welcome message
            Problem: the page crashed (error 500). Check the terminal running the server, or read the code.
            Hint:    Read the last line of the error. Which value does make_greeting need that it isn't given?
Ticket  2  FAIL  Lowercase product IDs
...
0 of 5 tickets fixed.
```

You may also see a number like `89.82` printed in the middle of the list. That's a clue for Ticket 3.

Fix a ticket, save the file, and run `check.py` again. Your goal is **5 of 5**.

---

---

## How the project is organised

### The three files work together

```
main.py  ──calls──>  store.py  ──reads──>  data.py
(pages)              (functions)           (data)
```

**`data.py`** only holds data. Names in CAPITALS, like `GST_PERCENT = 18`, are settings that don't change while the app runs. Writing them in capitals is a Python convention, so other developers know not to change them.

**`store.py`** holds small functions. Each does one job and **returns** its answer:

```python
def line_total(product_id, quantity):
    return get_price(product_id) * quantity
```

**`main.py`** holds the pages. Each page calls functions from `store.py` and combines their answers:

```python
# Ticket 4
@app.get("/checkout/{product_id}")
def checkout(product_id: str, quantity: int = 1, coupon: str = ""):
    ...
    subtotal = line_total(product_id, quantity)
    ...
```

- `@app.get("/checkout/{product_id}")` is the URL. When someone opens `/checkout/P102?quantity=1`, this function runs with `product_id = "P102"` and `quantity = 1`. **Don't change these lines.**
- `product_id: str` means "this value is text". `quantity: int = 1` means FastAPI turns it into a whole number, and uses 1 if the URL doesn't give one.
- `return {...}` sends a dictionary back to the browser, which shows it as JSON.

### Using a function from another file

At the top of `main.py` you'll see:

```python
from data import products, cart
from store import make_greeting, clean_id, line_total, ...
```

`from store import line_total` means "go to `store.py` and bring the `line_total` function here". After that line, `main.py` can call `line_total()` as if it were written in the same file. You'll learn more about this (it's called **importing**) later in the program.

**To jump to a function:** in VS Code, hold **Ctrl** (Mac: **Cmd**) and click a function's name. VS Code opens the file where it's defined.

### Where are the bugs?

A `# Ticket N` comment in `main.py` marks the page that's broken. The bug is either **in that page's function** in `main.py`, or **in a `store.py` function that the page calls**. Read the page's code, then follow each function it calls until you find the line that's wrong.

### When something crashes

If a page shows `Internal Server Error`, look at the terminal running the server. Python prints a **traceback**. Read it from the **bottom**:

```
  File "C:\...\pykart-functions\main.py", line 26, in welcome
    message = make_greeting()
TypeError: make_greeting() missing 1 required positional argument: 'name'
```

The last line says **what** went wrong, and the line above it shows **where** (file and line number).

Careful: the line where Python crashes isn't always the line with the bug. If a function returns the wrong thing, the crash happens later, in the code that **uses** that value. When that happens, ask: "Where did this value come from?"

### Tip: print inside a function

To see what a function receives and gives back, add a `print()` for a moment. For example, inside `checkout`: `print("subtotal:", subtotal, "percent:", percent)`. The output appears in the terminal running the server. Remove it once you've found the bug.

---

## The 5 tickets

Each ticket is written like a real bug report. Try the URL in your browser first to see the bug yourself, then find it in the code.

### Ticket 1: Welcome page crashes

- **Try:** http://127.0.0.1:8000/welcome?name=asha
- **Customer says:** "The welcome page shows Internal Server Error."
- **Expected:** `{"message": "Welcome to PyKart, Asha!"}`. With `name=  rahul sharma `: `Welcome to PyKart, Rahul Sharma!`
- **Topic:** parameters and arguments

### Ticket 2: Lowercase product IDs don't work

- **Try:** http://127.0.0.1:8000/products/p103
- **Customer says:** "P103 shows the T-shirt, but p103 says Product not found. There's even a function to clean the ID!"
- **Expected:** `p103` and `P103` both show the Cotton T-Shirt. `P999` still says `Product not found`.
- **Topic:** using a returned value

### Ticket 3: Price page crashes

- **Try:** http://127.0.0.1:8000/price/P103
- **Customer says:** "The price page shows Internal Server Error. Our developer says the terminal printed the right GST, 89.82, just before it crashed."
- **Expected:** `"price": 499, "gst": 89.82, "price_with_gst": 588.82`
- **Topic:** `print` vs `return`

### Ticket 4: Coupon makes the total negative

- **Try:** http://127.0.0.1:8000/checkout/P102?quantity=1&coupon=NEW10
- **Customer says:** "The earbuds cost Rs. 1999. With NEW10 the price after discount is -189.9! And without a coupon it's 0."
- **Expected:** `"subtotal": 1999, "after_discount": 1799.1, "delivery": 0, "total": 1799.1`. Two T-shirts with no coupon (`/checkout/P103?quantity=2`): `"total": 998`.
- **Topic:** the order of arguments

### Ticket 5: Cart total only counts the phone

- **Try:** http://127.0.0.1:8000/cart
- **Customer says:** "My cart has a phone, 3 T-shirts and 2 books, but the subtotal is Rs. 14,999, just the phone."
- **Expected:** `"items": 6, "subtotal": 17294, "delivery": 0, "total": 17294`
- **Topic:** `return` ends the function

---

## Rules

1. Change only `main.py` and `store.py`, and only the code inside the functions.
2. Each bug needs **one line** changed (sometimes just its indentation). If you're rewriting lots of code, stop and re-read the ticket.
3. Don't fix a bug by doing the work somewhere else. For example, don't calculate GST inside `main.py`. Fix the function that's wrong.
4. Fix one ticket at a time, then run `check.py`.
5. Don't change the expected outputs or `check.py`. Fix the code, not the test.

## What to submit (by 11:59 PM)

1. A screenshot of `check.py` showing your result.
2. Your fixed `main.py` and `store.py` (and `data.py`), pushed to your GitHub repo in a folder called `day-05-functions`.
3. A file called `fixes.md` in the same folder, with **one line per ticket**: which file and function had the bug, what was wrong, and how you fixed it. For example: `Ticket 1 (main.py, welcome): make_greeting() needs a name, but it was called with nothing. I passed name to it.`

Explaining each fix in your own words is as important as the fix itself.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `'python' is not recognized` | On Mac, use `python3`. On Windows, reinstall Python and tick **"Add python.exe to PATH"**. |
| `running scripts is disabled on this system` | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, or use Command Prompt (see Step 2). |
| `No module named fastapi` or `No module named uvicorn` | The virtual environment isn't active (no `(venv)` shown). Activate it, then run `pip install -r requirements.txt`. |
| `address already in use` or port 8000 busy | Another server is still running. Press Ctrl + C in that terminal, or run with `--port 8001` and use `http://127.0.0.1:8001`. |
| My fix doesn't show up | Save the file (Ctrl + S). The server reloads only after you save. |
| `IndentationError` after editing | Python uses spaces to group code. Make sure your line lines up with the lines around it. |
| `check.py` says the project could not be loaded | There's a typo in one of the `.py` files. The message shows the file and line number. Fix that first. |
| The browser shows `Internal Server Error` | Read the traceback in the server terminal, from the bottom up (see "When something crashes"). |

Stuck for more than 15 minutes on one ticket? Move to the next one and ask your mentor.
