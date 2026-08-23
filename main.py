import sys
from database import init_db
from crud import add_product, add_customer, place_order
from reports import get_low_stock_report, get_customer_orders, get_sales_summary


def display_menu():
    print("\n" + "=" * 40)
    print(" INVENTORY & ORDER MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Add New Product")
    print("2. Register New Customer")
    print("3. Place an Order")
    print("4. View Low Stock Alert")
    print("5. View Customer Order History")
    print("6. View Product Sales Summary")
    print("7. Exit")


def main():
    # Ensure database schema is initialized on application startup
    init_db()

    while True:
        display_menu()
        choice = input("\nEnter choice (1-7): ").strip()

        try:
            if choice == "1":
                name = input("Enter product name: ").strip()
                price = float(input("Enter product price ($): "))
                stock = int(input("Enter initial stock quantity: "))
                add_product(name, price, stock)

            elif choice == "2":
                name = input("Enter customer name: ").strip()
                email = input("Enter customer email: ").strip()
                add_customer(name, email)

            elif choice == "3":
                c_id = int(input("Enter Customer ID: "))
                p_id = int(input("Enter Product ID: "))
                qty = int(input("Enter quantity: "))
                place_order(c_id, p_id, qty)

            elif choice == "4":
                threshold_input = input("Enter low stock threshold (default 10): ").strip()
                threshold = int(threshold_input) if threshold_input else 10
                get_low_stock_report(threshold)

            elif choice == "5":
                c_id = int(input("Enter Customer ID: "))
                get_customer_orders(c_id)

            elif choice == "6":
                get_sales_summary()

            elif choice == "7":
                print("\nExiting system. Goodbye!")
                sys.exit()

            else:
                print("\n[ERROR] Invalid choice. Please select an option between 1 and 7.")

        except ValueError:
            print("\n[ERROR] Invalid input type. Please enter numeric values for IDs, quantities, and prices.")


if __name__ == "__main__":
    main()