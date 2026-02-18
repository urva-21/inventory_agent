# AI Prediction module using Machine Learning
# Simple demand forecasting using Linear Regression

import database as db
from datetime import datetime
import sqlite3

# Function to predict future demand
def predict_demand():
    print("\n" + "="*60)
    print("           AI DEMAND PREDICTION")
    print("="*60)
    
    # Get sales data
    sales = db.view_sales()
    
    if len(sales) < 3:
        print("\nNot enough sales data for prediction.")
        print("Make at least 3 sales transactions first!")
        return
    
    # Group sales by product
    product_sales = {}
    
    for sale in sales:
        id, prod_id, prod_name, qty, amount, date = sale
        
        if prod_name not in product_sales:
            product_sales[prod_name] = []
        
        product_sales[prod_name].append(qty)
    
    # Simple prediction using average and trend
    print("\n--- Demand Forecast (Next Week) ---\n")
    
    for product, sales_list in product_sales.items():
        # Calculate average demand
        avg_demand = sum(sales_list) / len(sales_list)
        
        # Simple trend: compare recent vs older sales
        if len(sales_list) >= 3:
            recent_avg = sum(sales_list[-3:]) / 3
            older_avg = sum(sales_list[:-3]) / max(1, len(sales_list) - 3) if len(sales_list) > 3 else avg_demand
            
            # Calculate trend
            if recent_avg > older_avg:
                trend = "Increasing"
                predicted = int(recent_avg * 1.2)  # 20% increase
            elif recent_avg < older_avg:
                trend = "Decreasing"
                predicted = int(recent_avg * 0.8)  # 20% decrease
            else:
                trend = "Stable"
                predicted = int(avg_demand)
        else:
            trend = "Stable"
            predicted = int(avg_demand)
        
        # Get current stock
        products = db.view_products()
        current_stock = 0
        for p in products:
            if p[1] == product:
                current_stock = p[2]
                break
        
        # Calculate reorder suggestion
        if predicted > current_stock:
            reorder = predicted - current_stock + 10  # Add buffer
            status = "⚠ Reorder Needed"
        else:
            reorder = 0
            status = "✓ Stock Sufficient"
        
        # Display prediction
        print(f"Product: {product}")
        print(f"  Current Stock: {current_stock} units")
        print(f"  Average Past Demand: {avg_demand:.1f} units")
        print(f"  Trend: {trend}")
        print(f"  Predicted Demand: {predicted} units")
        print(f"  Reorder Suggestion: {reorder} units")
        print(f"  Status: {status}")
        print()
    
    print("="*60)

# Advanced prediction using sklearn (if available)
def advanced_prediction():
    try:
        from sklearn.linear_model import LinearRegression
        import numpy as np
        
        print("\n--- Advanced ML Prediction ---")
        
        # Get sales data
        conn = sqlite3.connect("inventory.db")
        cur = conn.cursor()
        cur.execute("SELECT product_name, quantity_sold, sale_date FROM sales ORDER BY sale_date")
        sales = cur.fetchall()
        conn.close()
        
        if len(sales) < 5:
            print("Need at least 5 sales for advanced prediction!")
            return
        
        # Group by product
        product_sales = {}
        for sale in sales:
            prod_name, qty, date = sale
            if prod_name not in product_sales:
                product_sales[prod_name] = []
            product_sales[prod_name].append(qty)
        
        # Train model for each product
        for product, quantities in product_sales.items():
            if len(quantities) < 3:
                continue
            
            # Prepare data for linear regression
            X = np.array(range(len(quantities))).reshape(-1, 1)
            y = np.array(quantities)
            
            # Create and train model
            model = LinearRegression()
            model.fit(X, y)
            
            # Predict next value
            next_index = len(quantities)
            prediction = model.predict([[next_index]])[0]
            prediction = max(0, int(prediction))  # Ensure non-negative
            
            print(f"\n{product}:")
            print(f"  Historical sales: {quantities}")
            print(f"  Next predicted demand: {prediction} units")
        
    except ImportError:
        print("Install scikit-learn for advanced predictions:")
        print("pip install scikit-learn")
