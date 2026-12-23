
import sqlite3

connection = sqlite3.connect("pykart.db")
cursor = connection.cursor()

print("PyKart Database Connected Successfully!")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        username TEXT NOT NULL,
        user_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        contact_no TEXT NOT NULL,
        email TEXT NOT NULL
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS categories(
    category_id INTEGER PRIMARY KEY AUTOINCREMENT,
    category_name TEXT NOT NULL UNIQUE
    )
""")

categories=[
    ("Electronics",),
    ("Fashion",),
    ("Grocery",),
    ("Beauty",),
    ("Home Decor",)
]
cursor.executemany("""
    INSERT OR IGNORE INTO categories(category_name)
    values(?)
""",categories)

cursor.execute("PRAGMA foreign_keys=ON")
cursor.execute("""
    CREATE TABLE IF NOT EXISTS products(
    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_name TEXT NOT NULL,
    quantity INTEGER ,
    price REAL NOT NULL,
    category_id INTEGER,
    FOREIGN KEY (category_id) REFERENCES categories(category_id),
    UNIQUE (product_name, category_id)
    )

""")

cursor.execute("PRAGMA table_info(users)")
columns = cursor.fetchall()

if "password" not in [column[1] for column in columns]:
    cursor.execute("ALTER TABLE users ADD COLUMN password TEXT")

cursor.execute("""
    CREATE UNIQUE INDEX IF NOT EXISTS unique_product_category
    ON products(product_name COLLATE NOCASE, category_id)
""")
products_details=[
    ("wireless mouse",10,500,1),
    ("HP victus Laptop",25,82000,1),
    ("Women's T-shirt",30,299,2),
    ("Mens's T-shirt",30,299,2),
    ("PavBhaji Masala",100,20,3),
    ("Almonds",200,250,3),
    ("Night Cream",100,500,4),
    ("Hair Serum",50,340,4),
    ("Stainless Steel Spoon set",50,499,5),
    ("Fridge Magnets",100,199,5)
]

cursor.executemany("""
    INSERT OR IGNORE INTO products(product_name,quantity,price,category_id)
    VALUES(?,?,?,?)
""", products_details)

for product in products_details:
    cursor.execute("""
        UPDATE products
        SET quantity = ?
        WHERE product_name = ? AND category_id = ?
    """, (product[1], product[0], product[3]))



cursor.execute("""
    CREATE TABLE IF NOT EXISTS cart(
        cart_id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        product_id INTEGER NOT NULL,
        quantity INTEGER NOT NULL,
        FOREIGN KEY(user_id) REFERENCES users(user_id),
        FOREIGN KEY(product_id) REFERENCES products(product_id),
        UNIQUE(user_id, product_id)
    )

""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders(
        order_id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        order_date TEXT DEFAULT CURRENT_TIMESTAMP,
        total_amount REAL NOT NULL,
        status TEXT DEFAULT 'Placed',
        FOREIGN KEY(user_id) REFERENCES users(user_id)
    )
""")

cursor.execute("PRAGMA table_info(orders)")
columns = cursor.fetchall()

if "delivery_address" not in [column[1] for column in columns]:
    cursor.execute("""
        ALTER TABLE orders
        ADD COLUMN delivery_address TEXT NOT NULL DEFAULT ''
    """)

cursor.execute("""
    CREATE TABLE IF NOT EXISTS order_items(
        order_item_id INTEGER PRIMARY KEY AUTOINCREMENT,
        order_id INTEGER NOT NULL,
        product_id INTEGER NOT NULL,
        product_name TEXT NOT NULL,
        price REAL NOT NULL,
        quantity INTEGER NOT NULL,
        FOREIGN KEY(order_id) REFERENCES orders(order_id),
        FOREIGN KEY(product_id) REFERENCES products(product_id)
    )
