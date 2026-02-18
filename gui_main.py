# GUI Frontend for Inventory Management System
# Clean Professional White Mode Design

from tkinter import *
from tkinter import ttk, messagebox
import database as db
import report
import ai_prediction

# Login Window Class
class LoginWindow:
    def __init__(self):
        self.login_window = Tk()
        self.login_window.title("Login - Inventory System")
        self.login_window.geometry("480x550")
        self.login_window.configure(bg="#FFFFFF")
        self.login_window.resizable(False, False)
        
        # Center window on screen
        self.center_window()
        
        self.create_login_ui()
        
    def center_window(self):
        self.login_window.update_idletasks()
        width = self.login_window.winfo_width()
        height = self.login_window.winfo_height()
        x = (self.login_window.winfo_screenwidth() // 2) - (width // 2)
        y = (self.login_window.winfo_screenheight() // 2) - (height // 2)
        self.login_window.geometry(f'{width}x{height}+{x}+{y}')
    
    def create_login_ui(self):
        # Clean header
        header_frame = Frame(self.login_window, bg="#FFFFFF", height=120)
        header_frame.pack(fill=X)
        
        # Subtle top border
        Frame(header_frame, bg="#E0E0E0", height=1).pack(fill=X)
        
        # App icon/logo
        Label(header_frame, text="📦", font=("Arial", 40),
              bg="#FFFFFF", fg="#5A5A5A").pack(pady=15)
        
        Label(header_frame, text="INVENTORY SYSTEM",
              font=("Arial", 18, "bold"), bg="#FFFFFF",
              fg="#2C3E50").pack()
        
        Label(header_frame, text="Professional Management Solution",
              font=("Arial", 9), bg="#FFFFFF",
              fg="#95A5A6").pack(pady=(5, 10))
        
        # Main content frame
        main_frame = Frame(self.login_window, bg="#FFFFFF")
        main_frame.pack(fill=BOTH, expand=True, padx=50, pady=30)
        
        # Welcome text
        Label(main_frame, text="Welcome Back",
              font=("Arial", 22, "bold"), bg="#FFFFFF",
              fg="#2C3E50").pack(pady=(0, 5))
        
        Label(main_frame, text="Please login to continue",
              font=("Arial", 10), bg="#FFFFFF",
              fg="#7F8C8D").pack(pady=(0, 30))
        
        # Username frame
        user_container = Frame(main_frame, bg="#FFFFFF")
        user_container.pack(fill=X, pady=10)
        
        Label(user_container, text="Username",
              font=("Arial", 10, "bold"), bg="#FFFFFF",
              fg="#5A5A5A").pack(anchor=W)
        
        self.username_entry = Entry(user_container, font=("Arial", 11),
                                    bg="#F8F9FA", fg="#2C3E50",
                                    insertbackground="#3498DB",
                                    relief=SOLID, bd=1,
                                    highlightthickness=1,
                                    highlightbackground="#E0E0E0",
                                    highlightcolor="#3498DB")
        self.username_entry.pack(fill=X, ipady=10, pady=(5, 0))
        self.username_entry.insert(0, "admin")
        
        # Password frame
        pass_container = Frame(main_frame, bg="#FFFFFF")
        pass_container.pack(fill=X, pady=10)
        
        Label(pass_container, text="Password",
              font=("Arial", 10, "bold"), bg="#FFFFFF",
              fg="#5A5A5A").pack(anchor=W)
        
        self.password_entry = Entry(pass_container, font=("Arial", 11),
                                    bg="#F8F9FA", fg="#2C3E50",
                                    insertbackground="#3498DB",
                                    relief=SOLID, bd=1, show="●",
                                    highlightthickness=1,
                                    highlightbackground="#E0E0E0",
                                    highlightcolor="#3498DB")
        self.password_entry.pack(fill=X, ipady=10, pady=(5, 0))
        self.password_entry.insert(0, "admin123")
        
        # Remember me checkbox
        remember_frame = Frame(main_frame, bg="#FFFFFF")
        remember_frame.pack(fill=X, pady=(15, 0))
        
        self.remember_var = BooleanVar()
        Checkbutton(remember_frame, text="Remember me",
                   variable=self.remember_var, bg="#FFFFFF",
                   fg="#7F8C8D", selectcolor="#FFFFFF",
                   activebackground="#FFFFFF",
                   font=("Arial", 9)).pack(anchor=W)
        
        # Login button
        self.login_btn = Button(main_frame, text="LOGIN",
                                command=self.validate_login,
                                font=("Arial", 11, "bold"),
                                bg="#3498DB", fg="#FFFFFF",
                                relief=FLAT, cursor="hand2",
                                activebackground="#2980B9",
                                activeforeground="#FFFFFF",
                                borderwidth=0)
        self.login_btn.pack(fill=X, ipady=12, pady=(25, 10))
        
        # Bind Enter key to login
        self.password_entry.bind('<Return>', lambda e: self.validate_login())
        
        # Footer info
        footer_frame = Frame(main_frame, bg="#FFFFFF")
        footer_frame.pack(side=BOTTOM, fill=X, pady=(20, 0))
        
        Label(footer_frame, text="Default credentials: admin / admin123",
              font=("Arial", 9), bg="#FFFFFF",
              fg="#95A5A6").pack()
        
    def validate_login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        # Simple validation (can be enhanced with database)
        if username == "admin" and password == "admin123":
            self.login_window.destroy()
            self.open_main_app()
        else:
            messagebox.showerror("Login Failed",
                               "Invalid username or password!\n\nHint: admin / admin123",
                               parent=self.login_window)
            self.password_entry.delete(0, END)
            self.password_entry.focus()
    
    def open_main_app(self):
        root = Tk()
        app = InventoryApp(root)
        root.mainloop()
    
    def run(self):
        self.login_window.mainloop()


# Main window class
class InventoryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Inventory Management System")
        self.root.geometry("1200x750")
        self.root.configure(bg="#F5F6F7")
        
        # Set minimum window size
        self.root.minsize(1000, 650)
        
        # Create main container
        self.create_header()
        self.create_tabs()
        
        # Status bar at bottom
        self.create_status_bar()
    
    # Create clean professional header
    def create_header(self):
        header = Frame(self.root, bg="#FFFFFF", height=90)
        header.pack(fill=X)
        
        # Subtle top border
        Frame(header, bg="#E0E0E0", height=1).pack(fill=X)
        
        # Left side - Logo and Title
        left_frame = Frame(header, bg="#FFFFFF")
        left_frame.pack(side=LEFT, padx=30, pady=20)
        
        title_frame = Frame(left_frame, bg="#FFFFFF")
        title_frame.pack(side=LEFT)
        
        Label(title_frame, text="📦", font=("Arial", 32),
              bg="#FFFFFF", fg="#5A5A5A").pack(side=LEFT, padx=(0, 15))
        
        title_text = Frame(title_frame, bg="#FFFFFF")
        title_text.pack(side=LEFT)
        
        Label(title_text, text="INVENTORY MANAGEMENT", 
              font=("Arial", 17, "bold"), 
              bg="#FFFFFF", fg="#2C3E50").pack(anchor=W)
        
        Label(title_text, text="Professional Business Solution",
              font=("Arial", 9), bg="#FFFFFF",
              fg="#95A5A6").pack(anchor=W)
        
        # Right side - User info
        right_frame = Frame(header, bg="#FFFFFF")
        right_frame.pack(side=RIGHT, padx=30, pady=20)
        
        Label(right_frame, text="Admin",
              font=("Arial", 11, "bold"), bg="#FFFFFF",
              fg="#2C3E50").pack(anchor=E)
        
        Label(right_frame, text="Logged in",
              font=("Arial", 9), bg="#FFFFFF",
              fg="#95A5A6").pack(anchor=E)
        
        # Bottom border
        Frame(header, bg="#E0E0E0", height=1).pack(side=BOTTOM, fill=X)
    
    # Create clean status bar
    def create_status_bar(self):
        status_bar = Frame(self.root, bg="#FFFFFF", height=30)
        status_bar.pack(side=BOTTOM, fill=X)
        
        # Top border
        Frame(status_bar, bg="#E0E0E0", height=1).pack(fill=X)
        
        from datetime import datetime
        current_time = datetime.now().strftime("%B %d, %Y | %I:%M %p")
        
        Label(status_bar, text=f"{current_time}",
              bg="#FFFFFF", fg="#7F8C8D",
              font=("Arial", 9)).pack(side=LEFT, padx=20, pady=6)
        
        self.status_label = Label(status_bar, text="Ready",
                                 bg="#FFFFFF", fg="#27AE60",
                                 font=("Arial", 9, "bold"))
        self.status_label.pack(side=RIGHT, padx=20, pady=6)
    
    def update_status(self, message, color="#27AE60"):
        self.status_label.config(text=message, fg=color)
        self.root.after(3000, lambda: self.status_label.config(text="Ready", fg="#27AE60"))
    
    # Create clean tabbed interface
    def create_tabs(self):
        # Style configuration for notebook
        style = ttk.Style()
        style.theme_use('default')
        
        style.configure('TNotebook', background='#F5F6F7', borderwidth=0)
        style.configure('TNotebook.Tab', 
                       background='#E8EAED',
                       foreground='#5A5A5A',
                       padding=[18, 10],
                       font=('Arial', 10, 'bold'))
        style.map('TNotebook.Tab',
                 background=[('selected', '#FFFFFF')],
                 foreground=[('selected', '#2C3E50')],
                 expand=[('selected', [1, 1, 1, 0])])
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=BOTH, expand=True, padx=15, pady=(10, 0))
        
        # Create different tabs
        self.create_products_tab()
        self.create_sales_tab()
        self.create_reports_tab()
        self.create_prediction_tab()
    
    # Tab 1: Products Management - Clean White Design
    def create_products_tab(self):
        products_tab = Frame(self.notebook, bg="#F5F6F7")
        self.notebook.add(products_tab, text="  Products  ")
        
        # Top container for input
        top_container = Frame(products_tab, bg="#F5F6F7")
        top_container.pack(fill=X, padx=20, pady=20)
        
        # Input frame with clean card design
        input_frame = Frame(top_container, bg="#FFFFFF", relief=SOLID, bd=1, highlightbackground="#E0E0E0")
        input_frame.pack(fill=X)
        
        # Title bar
        title_bar = Frame(input_frame, bg="#F8F9FA", height=40)
        title_bar.pack(fill=X)
        
        Label(title_bar, text="Add/Update Product",
              font=("Arial", 12, "bold"), bg="#F8F9FA",
              fg="#2C3E50").pack(side=LEFT, padx=15, pady=10)
        
        # Input fields container
        fields_container = Frame(input_frame, bg="#FFFFFF")
        fields_container.pack(fill=X, padx=20, pady=20)
        
        # Grid layout for inputs
        Label(fields_container, text="Product Name",
              font=("Arial", 9, "bold"), bg="#FFFFFF",
              fg="#5A5A5A").grid(row=0, column=0, sticky=W, pady=(0, 5))
        
        self.product_name = Entry(fields_container, font=("Arial", 11),
                                 bg="#F8F9FA", relief=SOLID, bd=1,
                                 highlightthickness=1,
                                 highlightbackground="#E0E0E0",
                                 highlightcolor="#3498DB")
        self.product_name.grid(row=1, column=0, sticky=EW, ipady=8, padx=(0, 10))
        
        Label(fields_container, text="Quantity",
              font=("Arial", 9, "bold"), bg="#FFFFFF",
              fg="#5A5A5A").grid(row=0, column=1, sticky=W, pady=(0, 5))
        
        self.product_qty = Entry(fields_container, font=("Arial", 11),
                                bg="#F8F9FA", relief=SOLID, bd=1,
                                highlightthickness=1,
                                highlightbackground="#E0E0E0",
                                highlightcolor="#3498DB")
        self.product_qty.grid(row=1, column=1, sticky=EW, ipady=8, padx=(0, 10))
        
        Label(fields_container, text="Price (₹)",
              font=("Arial", 9, "bold"), bg="#FFFFFF",
              fg="#5A5A5A").grid(row=0, column=2, sticky=W, pady=(0, 5))
        
        self.product_price = Entry(fields_container, font=("Arial", 11),
                                  bg="#F8F9FA", relief=SOLID, bd=1,
                                  highlightthickness=1,
                                  highlightbackground="#E0E0E0",
                                  highlightcolor="#3498DB")
        self.product_price.grid(row=1, column=2, sticky=EW, ipady=8)
        
        # Configure grid weights
        fields_container.columnconfigure(0, weight=2)
        fields_container.columnconfigure(1, weight=1)
        fields_container.columnconfigure(2, weight=1)
        
        # Buttons frame
        btn_container = Frame(input_frame, bg="#FFFFFF")
        btn_container.pack(fill=X, padx=20, pady=(0, 20))
        
        # Clean styled buttons
        Button(btn_container, text="Add Product", command=self.add_product,
               bg="#27AE60", fg="white", font=("Arial", 10, "bold"),
               relief=FLAT, cursor="hand2", activebackground="#229954",
               width=14, borderwidth=0).pack(side=LEFT, padx=(0, 8), ipady=8)
        
        Button(btn_container, text="Update", command=self.update_product,
               bg="#3498DB", fg="white", font=("Arial", 10, "bold"),
               relief=FLAT, cursor="hand2", activebackground="#2980B9",
               width=12, borderwidth=0).pack(side=LEFT, padx=4, ipady=8)
        
        Button(btn_container, text="Delete", command=self.delete_product,
               bg="#E74C3C", fg="white", font=("Arial", 10, "bold"),
               relief=FLAT, cursor="hand2", activebackground="#C0392B",
               width=12, borderwidth=0).pack(side=LEFT, padx=4, ipady=8)
        
        Button(btn_container, text="Refresh", command=self.load_products,
               bg="#95A5A6", fg="white", font=("Arial", 10, "bold"),
               relief=FLAT, cursor="hand2", activebackground="#7F8C8D",
               width=12, borderwidth=0).pack(side=LEFT, padx=4, ipady=8)
        
        Button(btn_container, text="Clear", command=self.clear_product_fields,
               bg="#BDC3C7", fg="white", font=("Arial", 10, "bold"),
               relief=FLAT, cursor="hand2", activebackground="#95A5A6",
               width=12, borderwidth=0).pack(side=LEFT, padx=4, ipady=8)
        
        # Products table container with clean card design
        table_container = Frame(products_tab, bg="#FFFFFF", relief=SOLID, bd=1, highlightbackground="#E0E0E0")
        table_container.pack(fill=BOTH, expand=True, padx=20, pady=(0, 20))
        
        # Table title bar
        table_title_bar = Frame(table_container, bg="#F8F9FA", height=40)
        table_title_bar.pack(fill=X)
        
        Label(table_title_bar, text="Product Inventory",
              font=("Arial", 12, "bold"), bg="#F8F9FA",
              fg="#2C3E50").pack(side=LEFT, padx=15, pady=10)
        
        # Table frame
        table_frame = Frame(table_container, bg="#FFFFFF")
        table_frame.pack(fill=BOTH, expand=True, padx=15, pady=15)
        
        # Scrollbars
        scroll_y = Scrollbar(table_frame, orient=VERTICAL)
        scroll_x = Scrollbar(table_frame, orient=HORIZONTAL)
        
        # Configure treeview style - Clean and professional
        style = ttk.Style()
        style.configure("Treeview",
                       background="#FFFFFF",
                       foreground="#2C3E50",
                       rowheight=28,
                       fieldbackground="#FFFFFF",
                       font=("Arial", 10))
        style.configure("Treeview.Heading",
                       background="#E8EAED",
                       foreground="#2C3E50",
                       font=("Arial", 10, "bold"),
                       relief=FLAT)
        style.map('Treeview',
                 background=[('selected', '#3498DB')],
                 foreground=[('selected', 'white')])
        
        # Treeview for products
        self.products_table = ttk.Treeview(table_frame, 
                                          columns=("id", "name", "qty", "price", "status"),
                                          yscrollcommand=scroll_y.set,
                                          xscrollcommand=scroll_x.set,
                                          style="Treeview")
        
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.config(command=self.products_table.yview)
        scroll_x.config(command=self.products_table.xview)
        
        # Define columns
        self.products_table.heading("id", text="ID")
        self.products_table.heading("name", text="Product Name")
        self.products_table.heading("qty", text="Quantity")
        self.products_table.heading("price", text="Price (₹)")
        self.products_table.heading("status", text="Stock Status")
        
        self.products_table.column("id", width=60, anchor=CENTER)
        self.products_table.column("name", width=280, anchor=W)
        self.products_table.column("qty", width=120, anchor=CENTER)
        self.products_table.column("price", width=140, anchor=CENTER)
        self.products_table.column("status", width=180, anchor=CENTER)
        
        self.products_table['show'] = 'headings'
        self.products_table.pack(fill=BOTH, expand=True)
        
        # Bind selection event
        self.products_table.bind('<ButtonRelease-1>', self.get_selected_product)
        
        # Load products on start
        self.load_products()
    
    # Tab 2: Sales Management - Clean White Design
    def create_sales_tab(self):
        sales_tab = Frame(self.notebook, bg="#F5F6F7")
        self.notebook.add(sales_tab, text="  Sales  ")
        
        # Sale input card
        top_container = Frame(sales_tab, bg="#F5F6F7")
        top_container.pack(fill=X, padx=20, pady=20)
        
        sale_card = Frame(top_container, bg="#FFFFFF", relief=SOLID, bd=1, highlightbackground="#E0E0E0")
        sale_card.pack(fill=X)
        
        # Title bar
        title_bar = Frame(sale_card, bg="#F8F9FA", height=40)
        title_bar.pack(fill=X)
        
        Label(title_bar, text="Process New Sale",
              font=("Arial", 12, "bold"), bg="#F8F9FA",
              fg="#2C3E50").pack(side=LEFT, padx=15, pady=10)
        
        # Input container
        input_container = Frame(sale_card, bg="#FFFFFF")
        input_container.pack(fill=X, padx=20, pady=20)
        
        # Product selection
        Label(input_container, text="Select Product",
              font=("Arial", 9, "bold"), bg="#FFFFFF",
              fg="#5A5A5A").grid(row=0, column=0, sticky=W, pady=(0, 5))
        
        self.sale_product_var = StringVar()
        self.sale_product_dropdown = ttk.Combobox(input_container, 
                                                 textvariable=self.sale_product_var,
                                                 width=38, state='readonly',
                                                 font=("Arial", 11))
        self.sale_product_dropdown.grid(row=1, column=0, sticky=EW, ipady=6, padx=(0, 10))
        
        # Quantity
        Label(input_container, text="Quantity to Sell",
              font=("Arial", 9, "bold"), bg="#FFFFFF",
              fg="#5A5A5A").grid(row=0, column=1, sticky=W, pady=(0, 5))
        
        self.sale_qty = Entry(input_container, font=("Arial", 11),
                             bg="#F8F9FA", relief=SOLID, bd=1,
                             highlightthickness=1,
                             highlightbackground="#E0E0E0",
                             highlightcolor="#3498DB")
        self.sale_qty.grid(row=1, column=1, sticky=EW, ipady=8)
        
        # Configure weights
        input_container.columnconfigure(0, weight=2)
        input_container.columnconfigure(1, weight=1)
        
        # Buttons
        btn_container = Frame(sale_card, bg="#FFFFFF")
        btn_container.pack(fill=X, padx=20, pady=(0, 20))
        
        Button(btn_container, text="Process Sale", command=self.make_sale,
               bg="#27AE60", fg="white", font=("Arial", 11, "bold"),
               relief=FLAT, cursor="hand2", activebackground="#229954",
               width=16, borderwidth=0).pack(side=LEFT, padx=(0, 8), ipady=10)
        
        Button(btn_container, text="Load Products", command=self.load_sale_products,
               bg="#3498DB", fg="white", font=("Arial", 11, "bold"),
               relief=FLAT, cursor="hand2", activebackground="#2980B9",
               width=16, borderwidth=0).pack(side=LEFT, ipady=10)
        
        # Sales history card
        history_container = Frame(sales_tab, bg="#FFFFFF", relief=SOLID, bd=1, highlightbackground="#E0E0E0")
        history_container.pack(fill=BOTH, expand=True, padx=20, pady=(0, 20))
        
        # Title bar
        history_title = Frame(history_container, bg="#F8F9FA", height=40)
        history_title.pack(fill=X)
        
        Label(history_title, text="Sales History & Transactions",
              font=("Arial", 12, "bold"), bg="#F8F9FA",
              fg="#2C3E50").pack(side=LEFT, padx=15, pady=10)
        
        # Table frame
        history_frame = Frame(history_container, bg="white")
        history_frame.pack(fill=BOTH, expand=True, padx=15, pady=15)
        
        # Scrollbar
        scroll_y = Scrollbar(history_frame, orient=VERTICAL)
        
        # Sales table
        self.sales_table = ttk.Treeview(history_frame,
                                       columns=("id", "product", "qty", "amount", "date"),
                                       yscrollcommand=scroll_y.set,
                                       style="Treeview")
        
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_y.config(command=self.sales_table.yview)
        
        self.sales_table.heading("id", text="Sale ID")
        self.sales_table.heading("product", text="Product")
        self.sales_table.heading("qty", text="Quantity")
        self.sales_table.heading("amount", text="Amount (₹)")
        self.sales_table.heading("date", text="Date & Time")
        
        self.sales_table.column("id", width=80, anchor=CENTER)
        self.sales_table.column("product", width=250, anchor=W)
        self.sales_table.column("qty", width=120, anchor=CENTER)
        self.sales_table.column("amount", width=150, anchor=CENTER)
        self.sales_table.column("date", width=200, anchor=CENTER)
        
        self.sales_table['show'] = 'headings'
        self.sales_table.pack(fill=BOTH, expand=True)
        
        # Load sales and products
        self.load_sales()
        self.load_sale_products()
    
    # Tab 3: Reports - Clean White Dashboard
    def create_reports_tab(self):
        reports_tab = Frame(self.notebook, bg="#F5F6F7")
        self.notebook.add(reports_tab, text="  Reports  ")
        
        # Dashboard cards container
        dashboard_frame = Frame(reports_tab, bg="#F5F6F7")
        dashboard_frame.pack(fill=X, padx=20, pady=20)
        
        # Create clean stat cards
        cards_container = Frame(dashboard_frame, bg="#F5F6F7")
        cards_container.pack(fill=X)
        
        # Card 1: Total Sales
        card1 = Frame(cards_container, bg="#FFFFFF", relief=SOLID, bd=1, highlightbackground="#E0E0E0")
        card1.pack(side=LEFT, fill=BOTH, expand=True, padx=(0, 10))
        
        # Top accent bar
        Frame(card1, bg="#3498DB", height=3).pack(fill=X)
        
        card1_content = Frame(card1, bg="#FFFFFF")
        card1_content.pack(fill=BOTH, expand=True, padx=20, pady=20)
        
        Label(card1_content, text="💰", font=("Arial", 28),
              bg="#FFFFFF", fg="#7F8C8D").pack()
        Label(card1_content, text="Total Sales",
              font=("Arial", 10), bg="#FFFFFF",
              fg="#95A5A6").pack(pady=(5, 0))
        self.total_sales_label = Label(card1_content, text="₹0.00",
                                       font=("Arial", 20, "bold"),
                                       bg="#FFFFFF", fg="#2C3E50")
        self.total_sales_label.pack(pady=(5, 0))
        
        # Card 2: Most Sold Product
        card2 = Frame(cards_container, bg="#FFFFFF", relief=SOLID, bd=1, highlightbackground="#E0E0E0")
        card2.pack(side=LEFT, fill=BOTH, expand=True, padx=5)
        
        Frame(card2, bg="#27AE60", height=3).pack(fill=X)
        
        card2_content = Frame(card2, bg="#FFFFFF")
        card2_content.pack(fill=BOTH, expand=True, padx=20, pady=20)
        
        Label(card2_content, text="🔥", font=("Arial", 28),
              bg="#FFFFFF", fg="#7F8C8D").pack()
        Label(card2_content, text="Best Seller",
              font=("Arial", 10), bg="#FFFFFF",
              fg="#95A5A6").pack(pady=(5, 0))
        self.most_sold_label = Label(card2_content, text="N/A",
                                     font=("Arial", 13, "bold"),
                                     bg="#FFFFFF", fg="#2C3E50",
                                     wraplength=150)
        self.most_sold_label.pack(pady=(5, 0))
        
        # Card 3: Low Stock Alert
        card3 = Frame(cards_container, bg="#FFFFFF", relief=SOLID, bd=1, highlightbackground="#E0E0E0")
        card3.pack(side=LEFT, fill=BOTH, expand=True, padx=(10, 0))
        
        Frame(card3, bg="#F39C12", height=3).pack(fill=X)
        
        card3_content = Frame(card3, bg="#FFFFFF")
        card3_content.pack(fill=BOTH, expand=True, padx=20, pady=20)
        
        Label(card3_content, text="⚠️", font=("Arial", 28),
              bg="#FFFFFF", fg="#7F8C8D").pack()
        Label(card3_content, text="Low Stock Items",
              font=("Arial", 10), bg="#FFFFFF",
              fg="#95A5A6").pack(pady=(5, 0))
        self.low_stock_label = Label(card3_content, text="0",
                                     font=("Arial", 20, "bold"),
                                     bg="#FFFFFF", fg="#2C3E50")
        self.low_stock_label.pack(pady=(5, 0))
        
        # Action buttons
        btn_container = Frame(reports_tab, bg="#F5F6F7")
        btn_container.pack(fill=X, padx=20, pady=(0, 20))
        
        Button(btn_container, text="Refresh Statistics",
               command=self.load_statistics,
               bg="#3498DB", fg="white", font=("Arial", 10, "bold"),
               relief=FLAT, cursor="hand2", activebackground="#2980B9",
               width=18, borderwidth=0).pack(side=LEFT, ipady=10, padx=(0, 8))
        
        Button(btn_container, text="Detailed Report",
               command=self.show_detailed_report,
               bg="#95A5A6", fg="white", font=("Arial", 10, "bold"),
               relief=FLAT, cursor="hand2", activebackground="#7F8C8D",
               width=18, borderwidth=0).pack(side=LEFT, ipady=10)
        
        # Low stock details card
        low_stock_container = Frame(reports_tab, bg="#FFFFFF", relief=SOLID, bd=1, highlightbackground="#E0E0E0")
        low_stock_container.pack(fill=BOTH, expand=True, padx=20, pady=(0, 20))
        
        # Title bar
        title_bar = Frame(low_stock_container, bg="#F8F9FA", height=40)
        title_bar.pack(fill=X)
        
        Label(title_bar, text="Low Stock Alert - Action Required",
              font=("Arial", 12, "bold"), bg="#F8F9FA",
              fg="#2C3E50").pack(side=LEFT, padx=15, pady=10)
        
        # Table frame
        table_frame = Frame(low_stock_container, bg="white")
        table_frame.pack(fill=BOTH, expand=True, padx=15, pady=15)
        
        # Scrollbar
        scroll_y = Scrollbar(table_frame, orient=VERTICAL)
        
        # Low stock table
        self.low_stock_table = ttk.Treeview(table_frame,
                                           columns=("id", "name", "qty", "reorder"),
                                           yscrollcommand=scroll_y.set,
                                           style="Treeview")
        
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_y.config(command=self.low_stock_table.yview)
        
        self.low_stock_table.heading("id", text="ID")
        self.low_stock_table.heading("name", text="Product Name")
        self.low_stock_table.heading("qty", text="Current Stock")
        self.low_stock_table.heading("reorder", text="Suggested Reorder")
        
        self.low_stock_table.column("id", width=80, anchor=CENTER)
        self.low_stock_table.column("name", width=300, anchor=W)
        self.low_stock_table.column("qty", width=150, anchor=CENTER)
        self.low_stock_table.column("reorder", width=180, anchor=CENTER)
        
        self.low_stock_table['show'] = 'headings'
        self.low_stock_table.pack(fill=BOTH, expand=True)
        
        # Load statistics
        self.load_statistics()
    
    # Tab 4: AI Prediction - Clean White Design
    def create_prediction_tab(self):
        prediction_tab = Frame(self.notebook, bg="#F5F6F7")
        self.notebook.add(prediction_tab, text="  AI Prediction  ")
        
        # Header card
        header_card = Frame(prediction_tab, bg="#FFFFFF", relief=SOLID, bd=1, highlightbackground="#E0E0E0")
        header_card.pack(fill=X, padx=20, pady=(20, 10))
        
        # Title bar
        title_bar = Frame(header_card, bg="#F8F9FA", height=50)
        title_bar.pack(fill=X)
        
        Label(title_bar, text="AI Demand Prediction & Analysis",
              font=("Arial", 15, "bold"), bg="#F8F9FA",
              fg="#2C3E50").pack(pady=12, padx=15)
        
        # Info section
        info_frame = Frame(header_card, bg="#FFFFFF")
        info_frame.pack(fill=X, padx=15, pady=15)
        
        info_text = "This AI module analyzes past sales trends to predict future demand and suggest optimal reorder quantities."
        Label(info_frame, text=info_text, bg="#FFFFFF", fg="#7F8C8D",
              font=("Arial", 10), wraplength=700, justify=LEFT).pack(pady=5)
        
        # Button container
        btn_frame = Frame(prediction_tab, bg="#F5F6F7")
        btn_frame.pack(pady=15)
        
        Button(btn_frame, text="Generate AI Predictions", 
               command=self.show_predictions,
               bg="#3498DB", fg="white", font=("Arial", 12, "bold"),
               relief=FLAT, cursor="hand2", activebackground="#2980B9",
               width=28, borderwidth=0).pack(ipady=12)
        
        # Predictions card
        predictions_card = Frame(prediction_tab, bg="#FFFFFF", relief=SOLID, bd=1, highlightbackground="#E0E0E0")
        predictions_card.pack(fill=BOTH, expand=True, padx=20, pady=(0, 20))
        
        # Title bar
        pred_title_bar = Frame(predictions_card, bg="#F8F9FA", height=40)
        pred_title_bar.pack(fill=X)
        
        Label(pred_title_bar, text="Predictions & Recommendations",
              font=("Arial", 12, "bold"), bg="#F8F9FA",
              fg="#2C3E50").pack(side=LEFT, padx=15, pady=10)
        
        # Text container
        text_container = Frame(predictions_card, bg="#FFFFFF")
        text_container.pack(fill=BOTH, expand=True, padx=15, pady=15)
        
        # Scrollbars
        scroll_y = Scrollbar(text_container, orient=VERTICAL)
        scroll_x = Scrollbar(text_container, orient=HORIZONTAL)
        
        # Text widget for predictions
        self.predictions_text = Text(text_container, wrap=WORD,
                                    yscrollcommand=scroll_y.set,
                                    xscrollcommand=scroll_x.set,
                                    font=("Consolas", 10),
                                    bg="#F8F9FA", relief=FLAT, bd=0,
                                    padx=10, pady=10, fg="#2C3E50")
        
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.config(command=self.predictions_text.yview)
        scroll_x.config(command=self.predictions_text.xview)
        
        self.predictions_text.pack(fill=BOTH, expand=True)
        
        # Initial message
        self.predictions_text.insert(END, "Click 'Generate AI Predictions' to analyze sales data and forecast demand.\n\n")
        self.predictions_text.insert(END, "Note: AI prediction requires at least 3 sales transactions to work effectively.")
        self.predictions_text.config(state=DISABLED)
    
    # Function to load products into table
    def load_products(self):
        # Clear existing data
        for item in self.products_table.get_children():
            self.products_table.delete(item)
        
        # Get products from database
        products = db.view_products()
        
        # Insert into table
        for product in products:
            id, name, qty, price = product
            
            # Determine stock status
            if qty < 10:
                status = "⚠️ Low Stock"
                tag = 'low'
            elif qty < 20:
                status = "🟡 Medium"
                tag = 'medium'
            else:
                status = "✅ Good"
                tag = 'good'
            
            self.products_table.insert('', END, values=(id, name, qty, f"₹{price:.2f}", status),
                                      tags=(tag,))
        
        # Configure tags with vibrant colors
        self.products_table.tag_configure('low', background='#FFCDD2', foreground='#C62828')  # Light red
        self.products_table.tag_configure('medium', background='#FFF9C4', foreground='#F57F17')  # Light yellow
        self.products_table.tag_configure('good', background='#C8E6C9', foreground='#2E7D32')  # Light green
    
    # Get selected product
    def get_selected_product(self, event):
        try:
            selected = self.products_table.focus()
            values = self.products_table.item(selected, 'values')
            
            if values:
                # Fill the entry fields
                self.product_name.delete(0, END)
                self.product_name.insert(0, values[1])
                
                self.product_qty.delete(0, END)
                self.product_qty.insert(0, values[2])
                
                price_str = values[3].replace('₹', '')
                self.product_price.delete(0, END)
                self.product_price.insert(0, price_str)
                
                # Store ID for update/delete
                self.selected_id = values[0]
        except:
            pass
    
    # Add product function
    def add_product(self):
        name = self.product_name.get().strip()
        qty = self.product_qty.get().strip()
        price = self.product_price.get().strip()
        
        # Validation
        if not name or not qty or not price:
            messagebox.showerror("Error", "All fields are required!")
            return
        
        try:
            qty = int(qty)
            price = float(price)
            
            if qty < 0 or price < 0:
                messagebox.showerror("Error", "Quantity and price must be positive!")
                return
            
            # Add to database
            db.add_product(name, qty, price)
            messagebox.showinfo("Success", f"Product '{name}' added successfully!")
            
            # Clear fields
            self.clear_product_fields()
            
            # Reload table
            self.load_products()
            
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers for quantity and price!")
    
    # Update product function
    def update_product(self):
        if not hasattr(self, 'selected_id'):
            messagebox.showwarning("Warning", "Please select a product from the table first!")
            return
        
        name = self.product_name.get().strip()
        qty = self.product_qty.get().strip()
        price = self.product_price.get().strip()
        
        if not name or not qty or not price:
            messagebox.showerror("Error", "All fields are required!")
            return
        
        try:
            qty = int(qty)
            price = float(price)
            
            # Update in database
            db.update_product(self.selected_id, name, qty, price)
            messagebox.showinfo("Success", "Product updated successfully!")
            
            # Clear and reload
            self.clear_product_fields()
            self.load_products()
            
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers!")
    
    # Delete product function
    def delete_product(self):
        if not hasattr(self, 'selected_id'):
            messagebox.showwarning("Warning", "Please select a product from the table first!")
            return
        
        # Confirm deletion
        confirm = messagebox.askyesno("Confirm Delete", 
                                     "Are you sure you want to delete this product?")
        
        if confirm:
            db.delete_product(self.selected_id)
            messagebox.showinfo("Success", "Product deleted successfully!")
            
            # Clear and reload
            self.clear_product_fields()
            self.load_products()
    
    # Clear product fields
    def clear_product_fields(self):
        self.product_name.delete(0, END)
        self.product_qty.delete(0, END)
        self.product_price.delete(0, END)
        if hasattr(self, 'selected_id'):
            delattr(self, 'selected_id')
    
    # Load products for sale dropdown
    def load_sale_products(self):
        products = db.view_products()
        product_list = [f"{p[0]} - {p[1]} (Stock: {p[2]})" for p in products]
        self.sale_product_dropdown['values'] = product_list
    
    # Make sale function
    def make_sale(self):
        product_selection = self.sale_product_var.get()
        qty_str = self.sale_qty.get().strip()
        
        if not product_selection or not qty_str:
            messagebox.showerror("Error", "Please select product and enter quantity!")
            return
        
        try:
            # Extract product ID
            product_id = int(product_selection.split(' - ')[0])
            sale_qty = int(qty_str)
            
            if sale_qty <= 0:
                messagebox.showerror("Error", "Quantity must be positive!")
                return
            
            # Get product details
            product = db.get_product_by_id(product_id)
            
            if not product:
                messagebox.showerror("Error", "Product not found!")
                return
            
            id, name, current_qty, price = product
            
            # Check stock availability
            if sale_qty > current_qty:
                messagebox.showerror("Error", 
                                   f"Insufficient stock!\nAvailable: {current_qty} units")
                return
            
            # Process sale
            total_amount = sale_qty * price
            new_qty = current_qty - sale_qty
            
            # Update stock
            db.update_stock(product_id, new_qty)
            
            # Record sale
            db.record_sale(product_id, name, sale_qty, total_amount)
            
            # Success message
            messagebox.showinfo("Sale Successful!", 
                              f"Product: {name}\n"
                              f"Quantity: {sale_qty}\n"
                              f"Amount: ₹{total_amount:.2f}\n"
                              f"Remaining Stock: {new_qty}")
            
            # Low stock warning
            if new_qty < 10:
                messagebox.showwarning("Low Stock Alert", 
                                     f"⚠️ {name} is running low!\n"
                                     f"Only {new_qty} units left.\n"
                                     f"Consider restocking soon.")
            
            # Clear and reload
            self.sale_qty.delete(0, END)
            self.sale_product_var.set('')
            self.load_sales()
            self.load_sale_products()
            self.load_products()
            
        except ValueError:
            messagebox.showerror("Error", "Please enter valid quantity!")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    
    # Load sales history
    def load_sales(self):
        # Clear existing data
        for item in self.sales_table.get_children():
            self.sales_table.delete(item)
        
        # Get sales from database
        sales = db.view_sales()
        
        # Insert into table
        for sale in sales:
            id, prod_id, prod_name, qty, amount, date = sale
            self.sales_table.insert('', END, 
                                   values=(id, prod_name, qty, f"₹{amount:.2f}", date))
    
    # Load statistics
    def load_statistics(self):
        # Get total sales
        total_sales = db.get_total_sales()
        self.total_sales_label.config(text=f"₹{total_sales:.2f}")
        
        # Get most sold product
        most_sold = db.get_most_sold_product()
        self.most_sold_label.config(text=f"{most_sold[0]}\n({most_sold[1]} units)")
        
        # Count low stock items
        products = db.view_products()
        low_stock_count = sum(1 for p in products if p[2] < 10)
        self.low_stock_label.config(text=str(low_stock_count))
        
        # Clear low stock table
        for item in self.low_stock_table.get_children():
            self.low_stock_table.delete(item)
        
        # Add low stock items
        for product in products:
            id, name, qty, price = product
            if qty < 10:
                reorder = 20 - qty
                self.low_stock_table.insert('', END, 
                                           values=(id, name, qty, f"{reorder} units"))
    
    # Show detailed report in popup
    def show_detailed_report(self):
        try:
            # Create clean popup window
            report_window = Toplevel(self.root)
            report_window.title("Detailed Sales Report")
            report_window.geometry("700x600")
            report_window.configure(bg="#F5F6F7")
            
            # Clean header
            header = Frame(report_window, bg="#FFFFFF", height=70)
            header.pack(fill=X)
            
            Frame(header, bg="#E0E0E0", height=1).pack(fill=X)
            
            Label(header, text="Detailed Sales Report",
                  font=("Arial", 16, "bold"), bg="#FFFFFF",
                  fg="#2C3E50").pack(pady=20)
            
            Frame(header, bg="#E0E0E0", height=1).pack(side=BOTTOM, fill=X)
            
            # Text widget with scrollbar in clean frame
            text_frame = Frame(report_window, bg="#FFFFFF", highlightbackground="#E0E0E0", highlightthickness=1)
            text_frame.pack(fill=BOTH, expand=True, padx=20, pady=15)
            
            scrollbar = Scrollbar(text_frame)
            scrollbar.pack(side=RIGHT, fill=Y)
            
            report_text = Text(text_frame, wrap=WORD, yscrollcommand=scrollbar.set,
                              font=("Courier New", 10), bg="#FFFFFF", fg="#2C3E50")
            report_text.pack(fill=BOTH, expand=True, padx=10, pady=10)
            scrollbar.config(command=report_text.yview)
            
            # Get report data
            sales = db.view_sales()
            total_revenue = db.get_total_sales()
            
            # Build report
            report_text.insert(END, "="*70 + "\n")
            report_text.insert(END, "         DETAILED SALES REPORT\n")
            report_text.insert(END, "="*70 + "\n\n")
            
            report_text.insert(END, f"Total Transactions: {len(sales)}\n")
            report_text.insert(END, f"Total Revenue: ₹{total_revenue:.2f}\n\n")
            
            if len(sales) > 0:
                # Calculate product-wise sales
                product_sales = {}
                for sale in sales:
                    id, prod_id, prod_name, qty, amount, date = sale
                    if prod_name in product_sales:
                        product_sales[prod_name] += qty
                    else:
                        product_sales[prod_name] = qty
                
                # Sort by quantity
                sorted_products = sorted(product_sales.items(), 
                                       key=lambda x: x[1], reverse=True)
                
                report_text.insert(END, "--- Top Selling Products ---\n")
                report_text.insert(END, "-" * 70 + "\n")
                for i, (product, qty) in enumerate(sorted_products[:10], 1):
                    report_text.insert(END, f"{i}. {product}: {qty} units sold\n")
                
                report_text.insert(END, "\n--- Recent Transactions ---\n")
                report_text.insert(END, "-" * 70 + "\n")
                report_text.insert(END, f"{'Product':<25} {'Qty':<8} {'Amount':<15} {'Date'}\n")
                report_text.insert(END, "-" * 70 + "\n")
                
                for sale in sales[:20]:  # Show last 20
                    id, prod_id, prod_name, qty, amount, date = sale
                    report_text.insert(END, 
                                     f"{prod_name:<25} {qty:<8} ₹{amount:<14.2f} {date}\n")
            else:
                report_text.insert(END, "No sales data available yet.\n")
            
            report_text.insert(END, "\n" + "="*70 + "\n")
            
            report_text.config(state=DISABLED)
            
            # Clean close button
            Button(report_window, text="Close", command=report_window.destroy,
                   bg="#3498DB", fg="white", font=("Arial", 11, "bold"),
                   width=15, relief=FLAT, cursor="hand2",
                   activebackground="#2980B9", borderwidth=0).pack(pady=12, ipady=8)
            
        except Exception as e:
            messagebox.showerror("Error", f"Could not generate report: {str(e)}")
    
    # Show AI predictions
    def show_predictions(self):
        try:
            # Clear previous predictions
            self.predictions_text.config(state=NORMAL)
            self.predictions_text.delete(1.0, END)
            
            # Get sales data
            sales = db.view_sales()
            
            if len(sales) < 3:
                self.predictions_text.insert(END, 
                    "⚠️ INSUFFICIENT DATA\n\n"
                    "AI prediction requires at least 3 sales transactions.\n"
                    f"Current sales: {len(sales)}\n\n"
                    "Please make more sales and try again.")
                self.predictions_text.config(state=DISABLED)
                return
            
            # Start prediction output
            self.predictions_text.insert(END, "="*80 + "\n")
            self.predictions_text.insert(END, "         🤖 AI DEMAND PREDICTION & RECOMMENDATIONS\n")
            self.predictions_text.insert(END, "="*80 + "\n\n")
            
            # Group sales by product
            product_sales = {}
            for sale in sales:
                id, prod_id, prod_name, qty, amount, date = sale
                if prod_name not in product_sales:
                    product_sales[prod_name] = []
                product_sales[prod_name].append(qty)
            
            # Analyze each product
            for product, sales_list in product_sales.items():
                # Calculate average demand
                avg_demand = sum(sales_list) / len(sales_list)
                
                # Trend analysis
                if len(sales_list) >= 3:
                    recent_avg = sum(sales_list[-3:]) / 3
                    older_avg = sum(sales_list[:-3]) / max(1, len(sales_list) - 3) if len(sales_list) > 3 else avg_demand
                    
                    if recent_avg > older_avg:
                        trend = "📈 Increasing"
                        predicted = int(recent_avg * 1.2)
                    elif recent_avg < older_avg:
                        trend = "📉 Decreasing"
                        predicted = int(recent_avg * 0.8)
                    else:
                        trend = "➡️ Stable"
                        predicted = int(avg_demand)
                else:
                    trend = "➡️ Stable"
                    predicted = int(avg_demand)
                
                # Get current stock
                products = db.view_products()
                current_stock = 0
                for p in products:
                    if p[1] == product:
                        current_stock = p[2]
                        break
                
                # Reorder suggestion
                if predicted > current_stock:
                    reorder = predicted - current_stock + 10
                    status = "⚠️ REORDER NEEDED"
                else:
                    reorder = 0
                    status = "✅ STOCK SUFFICIENT"
                
                # Display prediction
                self.predictions_text.insert(END, f"Product: {product}\n")
                self.predictions_text.insert(END, "-" * 80 + "\n")
                self.predictions_text.insert(END, f"  Current Stock: {current_stock} units\n")
                self.predictions_text.insert(END, f"  Sales History: {sales_list}\n")
                self.predictions_text.insert(END, f"  Average Demand: {avg_demand:.1f} units\n")
                self.predictions_text.insert(END, f"  Trend: {trend}\n")
                self.predictions_text.insert(END, f"  Predicted Next Demand: {predicted} units\n")
                self.predictions_text.insert(END, f"  Recommended Reorder: {reorder} units\n")
                self.predictions_text.insert(END, f"  Status: {status}\n\n")
            
            self.predictions_text.insert(END, "="*80 + "\n")
            self.predictions_text.insert(END, "\n💡 TIP: Predictions are based on recent sales trends.\n")
            self.predictions_text.insert(END, "   Keep your inventory well-stocked according to recommendations!")
            
            self.predictions_text.config(state=DISABLED)
            
        except Exception as e:
            self.predictions_text.insert(END, f"\n❌ Error generating predictions: {str(e)}")
            self.predictions_text.config(state=DISABLED)


# Run the application
def main():
    root = Tk()
    app = InventoryApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
