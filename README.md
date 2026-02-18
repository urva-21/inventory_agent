# 📦 Inventory Management System

A professional Python-based inventory management system with a modern graphical user interface, secure login, sales tracking, reporting, and AI-powered demand prediction.

---

## 🎯 Features

### Core Functionality
- **Product Management** - Add, update, delete, and view products
- **Sales Management** - Process sales transactions with automatic stock updates
- **Real-time Reports** - View sales statistics, best sellers, and revenue
- **Low Stock Alerts** - Automatic warnings for products running low
- **AI Predictions** - Machine learning-based demand forecasting
- **Data Export** - Export inventory to CSV format

### User Interface
- **Modern GUI** - Clean, professional white mode design
- **Secure Login** - Authentication system with password protection
- **Dual Interface** - Both GUI and console-based options available
- **Interactive Tables** - Sortable product and sales tables
- **Dashboard Cards** - Visual statistics for quick insights
- **Status Bar** - Real-time feedback on operations

---

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. **Clone or download the project**
   ```bash
   cd Desktop/inventory_agent
   ```

2. **Install required packages**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   
   **GUI Version (Recommended):**
   ```bash
   python gui_main.py
   ```
   
   **Console Version:**
   ```bash
   python main.py
   ```

### Default Login Credentials
- **Username:** admin
- **Password:** admin123

---

## 📁 Project Structure

```
inventory_agent/
│
├── gui_main.py              # Main GUI application
├── main.py                  # Console-based application
├── database.py              # Database operations
├── report.py                # Report generation
├── ai_prediction.py         # AI demand prediction
├── launcher.py              # Alternative launcher
├── requirements.txt         # Python dependencies
├── inventory.db             # SQLite database (auto-created)
└── README.md                # This file
```

---

## 🎨 GUI Interface Guide

### Login Screen
- Enter username and password
- Check "Remember me" to save credentials
- Click LOGIN button or press Enter

### Main Application Tabs

#### 1. **Products Tab**
- **Add Product**: Enter name, quantity, and price
- **Update Product**: Select from table, modify fields, click Update
- **Delete Product**: Select from table, click Delete
- **Refresh**: Reload product list
- **Clear**: Clear input fields

#### 2. **Sales Tab**
- **Select Product**: Choose from dropdown
- **Enter Quantity**: Specify units to sell
- **Process Sale**: Complete the transaction
- **View History**: See all past sales in the table below

#### 3. **Reports Tab**
- **Dashboard Cards**: View total sales, best seller, low stock count
- **Refresh Statistics**: Update all statistics
- **Detailed Report**: View comprehensive sales report
- **Low Stock Table**: See products requiring reorder

#### 4. **AI Prediction Tab**
- **Generate Predictions**: Analyze sales trends
- **View Recommendations**: See suggested reorder quantities
- **Trend Analysis**: Identify increasing/decreasing demand

---

## 💻 Console Interface Guide

### Menu Options

1. **Add New Product**
   - Enter product name
   - Enter quantity in stock
   - Enter price per unit
   
2. **Update Product**
   - View all products
   - Enter product ID to update
   - Modify name, quantity, or price
   
3. **Delete Product**
   - View all products
   - Enter product ID to delete
   - Confirm deletion
   
4. **View All Products**
   - Displays formatted table with all products
   - Shows ID, name, quantity, price, and total value
   
5. **Search Product**
   - Enter product name to search
   - Shows matching products
   
6. **Make a Sale**
   - View available products
   - Enter product ID
   - Enter quantity to sell
   - System updates stock automatically
   
7. **View Sales History**
   - Shows all past transactions
   - Displays product, quantity, amount, and date
   
8. **Generate Report**
   - Total revenue calculation
   - Best-selling products
   - Low stock alerts
   - Detailed sales breakdown
   
9. **AI Prediction**
   - Analyzes sales patterns
   - Predicts future demand
   - Suggests reorder quantities
   
10. **Export Data**
    - Exports inventory to CSV file
    - Saves as 'inventory_export.csv'

---

## 🗄️ Database Schema

### Products Table
```sql
CREATE TABLE products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    price REAL NOT NULL
);
```

### Sales Table
```sql
CREATE TABLE sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER NOT NULL,
    product_name TEXT NOT NULL,
    quantity_sold INTEGER NOT NULL,
    total_amount REAL NOT NULL,
    sale_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (product_id) REFERENCES products (id)
);
```

---

## 🤖 AI Prediction Algorithm

The AI prediction module uses simple machine learning to forecast demand:

