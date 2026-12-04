import sqlite3
import tkinter as tk
from tkinter import messagebox
import datetime

# -----------------------------
# Database Setup
# -----------------------------
conn = sqlite3.connect("coffee_shop.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS menu (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    item TEXT NOT NULL,
    price REAL NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer TEXT NOT NULL,
    item TEXT NOT NULL,
    qty INTEGER NOT NULL,
    total REAL NOT NULL,
    date TEXT NOT NULL
)
""")
conn.commit()

# -----------------------------
# GUI Setup
# -----------------------------
root = tk.Tk()
root.title("☕ Coffee Shop Billing System")

order_cart = {}
TAX_RATE = 0.08

def add_item(item, price):
    if item in order_cart:
        order_cart[item]['qty'] += 1
        order_cart[item]['total'] = order_cart[item]['qty'] * price
    else:
        order_cart[item] = {'qty': 1, 'price': price, 'total': price}
    messagebox.showinfo("Added", f"{item} added to cart!")

def generate_bill(customer_name):
    if not order_cart:
        messagebox.showwarning("Empty", "No items selected!")
        return
    
    subtotal = sum(details['total'] for details in order_cart.values())
    tax = subtotal * TAX_RATE
    total = subtotal + tax
    
    # Save to database
    for item, details in order_cart.items():
        cursor.execute("INSERT INTO orders (customer, item, qty, total, date) VALUES (?, ?, ?, ?, ?)",
                       (customer_name, item, details['qty'], details['total'], datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    
    # Show receipt
    receipt = f"Customer: {customer_name}\n\n"
    for item, details in order_cart.items():
        receipt += f"{item} x{details['qty']} = ${details['total']:.2f}\n"
    receipt += f"\nSubtotal: ${subtotal:.2f}\nTax: ${tax:.2f}\nTOTAL: ${total:.2f}"
    
    messagebox.showinfo("Receipt", receipt)
    order_cart.clear()

# -----------------------------
# Menu Buttons
# -----------------------------
menu_items = [
    ("Espresso", 2.50),
    ("Americano", 3.00),
    ("Latte", 3.75),
    ("Cappuccino", 3.75),
    ("Mocha", 4.25),
    ("Croissant", 2.75),
    ("Blueberry Muffin", 3.00),
    ("Cheesecake", 4.50)
]

tk.Label(root, text="☕ Coffee Shop Menu ☕", font=("Arial", 16, "bold")).pack(pady=10)

for item, price in menu_items:
    tk.Button(root, text=f"{item} - ${price:.2f}", width=25, command=lambda i=item, p=price: add_item(i, p)).pack(pady=2)

tk.Button(root, text="Generate Bill", bg="green", fg="white", command=lambda: generate_bill("Customer")).pack(pady=10)

root.mainloop()
