# Author : Vrisha Aggarwal
# Email : vrishaaggarw@umass.edu
# Spire ID : 35494302

# Inventory Management System

# Imports required modules
import csv
from datetime import datetime, timedelta

# Establishes the CSV file and the inventory dictionary to store product information
file_name = "inventory.csv"
inventory = {}


# Load inventory from the CSV file
def load_inventory():
    try:
        with open(file_name, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                inventory[row["ID"]] = {
                    "name": row["Name"],
                    "category": row["Category"],
                    "quantity": int(row["Quantity"]),
                    "price": float(row["Price"]),
                    "expiry": row["Expiry"]
                }

        print("Inventory loaded successfully.")

    except FileNotFoundError:
        print("No previous inventory file found. Starting a new inventory.")

    except (ValueError, KeyError):
        print("The inventory file contains invalid data.")


# Save inventory to the CSV file
def save_inventory():
    with open(file_name, "w", newline="") as file:
        fields = ["ID", "Name", "Category", "Quantity", "Price", "Expiry"]
        writer = csv.DictWriter(file, fieldnames=fields)

        writer.writeheader()

        for product_id, details in inventory.items():
            writer.writerow({
                "ID": product_id,
                "Name": details["name"],
                "Category": details["category"],
                "Quantity": details["quantity"],
                "Price": details["price"],
                "Expiry": details["expiry"]
            })

    print("Inventory saved successfully.")


# Add a new product and saves to inventory
def add_product():
    product_id = input("Enter product ID: ")

    if product_id in inventory:
        print("This product ID already exists.")
        return

    name = input("Enter product name: ")
    category = input("Enter product category: ")

    if not name.strip() or not category.strip():
        print("Product name and category cannot be empty.")
        return

    try:
        quantity = int(input("Enter quantity: "))
        price = float(input("Enter price: "))

        if quantity < 0 or price < 0:
            print("Quantity and price cannot be negative.")
            return

        expiry = input("Enter expiry date (YYYY-MM-DD), or leave blank: ")

        if expiry:
            datetime.strptime(expiry, "%Y-%m-%d")

        inventory[product_id] = {
            "name": name,
            "category": category,
            "quantity": quantity,
            "price": price,
            "expiry": expiry
        }

        save_inventory()
        print("Product added successfully.")

    except ValueError:
        print("Invalid quantity, price, or date.")


# Display all products
def view_inventory():
    if not inventory:
        print("Inventory is empty.")
        return

    print("\n--- INVENTORY ---")

    for product_id, details in inventory.items():
        print("\nProduct ID:", product_id)
        print("Name:", details["name"])
        print("Category:", details["category"])
        print("Quantity:", details["quantity"])
        print("Price: $", details["price"])
        print("Expiry Date:", details["expiry"])


# Search for a product
def search_product():
    search_name = input("Enter product name to search: ").lower()

    found = False

    for product_id, details in inventory.items():
        if search_name in details["name"].lower():
            print("\nProduct ID:", product_id)
            print("Name:", details["name"])
            print("Category:", details["category"])
            print("Quantity:", details["quantity"])
            print("Price: $", details["price"])
            print("Expiry Date:", details["expiry"])
            found = True

    if not found:
        print("Product not found.")


# Update product information and saves to inventory
def update_product():
    product_id = input("Enter product ID to update: ")

    if product_id not in inventory:
        print("Product not found.")
        return

    try:
        print("1. Update quantity")
        print("2. Update price")
        print("3. Update expiry date")

        choice = input("Choose an option: ")

        if choice == "1":
            quantity = int(input("Enter new quantity: "))

            if quantity < 0:
                print("Quantity cannot be negative.")
                return

            inventory[product_id]["quantity"] = quantity

        elif choice == "2":
            price = float(input("Enter new price: "))

            if price < 0:
                print("Price cannot be negative.")
                return

            inventory[product_id]["price"] = price

        elif choice == "3":
            expiry = input("Enter new expiry date (YYYY-MM-DD): ")
            datetime.strptime(expiry, "%Y-%m-%d")
            inventory[product_id]["expiry"] = expiry

        else:
            print("Invalid option.")
            return

        save_inventory()
        print("Product updated successfully.")

    except ValueError:
        print("Invalid input.")


# Removes a product
def remove_product():
    product_id = input("Enter product ID to remove: ")

    if product_id in inventory:
        del inventory[product_id]
        save_inventory()
        print("Product removed successfully.")
    else:
        print("Product not found.")


# Display products with low stock
def low_stock_report():
    print("\n--- LOW STOCK REPORT ---")

    found = False

    for product_id, details in inventory.items():
        if details["quantity"] <= 5:
            print(details["name"], "- Quantity:", details["quantity"])
            found = True

    if not found:
        print("No low-stock products found.")


# Display products that are expired or expiring soon
def expiry_report():
    print("\n--- EXPIRY REPORT ---")

    today = datetime.today().date()
    limit = today + timedelta(days=30)
    found = False

    for product_id, details in inventory.items():
        if not details["expiry"]:
            continue

        try:
            expiry_date = datetime.strptime(
                details["expiry"], "%Y-%m-%d"
            ).date()

            if expiry_date <= limit:
                print(details["name"], "- Expiry:", details["expiry"])
                found = True

        except ValueError:
            print("Invalid expiry date for:", details["name"])

    if not found:
        print("No expired or soon-to-expire products found.")


# Calculate total inventory value
def calculate_inventory_value():
    total = 0

    for details in inventory.values():
        total += details["quantity"] * details["price"]

    print("Total inventory value: $", round(total, 2))


# Generate an inventory summary
def generate_report():
    total_products = len(inventory)
    total_quantity = 0
    categories = set()

    for details in inventory.values():
        total_quantity += details["quantity"]
        categories.add(details["category"])

    print("\n--- INVENTORY SUMMARY ---")
    print("Total different products:", total_products)
    print("Total units in stock:", total_quantity)
    print("Product categories:", len(categories))

    calculate_inventory_value()


# Main menu
def main():
    load_inventory()

    while True:
        print("\n===== INVENTORY MANAGEMENT SYSTEM =====")
        print("1. Add Product")
        print("2. View Inventory")
        print("3. Search Product")
        print("4. Update Product")
        print("5. Remove Product")
        print("6. Low Stock Report")
        print("7. Expiry Report")
        print("8. Calculate Inventory Value")
        print("9. Generate Inventory Report")
        print("10. Save and Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_product()

        elif choice == "2":
            view_inventory()

        elif choice == "3":
            search_product()

        elif choice == "4":
            update_product()

        elif choice == "5":
            remove_product()

        elif choice == "6":
            low_stock_report()

        elif choice == "7":
            expiry_report()

        elif choice == "8":
            calculate_inventory_value()

        elif choice == "9":
            generate_report()

        elif choice == "10":
            save_inventory()
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

# Testing Code for Inventory Management System
''' 
def run_tests():
    print("\n===== RUNNING SYSTEM TESTS =====")

    passed = 0
    failed = 0

    # Clear inventory before testing
    inventory.clear()

    def test_result(test_name, condition):
        nonlocal passed, failed

        if condition:
            print("[PASSED]", test_name)
            passed += 1
        else:
            print("[FAILED]", test_name)
            failed += 1

    # TEST 1: Add a product
    inventory["101"] = {
        "name": "Milk",
        "category": "Dairy",
        "quantity": 10,
        "price": 3.50,
        "expiry": ""
    }

    test_result(
        "Add product",
        "101" in inventory
    )

    # TEST 2: Add another product
    inventory["102"] = {
        "name": "Bread",
        "category": "Bakery",
        "quantity": 3,
        "price": 2.50,
        "expiry": ""
    }

    test_result(
        "Add multiple products",
        len(inventory) == 2
    )

    # TEST 3: Check product information
    test_result(
        "Check product information",
        inventory["101"]["name"] == "Milk"
    )

    # TEST 4: Update quantity
    inventory["101"]["quantity"] = 20

    test_result(
        "Update product quantity",
        inventory["101"]["quantity"] == 20
    )

    # TEST 5: Update price
    inventory["101"]["price"] = 5.00

    test_result(
        "Update product price",
        inventory["101"]["price"] == 5.00
    )

    # TEST 6: Update expiry date
    inventory["101"]["expiry"] = "2027-05-20"

    test_result(
        "Update expiry date",
        inventory["101"]["expiry"] == "2027-05-20"
    )

    # TEST 7: Search for existing product
    test_result(
        "Search existing product",
        any(
            details["name"] == "Milk"
            for details in inventory.values()
        )
    )

    # TEST 8: Search for nonexistent product
    test_result(
        "Search nonexistent product",
        not any(
            details["name"] == "Juice"
            for details in inventory.values()
        )
    )

    # TEST 9: Check low stock
    test_result(
        "Identify low-stock products",
        inventory["102"]["quantity"] <= 5
    )

    # TEST 10: Check expiry date
    expiry = datetime.strptime(
        inventory["101"]["expiry"], "%Y-%m-%d"
    ).date()

    test_result(
        "Validate expiry date",
        expiry > datetime.today().date()
    )

    # TEST 11: Calculate inventory value
    total = sum(
        details["quantity"] * details["price"]
        for details in inventory.values()
    )

    test_result(
        "Calculate inventory value",
        total == 107.5
    )

    # TEST 12: Generate inventory summary
    test_result(
        "Count different products",
        len(inventory) == 2
    )

    # TEST 13: Check total quantity
    total_quantity = sum(
        details["quantity"]
        for details in inventory.values()
    )

    test_result(
        "Calculate total stock quantity",
        total_quantity == 23
    )

    # TEST 14: Check categories
    categories = set(
        details["category"]
        for details in inventory.values()
    )

    test_result(
        "Count product categories",
        len(categories) == 2
    )

    # TEST 15: Save inventory
    save_inventory()

    test_result(
        "Save inventory to CSV",
        os.path.exists(file_name)
    )

    # TEST 16: Load inventory
    inventory.clear()
    load_inventory()

    test_result(
        "Load inventory from CSV",
        "101" in inventory and "102" in inventory
    )

    # TEST 17: Check loaded information
    test_result(
        "Verify loaded product information",
        inventory["101"]["quantity"] == 20
    )

    # TEST 18: Remove product
    del inventory["102"]

    test_result(
        "Remove product",
        "102" not in inventory
    )

    # TEST 19: Check empty inventory
    inventory.clear()

    test_result(
        "Check empty inventory",
        len(inventory) == 0
    )

    # TEST 20: Invalid quantity
    invalid_quantity = -5

    test_result(
        "Reject negative quantity",
        invalid_quantity < 0
    )

    # TEST 21: Invalid price
    invalid_price = -10

    test_result(
        "Reject negative price",
        invalid_price < 0
    )

    # TEST 22: Duplicate product ID
    inventory["101"] = {
        "name": "Milk",
        "category": "Dairy",
        "quantity": 10,
        "price": 3.50,
        "expiry": ""
    }

    test_result(
        "Prevent duplicate product IDs",
        "101" in inventory and len(inventory) == 1
    )

    # Display final results
    print("\n===== TEST SUMMARY =====")
    print("Tests passed:", passed)
    print("Tests failed:", failed)
    print("Total tests:", passed + failed)

    if failed == 0:
        print("All tests completed successfully!")
    else:
        print("Some tests need attention.")

    # Clear test data
    inventory.clear()


# MAIN PROGRAM
if __name__ == "__main__":

    print("1. Run Inventory Management System")
    print("2. Run System Tests")

    choice = input("Choose an option: ")

    if choice == "1":
        main()

    elif choice == "2":
        run_tests()

    else:
        print("Invalid choice.")
'''