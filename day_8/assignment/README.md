# PyKart API Explorer (Day 7)

Today you learned what an API is, how a request and a response work, and what status codes mean. In this assignment you'll see all of that happen for real, in a FastAPI version of PyKart, and then build three new endpoints yourself.

There are 4 parts:

| Part | What you do | Time |
|---|---|---|
| 1 | Send 15 requests from the `/docs` page and record what comes back | 30 min |
| 2 | Look inside requests and responses: status line, headers, body | 20 min |
| 3 | Explore FastAPI's own documentation | 20 min |
| 4 | Build 3 new endpoints and check them with `check.py` | 45 min |

Write your answers for Parts 1–3 in **`findings.md`**.

---

## What's in this folder

| File | What it is |
|---|---|
| `main.py` | The PyKart API. Parts 1–3 use it as it is. In Part 4 you add code at the bottom. |
| `findings.md` | Where you write your answers for Parts 1–3. |
| `check.py` | Checks your Part 4 endpoints. Don't edit it. |
| `requirements.txt` | The packages the project needs. |

## Setup

This is a new folder, so it needs its own virtual environment. It's the same steps as the bug-fix projects:

1. Open the `pykart-api-explore` folder in VS Code and open a terminal (**Terminal → New Terminal**).
2. Create and activate a virtual environment:
   - Windows: `python -m venv venv` then `venv\Scripts\activate`
   - Mac: `python3 -m venv venv` then `source venv/bin/activate`
3. Install the packages: `pip install -r requirements.txt`
4. Start the API: `python -m uvicorn main:app --reload`
5. Open **http://127.0.0.1:8000/docs** in your browser.

Keep the server running for the whole assignment. **Restarting the server, or saving `main.py`, resets all the data** to how it is in the file, because the products live in a dictionary, not a database. That's normal.

---

## Part 1: Send requests and record the responses

### How to send a request from `/docs`

1. Click an endpoint, for example **GET /products/{product_id}**.
2. Click **Try it out**.
3. Fill in the boxes. For POST, PUT and PATCH, paste the JSON body into the **Request body** box.
4. Click **Execute**.
5. Scroll down to **Server response**: you'll see the **Code** (the status code) and the **Response body**.

### The 15 requests

Do them **in this order**, because some of them change the data that later ones use. For each one, fill in a row of the Part 1 table in `findings.md`: the status code, and in one line what came back.

| # | Method | URL | Request body (only where shown) |
|---|---|---|---|
| 1 | GET | `/products` | |
| 2 | GET | `/products?category=fashion` | |
| 3 | GET | `/products/P103` | |
| 4 | GET | `/products/p103` (small p) | |
| 5 | GET | `/products/P999` | |
| 6 | GET | `/price-table/P103?qty=3` | |
| 7 | GET | `/price-table/P103?qty=three` | |
| 8 | POST | `/products/P106` | `{"name": "Gel Pen", "category": "Stationery", "price": 49, "stock": 100}` |
| 9 | POST | `/products/P106` again, same body | `{"name": "Gel Pen", "category": "Stationery", "price": 49, "stock": 100}` |
| 10 | POST | `/products/P107` | `{"name": "Notebook", "price": 99}` |
| 11 | PUT | `/products/P103` | `{"name": "Cotton T-Shirt (Blue)", "category": "Fashion", "price": 549, "stock": 30}` |
| 12 | PUT | `/products/P103` | `{"price": 549}` |
| 13 | PATCH | `/products/P101` | `{"price": 13999}` |
| 14 | DELETE | `/products/P106` | |
| 15 | DELETE | `/products/P106` again | |

After request 13, run request 1 again. What changed in the list?

Then answer the Part 1 questions in `findings.md`.

---

## Part 2: Look inside a request and a response

### 2a. What `/docs` shows you

After you click **Execute** on any request, `/docs` shows four things above the response:

- **Curl**: the same request written as a terminal command
- **Request URL**: the full URL that was called
- **Response body**: the data that came back
- **Response headers**: extra information about the response

Do request 8 again (with a new ID like `P108`) and look at its **Curl** box. Find the method, the URL, a header and the body inside that command.

### 2b. See the raw response in the terminal

Open a **second** terminal (the first one is running the server) and run:

- Windows: `curl.exe -i http://127.0.0.1:8000/products/P103`
- Mac: `curl -i http://127.0.0.1:8000/products/P103`

On Windows, type `curl.exe`, not `curl`. In PowerShell, plain `curl` is a different command.

The `-i` option shows the whole response: the **status line** first, then the **headers**, then an empty line, then the **body**.

Now try a method the URL doesn't support:

