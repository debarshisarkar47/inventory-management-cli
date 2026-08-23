from database import get_connection


def get_low_stock_report(threshold: int = 5):
    """Retrieves products running low on stock."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT product_id, name, stock_quantity FROM products WHERE stock_quantity <= ? ORDER BY stock_quantity ASC;",
        (threshold,)
    )
    results = cursor.fetchall()
    conn.close()

    print(f"\n--- Low Stock Alert (Threshold <= {threshold}) ---")
    for row in results:
        print(f"ID: {row[0]} | Product: {row[1]} | Stock Left: {row[2]}")
    return results


def get_customer_orders(customer_id: int):
    """Uses INNER JOINs to combine records across customers, orders, and products."""
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    SELECT 
        o.order_id,
        p.name AS product_name,
        o.quantity,
        p.price,
        (o.quantity * p.price) AS total_cost,
        o.order_date
    FROM orders o
    INNER JOIN products p ON o.product_id = p.product_id
    WHERE o.customer_id = ?
    ORDER BY o.order_date DESC;
    """

    cursor.execute(query, (customer_id,))
    results = cursor.fetchall()
    conn.close()

    print(f"\n--- Order History for Customer ID: {customer_id} ---")
    for row in results:
        print(f"Order #{row[0]} | Item: {row[1]} | Qty: {row[2]} | Total: ${row[4]:.2f} | Date: {row[5]}")
    return results


def get_sales_summary():
    """Uses GROUP BY and aggregate functions (SUM, COUNT) to report total revenues."""
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    SELECT 
        p.name,
        SUM(o.quantity) AS total_units_sold,
        SUM(o.quantity * p.price) AS total_revenue
    FROM orders o
    JOIN products p ON o.product_id = p.product_id
    GROUP BY p.product_id;
    """

    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()

    print("\n--- Product Sales Summary ---")
    for row in results:
        print(f"Product: {row[0]} | Units Sold: {row[1]} | Revenue: ${row[2]:.2f}")
    return results


if __name__ == "__main__":
    get_low_stock_report(threshold=20)
    get_customer_orders(customer_id=1)
    get_sales_summary()