import sqlite3
from database import get_connection


def add_product(name: str, price: float, stock: int):
    """Inserts a new product safely using parameterized queries."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO products (name, price, stock_quantity) VALUES (?, ?, ?);",
        (name, price, stock)
    )
    conn.commit()
    product_id = cursor.lastrowid
    conn.close()
    print(f"[SUCCESS] Product '{name}' added with ID: {product_id}")
    return product_id


def add_customer(name: str, email: str):
    """Inserts a new customer with unique email handling."""
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO customers (name, email) VALUES (?, ?);",
            (name, email)
        )
        conn.commit()
        customer_id = cursor.lastrowid
        print(f"[SUCCESS] Customer '{name}' added with ID: {customer_id}")
        return customer_id
    except sqlite3.IntegrityError:
        print(f"[ERROR] Customer email '{email}' already exists.")
        return None
    finally:
        conn.close()


def place_order(customer_id: int, product_id: int, quantity: int):
    """Places an order atomically using transaction management (commit/rollback)."""
    conn = get_connection()
    cursor = conn.cursor()

    try:
        # Check stock availability
        cursor.execute("SELECT stock_quantity FROM products WHERE product_id = ?;", (product_id,))
        result = cursor.fetchone()

        if not result:
            print("[ERROR] Product does not exist.")
            return False

        current_stock = result[0]
        if current_stock < quantity:
            print(f"[ERROR] Out of stock. Requested: {quantity}, Available: {current_stock}")
            return False

        # Operation 1: Deduct inventory stock
        cursor.execute(
            "UPDATE products SET stock_quantity = stock_quantity - ? WHERE product_id = ?;",
            (quantity, product_id)
        )

        # Operation 2: Create order record
        cursor.execute(
            "INSERT INTO orders (customer_id, product_id, quantity) VALUES (?, ?, ?);",
            (customer_id, product_id, quantity)
        )

        # Commit both operations as a single atomic unit of work
        conn.commit()
        print(f"[SUCCESS] Order placed successfully! Product ID: {product_id}, Qty: {quantity}")
        return True

    except Exception as e:
        conn.rollback()  # Reverts database state if any query fails
        print(f"[TRANSACTION FAILED] Reverting changes. Error: {e}")
        return False
    finally:
        conn.close()


if __name__ == "__main__":
    # Test script with dummy data
    p_id = add_product("Mechanical Keyboard", 89.99, 15)
    c_id = add_customer("Debarshi Sarkar", "debarshisarkar1992@gmail.com")

    if p_id and c_id:
        place_order(c_id, p_id, 2)