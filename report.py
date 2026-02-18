# Report module for generating sales reports
# This file creates visual reports and summaries

import database as db

# Function to show detailed sales report
def show_sales_report():
    print("\n" + "="*60)
    print("           DETAILED SALES REPORT")
    print("="*60)
    
    # Get all sales data
    sales = db.view_sales()
    
    if len(sales) == 0:
        print("No sales data available!")
        return
    
    # Calculate statistics
    total_revenue = 0
    product_sales = {}
    
    for sale in sales:
        id, prod_id, prod_name, qty, amount, date = sale
        total_revenue += amount
        
        # Track quantity sold per product
        if prod_name in product_sales:
            product_sales[prod_name] += qty
        else:
            product_sales[prod_name] = qty
    
    # Display summary
    print(f"\nTotal Number of Sales: {len(sales)}")
    print(f"Total Revenue Generated: ₹{total_revenue:.2f}")
    
    # Show top selling products
    print("\n--- Top Selling Products ---")
    sorted_products = sorted(product_sales.items(), key=lambda x: x[1], reverse=True)
    
    for i, (product, qty) in enumerate(sorted_products[:5], 1):
        print(f"{i}. {product}: {qty} units sold")
    
    # Show product-wise performance
    print("\n--- Product-wise Performance ---")
    products = db.view_products()
    
    print(f"{'Product':<20} {'In Stock':<12} {'Sold':<12} {'Status'}")
    print("-" * 60)
    
    for product in products:
        id, name, stock, price = product
        sold = product_sales.get(name, 0)
        
        # Determine status
        if stock < 10:
            status = "⚠ Low Stock"
        elif sold > 50:
            status = "🔥 Hot Selling"
        else:
            status = "✓ Normal"
        
        print(f"{name:<20} {stock:<12} {sold:<12} {status}")
    
    print("="*60)

# Function to export report to text file
def export_report_to_file():
    with open("sales_report.txt", "w") as file:
        file.write("INVENTORY SALES REPORT\n")
        file.write("="*50 + "\n\n")
        
        # Get data
        total_sales = db.get_total_sales()
        most_sold = db.get_most_sold_product()
        
        file.write(f"Total Sales: ₹{total_sales:.2f}\n")
        file.write(f"Most Sold Product: {most_sold[0]} ({most_sold[1]} units)\n\n")
        
        file.write("All Sales:\n")
        file.write("-"*50 + "\n")
        
        sales = db.view_sales()
        for sale in sales:
            id, prod_id, prod_name, qty, amount, date = sale
            file.write(f"{prod_name} | Qty: {qty} | Amount: ₹{amount:.2f} | {date}\n")
    
    print("Report exported to sales_report.txt")