""")


connection.commit()

def display_categories():
    cursor.execute("SELECT * FROM categories")
    categories=cursor.fetchall()
    for i in categories:
        print(i[0],i[1])

def display_products():
    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()

    if products:
        print("\n========== ALL PRODUCTS ==========")

        for i in products:
            print("Product ID:", i[0])
            print("Product Name:", i[1])
            print("Quantity:", i[2])
            print("Price: Rs.", i[3])
            print("Category ID:", i[4])
            print("--------------------------------")

    else:
        print("No products Available")


def display_products_by_category(category_choice):
    cursor.execute("""
        SELECT * FROM products
        WHERE category_id = ?
    """, (category_choice,))

    products = cursor.fetchall()

    if products:
        for i in products:
            print("Product ID:", i[0])
            print("Product Name:", i[1])
            print("Quantity:", i[2])
            print("Price: Rs.", i[3])
            print("------------------------")
    else:
        print("No products available in this category.")


def add_to_cart(user_id, product_id, quantity):

    cursor.execute(
        "SELECT quantity FROM products WHERE product_id=?",
        (product_id,)
    )

    stock = cursor.fetchone()

    if stock is None:
        print("Product not found")
        return

    if quantity <= 0:
        print("Enter a valid quantity")
        return

    cursor.execute("""
        SELECT quantity FROM cart
        WHERE user_id = ? AND product_id = ?
    """, (user_id, product_id))

    cart_item = cursor.fetchone()

    if cart_item:
        new_quantity = cart_item[0] + quantity
    else:
        new_quantity = quantity

    if new_quantity > stock[0]:
        print("Insufficient stock")
        return

    if cart_item:
        cursor.execute("""
            UPDATE cart
            SET quantity = ?
            WHERE user_id = ? AND product_id = ?
        """, (new_quantity, user_id, product_id))

    else:
        cursor.execute("""
            INSERT INTO cart(user_id, product_id, quantity)
            VALUES (?, ?, ?)
        """, (user_id, product_id, quantity))
    
    connection.commit()

    print("Product added to cart successfully!")

def select_product(user_id):
    product_id=int(input("Enter the product ID"))
    quantity=int(input("Enter the quantity to be purchased"))
    add_to_cart(user_id,product_id,quantity)

def display_cart(user_id):
    cursor.execute("""
        SELECT products.product_id,
               products.product_name,
               products.price,
               cart.quantity
        FROM cart
        JOIN products
        ON cart.product_id = products.product_id
        WHERE cart.user_id = ?
    """, (user_id,))

    cart_items = cursor.fetchall()

    print("\n_______________ My Cart _______________")

    if not cart_items:
        print("Your cart is empty")
        return

    total = 0

    for item in cart_items:
        product_id = item[0]
        product_name = item[1]
        price = item[2]
        quantity = item[3]

        subtotal = price * quantity
        total += subtotal

        print("---------------------------------------")
        print("Product ID:", product_id)
        print("Product Name:", product_name)
        print("Price:", price)
        print("Quantity:", quantity)
        print("Subtotal:", subtotal)

    print("---------------------------------------")
    print("Total Cart Amount: Rs.", total)
    print("_______________________________________")

def remove_from_cart(user_id):
    product_id = int(input("Enter the Product ID to remove: "))

    cursor.execute("""
        SELECT quantity
        FROM cart
        WHERE user_id = ? AND product_id = ?
    """, (user_id, product_id))

    cart_item = cursor.fetchone()

    if cart_item is None:
        print("Product not found in your cart")
        return

    cursor.execute("""
        DELETE FROM cart
        WHERE user_id = ? AND product_id = ?
    """, (user_id, product_id))

    connection.commit()

    print("Product removed from cart successfully!")

def update_cart_quantity(user_id):
    product_id = int(input("Enter Product ID: "))

    cursor.execute("""
        SELECT quantity
        FROM cart
        WHERE user_id = ? AND product_id = ?
    """, (user_id, product_id))

    cart_item = cursor.fetchone()

    if cart_item is None:
        print("Product not found in your cart")
        return

    print("Current Cart Quantity:", cart_item[0])

    new_quantity = int(input("Enter new quantity: "))

    if new_quantity <= 0:
        print("Quantity must be greater than zero")
        return

    cursor.execute("""
        SELECT quantity
        FROM products
        WHERE product_id = ?
    """, (product_id,))

    stock = cursor.fetchone()

    if new_quantity > stock[0]:
        print("Insufficient stock")
        return

    cursor.execute("""
        UPDATE cart
        SET quantity = ?
        WHERE user_id = ? AND product_id = ?
    """, (new_quantity, user_id, product_id))

    connection.commit()

    print("Cart quantity updated successfully!")


def checkout(user_id):

    cursor.execute("""
        SELECT products.product_id,
               products.product_name,
               products.price,
               cart.quantity,
               products.quantity
        FROM cart
        JOIN products
        ON cart.product_id = products.product_id
        WHERE cart.user_id = ?
    """, (user_id,))

    cart_items = cursor.fetchall()

    if not cart_items:
        print("Your cart is empty")
        return

    total = 0

    print("\n========== CHECKOUT ==========")

    for item in cart_items:
        product_id = item[0]
        product_name = item[1]
        price = item[2]
        cart_quantity = item[3]
        available_stock = item[4]

        if cart_quantity > available_stock:
            print("Insufficient stock for:", product_name)
            return

        subtotal = price * cart_quantity
        total += subtotal

        print("Product:", product_name)
        print("Price:", price)
        print("Quantity:", cart_quantity)
        print("Subtotal:", subtotal)
        print("-----------------------------")

    print("Total Amount: Rs.", total)

    delivery_address = input("Enter your delivery address: ").strip()

    if not delivery_address:
        print("Delivery address cannot be empty")
        return

    confirm = input("Confirm your order? (yes/no): ").lower()

    if confirm != "yes":
        print("Checkout cancelled")
        return

    try:
        for item in cart_items:
            cursor.execute("""
                UPDATE products
                SET quantity = quantity - ?
                WHERE product_id = ? AND quantity >= ?
            """, (item[3], item[0], item[3]))

            if cursor.rowcount != 1:
                raise ValueError(
                    "Stock changed. Please review your cart."
                )

        cursor.execute("""
            INSERT INTO orders(user_id, total_amount, delivery_address)
            VALUES (?, ?, ?)
        """, (user_id, total, delivery_address))

        order_id = cursor.lastrowid

        for item in cart_items:
            cursor.execute("""
                INSERT INTO order_items(
                    order_id, product_id, product_name, price, quantity
                )
                VALUES (?, ?, ?, ?, ?)
            """, (order_id, item[0], item[1], item[2], item[3]))

        cursor.execute("""
            DELETE FROM cart
            WHERE user_id = ?
        """, (user_id,))

        connection.commit()

        print("\nOrder placed successfully!")
        print("Order ID:", order_id)
        print("Delivery Address:", delivery_address)
        print("Total Amount: Rs.", total)

    except (sqlite3.Error, ValueError) as e:
        connection.rollback()
        print("Order failed:", e)
def display_orders(user_id):

    cursor.execute("""
        SELECT order_id, order_date, total_amount,
               status, delivery_address
        FROM orders
        WHERE user_id = ?
        ORDER BY order_id DESC
    """, (user_id,))

    orders = cursor.fetchall()

    print("\n========== MY ORDERS ==========")

    if not orders:
        print("You have not placed any orders yet.")
        return

    for order in orders:

        print("\nOrder ID:", order[0])
        print("Order Date:", order[1])
        print("Total Amount: Rs.", order[2])
        print("Status:", order[3])
        print("Delivery Address:", order[4])

        cursor.execute("""
            SELECT product_name, price, quantity
            FROM order_items
            WHERE order_id = ?
        """, (order[0],))

        order_items = cursor.fetchall()

        print("\nPurchased Products:")

        for item in order_items:
            print("Product:", item[0])
            print("Price:", item[1])
            print("Quantity:", item[2])
            print("Subtotal:", item[1] * item[2])

        print("--------------------------------")


def cancel_order(user_id):

    order_id = int(input("Enter Order ID to cancel: "))

    cursor.execute("""
        SELECT status
        FROM orders
        WHERE order_id = ? AND user_id = ?
    """, (order_id, user_id))

    order = cursor.fetchone()

    if order is None:
        print("Order not found")
        return

    if order[0] != "Placed":
        print("This order cannot be cancelled")
        return

    confirm = input("Are you sure you want to cancel? (yes/no): ").lower()

    if confirm != "yes":
        print("Cancellation stopped")
        return

    try:
        cursor.execute("""
            SELECT product_id, quantity
            FROM order_items
            WHERE order_id = ?
        """, (order_id,))

        order_items = cursor.fetchall()

        for item in order_items:
            cursor.execute("""
                UPDATE products
                SET quantity = quantity + ?
                WHERE product_id = ?
            """, (item[1], item[0]))

        cursor.execute("""
            UPDATE orders
            SET status = 'Cancelled'
            WHERE order_id = ? AND user_id = ?
        """, (order_id, user_id))

        connection.commit()

        print("Order cancelled successfully!")
        print("Product stock restored.")

    except sqlite3.Error as e:
        connection.rollback()
        print("Cancellation failed:", e)

def logout():
    print("You have been logged out successfully!")

print("----------------------------------------")
print("Welcome To PyKart!")
print("----------------------------------------")
while True:
    print("select choice : 1.New Registration(sign up), 2. Login, 3.Exit")
    choice=input("please Enter you choice: ")
    if choice=="1":

        print("\nUser Registration")

        username = input("Enter Your Username: ")
        name = input("Enter Your Name: ")
        contact_no = input("Enter Your Contact Number: ")
        email = input("Enter Your Email ID: ")
        password = input("Enter Your Password: ")

        cursor.execute("""
            INSERT INTO users (username, name, contact_no, email, password)
            VALUES (?, ?, ?, ?, ?)
        """, (username, name, contact_no, email, password))

        connection.commit()

        print("\nRegistration Successful!")



    elif choice=="2":
        print("\n Login Here")
        username=input("Enter your username:")
        password=input("Enter your Password:")
        cursor.execute("""
            SELECT name,user_id
            FROM users
            WHERE username= ? and password=?;
            """,(username, password)
        )
        user=cursor.fetchone()
        if user:
            print("Login Successfull...!")
            print("Welcome",user[0],"to PyKart...!")
            logged_in_user_id=user[1]
            while True:
                print("1. View Categories")
                print("2. View All Products")
                print("3. My Cart")
                print("4. Remove Product from Cart")
                print("5. Upadate cart Quantity")
                print("6. checkouts")
                print("7. My orders")
                print("8.Cancel Orders")
                print("9.Logout")
                shopping_choice=input("Please Enter your Choice:")
                if shopping_choice=="1":
                    display_categories()
                    category_choice=int(input("Enter category id:"))
                    display_products_by_category(category_choice) 
                    select_product(logged_in_user_id)       
                elif shopping_choice=="2":
                    print("All products")
                    display_products()
                    select_product(logged_in_user_id)
                elif shopping_choice=="3":
                    display_cart(logged_in_user_id)
                elif shopping_choice=="4":
                    remove_from_cart(logged_in_user_id)
                elif shopping_choice=="5":
                    update_cart_quantity(logged_in_user_id)
                elif shopping_choice=="6":
                    checkout(logged_in_user_id)
                elif shopping_choice=="7":
                    display_orders(logged_in_user_id)
                elif shopping_choice=="8":
                    cancel_order(logged_in_user_id)
                elif shopping_choice=="9":
                    logout()
                    break
                else:
                    print("Please enter the valid choice")

            

        else:
            print("Invalid username or password Please enter valid credentials")

        

    elif choice=="3":
        print("Exit...!")
        break
    else:
        print("Enter the valid Choice")