1. **Data Collection**: Analyzes historical sales data
2. **Trend Detection**: Identifies increasing/decreasing patterns
3. **Average Calculation**: Computes mean demand per product
4. **Prediction Generation**: Forecasts future demand
5. **Reorder Suggestions**: Recommends optimal stock levels

**Requirements**: Minimum 3 sales transactions for accurate predictions

---

## 📊 Module Explanations

### database.py - Data Layer
Handles all database operations using SQLite.

**Key Functions:**
- `setup_database()` - Initialize database and tables
- `add_product(name, qty, price)` - Insert new product
- `view_products()` - Retrieve all products
- `update_product(id, name, qty, price)` - Modify product
- `delete_product(id)` - Remove product
- `record_sale(prod_id, name, qty, amount)` - Log sale
- `view_sales()` - Retrieve sales history
- `get_total_sales()` - Calculate total revenue
- `get_most_sold_product()` - Find best seller
- `update_stock(id, new_qty)` - Update product quantity

### main.py - Console Interface
Command-line interface for the inventory system.

**Features:**
- Menu-driven navigation
- Input validation
- Formatted table displays
- Error handling
- User-friendly prompts

### gui_main.py - Graphical Interface
Modern GUI built with Tkinter.

**Components:**
- `LoginWindow` - Authentication screen
- `InventoryApp` - Main application window
- Tab-based navigation
- Card-based dashboard
- Interactive tables with selection
- Real-time status updates

### report.py - Reporting Engine
Generates various reports and statistics.

**Functions:**
- `generate_sales_report()` - Comprehensive sales report
- `low_stock_alert()` - Products below threshold
- `export_to_csv()` - Data export functionality

### ai_prediction.py - Prediction Engine
Machine learning module for demand forecasting.

**Capabilities:**
- Sales trend analysis
- Demand prediction
- Reorder recommendations
- Pattern recognition

---

## 🎓 Use Cases

### Small Business
- Track inventory in real-time
- Monitor sales and revenue
- Predict restocking needs
- Generate reports for accounting

### Retail Store
- Manage product catalog
- Process daily sales
- Identify best sellers
- Alert on low stock

### Educational Project
- Learn database operations
- Understand GUI development
- Practice Python programming
- Implement AI algorithms

### Warehouse Management
- Monitor stock levels
- Track product movement
- Optimize inventory levels
- Forecast demand

---

## 🛠️ Customization

### Changing Colors (GUI)
Edit the color codes in `gui_main.py`:
- Background colors: `bg="#FFFFFF"`
- Button colors: `bg="#3498DB"`
- Text colors: `fg="#2C3E50"`

### Modifying Low Stock Threshold
Change the threshold value in the code:
```python
if qty < 10:  # Change 10 to your preferred threshold
    status = "Low Stock"
```

### Adding New Features
1. Add database function in `database.py`
2. Create UI element in `gui_main.py`
3. Connect with event handler
4. Test thoroughly

---

## 🔧 Troubleshooting

### Database Locked Error
- Close any other programs accessing the database
- Restart the application
- Check file permissions

### Import Errors
```bash
pip install -r requirements.txt --upgrade
```

### GUI Not Launching
- Verify Tkinter installation: `python -m tkinter`
- Check Python version: `python --version`
- Ensure no syntax errors: `python -m py_compile gui_main.py`

### Sales Not Recording
- Check database connection
- Verify product exists
- Ensure sufficient stock
- Check for negative values

---

## 📝 Requirements

```
tkinter (included with Python)
sqlite3 (included with Python)
datetime (included with Python)
csv (included with Python)
```

No external packages required! This system uses only Python standard library.

---

## 🔐 Security Notes

- Default credentials should be changed in production
- Database file should be backed up regularly
- Consider adding encryption for sensitive data
- Implement user role management for multi-user scenarios

---

## 📈 Future Enhancements

- [ ] Multi-user support with role-based access
- [ ] Barcode scanning integration
- [ ] Email notifications for low stock
- [ ] Cloud database synchronization
- [ ] Mobile app companion
- [ ] Advanced analytics dashboard
- [ ] Invoice generation
- [ ] Customer management module

---

## 🤝 Contributing

Feel free to fork this project and submit pull requests for improvements!

---

## 📄 License

This project is open source and available for educational purposes.

---

## 👨‍💻 Author

Created as a comprehensive inventory management solution for learning and practical use.

---

## 📞 Support

For issues or questions:
1. Check this README thoroughly
2. Review the code comments
3. Test with sample data
4. Verify Python installation

---

## 🎉 Acknowledgments

Built with Python's powerful standard library and Tkinter for the GUI framework.

---

**Version:** 3.0 (Clean White Mode)  
**Last Updated:** February 2026  
**Python Version:** 3.7+
