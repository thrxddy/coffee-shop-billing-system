# ☕ Coffee Shop Billing System

A desktop-based Coffee Shop Billing System built using **Python, Tkinter, and SQLite**. This application allows users to add menu items to a cart, calculate bills including tax, generate receipts, and store order records in a local database.

## 📖 Overview

The Coffee Shop Billing System is designed to simplify billing operations in cafés and coffee shops. Customers can select food and beverage items from the menu, and the system automatically calculates the subtotal, tax amount, and final bill.

All completed orders are stored in an SQLite database for future reference and record management.

## ✨ Features

- Graphical User Interface (GUI) using Tkinter
- Coffee and bakery item menu
- Cart management system
- Automatic quantity tracking
- Tax calculation (8%)
- Receipt generation
- Order history storage using SQLite
- Easy-to-use billing workflow

## 🛠 Technologies Used

- **Python 3**
- **Tkinter** (GUI Framework)
- **SQLite3** (Database Management)
- **Datetime Module** (Timestamp Generation)

## 📂 Database Structure

### Menu Table

| Column | Type |
|----------|-----------|
| id | INTEGER |
| item | TEXT |
| price | REAL |

### Orders Table

| Column | Type |
|----------|-----------|
| id | INTEGER |
| customer | TEXT |
| item | TEXT |
| qty | INTEGER |
| total | REAL |
| date | TEXT |

## ☕ Available Menu Items

| Item | Price ($) |
|--------|----------|
| Espresso | 2.50 |
| Americano | 3.00 |
| Latte | 3.75 |
| Cappuccino | 3.75 |
| Mocha | 4.25 |
| Croissant | 2.75 |
| Blueberry Muffin | 3.00 |
| Cheesecake | 4.50 |

## 🚀 How It Works

1. Launch the application.
2. Select products from the menu.
3. Each click adds the item to the cart.
4. Quantities are automatically updated.
5. Click **Generate Bill**.
6. The system:
   - Calculates subtotal
   - Applies 8% tax
   - Generates a receipt
   - Stores order information in the database

## 📸 Sample Receipt

```text
Customer: Customer

Espresso x2 = $5.00
Latte x1 = $3.75

Subtotal: $8.75
Tax: $0.70
TOTAL: $9.45
```

## 📁 Project Structure

```text
Coffee-Shop-Billing-System/
│
├── main.py
├── coffee_shop.db
├── README.md
│
└── Database Tables
    ├── menu
    └── orders
```

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/your-username/coffee-shop-billing-system.git
```

### Move to Project Directory

```bash
cd coffee-shop-billing-system
```

### Run Application

```bash
python main.py
```

## ✅ Future Enhancements

- Customer login system
- Inventory management
- PDF receipt generation
- Sales reports and analytics
- Search customer order history
- Admin dashboard
- QR code payment integration

## 🎯 Learning Outcomes

This project demonstrates:

- GUI application development with Tkinter
- Database integration with SQLite
- Event-driven programming
- Data persistence
- Billing system implementation
- CRUD operations in Python

## 🤝 Contributing

Contributions are welcome. Feel free to fork the repository and submit pull requests.

## 📜 License

This project is licensed under the MIT License.

## 👨‍💻 Author

**Your Name**

GitHub: https://github.com/your-username

⭐ If you found this project useful, please give it a star!