- Windows: `curl.exe -i -X DELETE http://127.0.0.1:8000/products`
- Mac: `curl -i -X DELETE http://127.0.0.1:8000/products`

### 2c. Watch the server's log

Look at the terminal running the server. Every request you send adds a line like this:

```
INFO:     127.0.0.1:52114 - "GET /products/P103 HTTP/1.1" 200 OK
```

That line is the request (method, path) and the response (status code) in one.

### 2d. See it in the browser's developer tools

1. Open **http://127.0.0.1:8000/products/P103** in Chrome.
2. Press **F12** (Mac: **Cmd + Option + I**) and click the **Network** tab.
3. Reload the page and click the request named **P103**.
4. Look at the **Headers** tab: Request Method, Status Code, Request Headers and Response Headers.

### 2e. Two different 404s

Open both of these:

- http://127.0.0.1:8000/products/P999
- http://127.0.0.1:8000/productz

Both are 404, but the messages are different. Who wrote each message?

Answer the Part 2 questions in `findings.md`.

---

## Part 3: Explore FastAPI

FastAPI has excellent official documentation. Read these three pages and try their examples in a new file:

1. First Steps: https://fastapi.tiangolo.com/tutorial/first-steps/
2. Path Parameters: https://fastapi.tiangolo.com/tutorial/path-params/
3. Query Parameters: https://fastapi.tiangolo.com/tutorial/query-params/

Two notes while you read:

- The examples use `async def`. You can write `def`, as we do in class. Both work.
- Stop before the **Request Body** page. It uses classes, which we haven't covered yet.

Also open these two pages of your running PyKart API:

- http://127.0.0.1:8000/redoc
- http://127.0.0.1:8000/openapi.json

Answer the Part 3 questions in `findings.md`.

---

## Part 4: Build 3 new endpoints

Add these to the bottom of `main.py`, where the `TODO` comments are. Look at the endpoints that are already in the file for the pattern to follow.

### Task 1: GET /categories

Return every category once, sorted A to Z.

```
GET /categories
→ 200  {"categories": ["Books", "Fashion", "Mobiles"]}
```

### Task 2: GET /search?q=...

Return the products whose **name** contains `q`, ignoring capital letters. If nothing matches, send a 404.

```
GET /search?q=SHIRT  → 200  {"results": {"P103": {...}}}
GET /search?q=phone  → 200  {"results": {"P101": {...}}}
GET /search?q=xyz    → 404  {"detail": "No products found"}
```

### Task 3: the cart

Two endpoints. The `cart` dictionary is already at the top of `main.py`: product ID → quantity.

```
GET /cart                          → 200  {"cart": {...}}
POST /cart/{product_id}?quantity=2 → 201  {"message": "Added to cart", "cart": {...}}
```

Rules for adding to the cart:

| Situation | Status | detail |
|---|---|---|
| Product doesn't exist | 404 | `Product not found` |
| Quantity less than 1 | 400 | `Quantity must be at least 1` |
| Not enough stock, counting what's already in the cart | 400 | `Only N left in stock` (N = how many more fit) |
| Lowercase ID like `p105` | works like `P105` | |
| Success | 201 | |

Example: the earbuds (P102) have stock 4. With 3 already in the cart, adding 2 more gives `Only 1 left in stock`.

### Check your work

With your virtual environment active, run in the second terminal:

- Windows: `python check.py`
- Mac: `python3 check.py`

It shows PASS or FAIL for 12 checks, with a hint for each one that fails. `check.py` always starts from the original data in `main.py`, so the requests you sent in Part 1 don't affect it. Your goal is **12 of 12**.

---

## What to submit (by 11:59 PM)

Push to your GitHub repo, in a folder called **`day-07-api`**:

1. `main.py` with your 3 new endpoints
2. `findings.md` with Parts 1–3 filled in
3. A screenshot of `check.py` showing your result

**Optional but encouraged:** a LinkedIn post about what you learned today: what an API is, and one thing that surprised you about status codes.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `'python' is not recognized` | On Mac, use `python3`. On Windows, reinstall Python and tick **Add python.exe to PATH**. |
| `running scripts is disabled on this system` | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, or use Command Prompt in the terminal panel. |
| `No module named fastapi` | The virtual environment isn't active. Activate it, then run `pip install -r requirements.txt`. |
| Port 8000 is busy | Another server is running. Press Ctrl + C in its terminal, or use `--port 8001`. |
| My data disappeared | You restarted the server or saved `main.py`. The data resets each time. |
| `curl` shows a strange table on Windows | Type `curl.exe`, not `curl`. |
| A request in `/docs` gives `422` | The input has the wrong type or is missing. Read the `msg` in the response body. |
| `check.py` says main.py could not be loaded | There's a typo in `main.py`. The message shows the line number. |
