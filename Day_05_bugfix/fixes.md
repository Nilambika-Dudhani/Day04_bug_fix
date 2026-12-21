# PyKart Bug Fix Day 2 – Functions

### Ticket 1: Welcome Page Crashes
- **File:** `main.py`
- **Issue:** The `make_greeting()` function was called without passing the user's name.
- **Fix:** Passed the `name` argument to the helper function.

### Ticket 2: Lowercase Product IDs Don't Work
- **File:** `main.py`
- **Issue:** The cleaned product ID was not stored or used.
- **Fix:** Stored the returned value from `clean_id()` in `product_id`.

### Ticket 3: Price Page Crashes
- **File:** `store.py`
- **Issue:** The GST function printed the calculated value instead of returning it.
- **Fix:** Used `return` to pass the calculated GST value back to the calling function.

### Ticket 4: Coupon Makes Total Negative
- **File:** `main.py`
- **Issue:** Arguments were passed to `apply_discount()` in the wrong order.
- **Fix:** Corrected the argument order to pass the subtotal and discount percentage as expected.

### Ticket 5: Cart Total Only Counts Phone
- **File:** `store.py`
- **Issue:** The `return subtotal` statement was incorrectly placed inside the loop, causing the function to stop after the first product.
- **Fix:** Moved `return subtotal` outside the loop so that all product totals are calculated.