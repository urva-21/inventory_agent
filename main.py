# Main file for Inventory Management System
# This is the entry point of our application

import database as db
import report
import os

# Clear screen function for better display
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# Show main menu
def show_menu():
    print("\n" + "="*50)
    print("     INVENTORY MANAGEMENT SYSTEM")
    print("="*50)
    print("1. Add New Product")
    print("2. View All Products")
    print("3. Update Product")
    print("4. Delete Product")
    print("5. Add Stock")
    print("6. Make a Sale")
    print("7. View Sales History")
    print("8. Generate Report")
    print("9. Check Low Stock")
    print("10. AI Demand Prediction")
    print("0. Exit")
    print("="*50)

# Function to add new product
def add_product():
    print("\n--- Add New Product ---")
    name = input("Enter product name: ")
    
    # Input validation for quantity
    try:
        quantity = int(input("Enter quantity: "))
        price = float(input("Enter price: "))
    except:
        print("Error! Please enter valid numbers.")
        return
    
    # Add to database
    db.add_product(name, quantity, price)
    print(f"✓ Product '{name}' added successfully!")

# Function to view all products
def view_all_products():
    print("\n--- All Products ---")
    products = db.view_products()
    
    if len(products) == 0:
        print("No products found!")
        return
    
    # Display in table format
    print(f"{'ID':<5} {'Name':<20} {'Quantity':<10} {'Price':<10}")
    print("-" * 50)
    
    for product in products:
        id, name, qty, price = product
        print(f"{id:<5} {name:<20} {qty:<10} ₹{price:<10.2f}")

# Function to update product
def update_product():
    view_all_products()
    print("\n--- Update Product ---")
    
    try:
        product_id = int(input("Enter product ID to update: "))
    except:
        print("Invalid ID!")
        return
    
    # Check if product exists
    product = db.get_product_by_id(product_id)
    if not product:
        print("Product not found!")
        return
    
    print(f"Current details: {product[1]}, Qty: {product[2]}, Price: ₹{product[3]}")
    
    # Get new details
    name = input("Enter new name (or press Enter to keep same): ")
    if name == "":
        name = product[1]
    
    qty_input = input("Enter new quantity (or press Enter to keep same): ")
    qty = int(qty_input) if qty_input else product[2]
    
    price_input = input("Enter new price (or press Enter to keep same): ")
    price = float(price_input) if price_input else product[3]
    
    # Update in database
    db.update_product(product_id, name, qty, price)
    print("✓ Product updated successfully!")

# Function to delete product
def delete_product():
    view_all_products()
    print("\n--- Delete Product ---")
    
    try:
        product_id = int(input("Enter product ID to delete: "))
    except:
        print("Invalid ID!")
        return
    
    # Confirm deletion
    confirm = input("Are you sure? (yes/no): ")
    if confirm.lower() == 'yes':
        db.delete_product(product_id)
        print("✓ Product deleted successfully!")
    else:
        print("Deletion cancelled.")

# Function to add stock
def add_stock():
    view_all_products()
    print("\n--- Add Stock ---")
    
    try:
        product_id = int(input("Enter product ID: "))
        add_qty = int(input("Enter quantity to add: "))
    except:
        print("Invalid input!")
        return
    
    # Get current product
    product = db.get_product_by_id(product_id)
    if not product:
        print("Product not found!")
        return
    
    # Calculate new quantity
    new_qty = product[2] + add_qty
    
    # Update stock
    db.update_stock(product_id, new_qty)
    print(f"✓ Stock updated! New quantity: {new_qty}")

# Function to make a sale
def make_sale():
    view_all_products()
    print("\n--- Make a Sale ---")
    
    try:
        product_id = int(input("Enter product ID: "))
        sale_qty = int(input("Enter quantity to sell: "))
    except:
        print("Invalid input!")
        return
    
    # Get product details
    product = db.get_product_by_id(product_id)
    if not product:
        print("Product not found!")
        return
    
    id, name, current_qty, price = product
    
    # Check if enough stock available
    if sale_qty > current_qty:
        print(f"Error! Only {current_qty} units available.")
        return
    
    # Calculate sale amount
    total_amount = sale_qty * price
    
    # Reduce stock
    new_qty = current_qty - sale_qty
    db.update_stock(product_id, new_qty)
    
    # Record sale in database
    db.record_sale(product_id, name, sale_qty, total_amount)
    
    print(f"\n✓ Sale completed!")
    print(f"Product: {name}")
    print(f"Quantity sold: {sale_qty}")
    print(f"Total amount: ₹{total_amount:.2f}")
    print(f"Remaining stock: {new_qty}")
    
    # Show low stock alert if needed
    if new_qty < 10:
        print(f"\n⚠ WARNING: Low stock! Only {new_qty} units left.")

# Function to view sales history
def view_sales():
    print("\n--- Sales History ---")
    sales = db.view_sales()
    
    if len(sales) == 0:
        print("No sales recorded yet!")
        return
    
    # Display sales
    print(f"{'ID':<5} {'Product':<20} {'Qty Sold':<10} {'Amount':<12} {'Date'}")
    print("-" * 70)
    
    for sale in sales:
        id, prod_id, prod_name, qty, amount, date = sale
        print(f"{id:<5} {prod_name:<20} {qty:<10} ₹{amount:<11.2f} {date}")

# Function to check low stock items
def check_low_stock():
    print("\n--- Low Stock Alert ---")
    products = db.view_products()
    
    low_stock_found = False
    
    for product in products:
        id, name, qty, price = product
        if qty < 10:
            # Calculate suggested reorder quantity
            reorder_qty = 20 - qty
            print(f"⚠ {name}: Only {qty} units left (Reorder: {reorder_qty} units)")
            low_stock_found = True
    
    if not low_stock_found:
        print("✓ All products have sufficient stock!")

# Function to generate report
def generate_report():
    print("\n--- Sales Report ---")
    
    # Get total sales
    total_sales = db.get_total_sales()
    print(f"Total Sales Amount: ₹{total_sales:.2f}")
    
    # Get most sold product
    most_sold = db.get_most_sold_product()
    print(f"Most Sold Product: {most_sold[0]} ({most_sold[1]} units)")
    
    # Ask if user wants detailed report
    choice = input("\nGenerate detailed report? (yes/no): ")
    if choice.lower() == 'yes':
        report.show_sales_report()

# Function for AI prediction
def ai_prediction():
    # Import here to avoid errors if sklearn not installed
    try:
        import ai_prediction
        ai_prediction.predict_demand()
    except ImportError:
        print("\nAI Prediction requires sklearn library.")
        print("Install it using: pip install scikit-learn")
    except:
        print("\nNot enough data for prediction yet.")
        print("Make some sales first to use this feature!")

# Main program loop
def main():
    while True:
        show_menu()
        choice = input("\nEnter your choice: ")
        
        if choice == '1':
            add_product()
        elif choice == '2':
            view_all_products()
        elif choice == '3':
            update_product()
        elif choice == '4':
            delete_product()
        elif choice == '5':
            add_stock()
        elif choice == '6':
            make_sale()
        elif choice == '7':
            view_sales()
        elif choice == '8':
            generate_report()
        elif choice == '9':
            check_low_stock()
        elif choice == '10':
            ai_prediction()
        elif choice == '0':
            print("\nThank you for using Inventory Management System!")
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")
        
        input("\nPress Enter to continue...")
        clear_screen()

# Start the program
if __name__ == "__main__":
    print("Initializing Inventory Management System...")
    main()
