
# -AMCS1034-Assignment
# Laundry Service Assistant

A Python-based desktop application designed to help laundry shop staff manage customer records, laundry orders, service tracking, payments, and business summaries.

The application uses **Tkinter** to provide a graphical user interface (GUI) and CSV files for data storage.

## Features

### 1. Dashboard
- Display an overview of customers and laundry orders.
- Show order status statistics.
- Provide quick access to the main modules.

### 2. Customer Management
- Register new customers.
- View and search customer records.
- Update existing customer information.
- Delete customer records.

### 3. Order Management
- Create laundry orders for registered customers.
- Select laundry services.
- Enter laundry weight.
- Support standard and express orders.
- Calculate order costs based on service rates.

### 4. Order Tracking
- View and search laundry orders.
- Filter orders by status.
- Advance orders through the service workflow.
- View order details and billing information.

### 5. Payment Management
- Support Cash, Card, and E-Wallet payments.
- Validate payment amounts.
- Calculate change for cash payments.
- Prevent duplicate payments for the same order.
- Download payment receipts as `.txt` files.

### 6. Settings
- View and update laundry service prices.
- Configure the express service fee.

### 7. Summary and Reporting
- View customer and order statistics.
- Monitor pending and completed orders.
- View payment and revenue summaries.

## Technologies Used

- **Programming Language:** Python
- **GUI Framework:** Tkinter and ttk
- **Data Storage:** CSV files
- **Additional Standard Libraries:** `datetime`, `pathlib`, `csv`, `json`, `os`, `ctypes`, and `math`

No external Python packages are required for the application's main functionality.

## Project Structure

```text
Laundry-Service-Assistant/
│
├── main.py
├── customers.csv
├── orders.csv
├── payments.csv
│
└── Module/
    ├── GUI_login.py
    ├── dashboard.py
    ├── GUI_Customer.py
    ├── GUI_Order.py
    ├── GUI_Tracking.py
    ├── GUI_setting.py
    ├── Summary_Report.py
    │
    ├── Order_Management.py
    ├── Payment_Calculation.py
    ├── Service_Tracking.py
    ├── Setting_management.py
    ├── C_storage.py
    ├── G_storage.py
    └── theme.py
```

*Note: The project structure above highlights the main application files. Other supporting or testing files may also be present.*

## Installation and Setup

### Requirements
- Python 3.10 or later recommended.
- Windows or another environment with Tkinter support.

### Steps

1. Clone or download this repository.

```bash
git clone https://github.com/QuisWho/-AMCS1034-Assignment.git
```

2. Open the project folder.

```bash
cd -AMCS1034-Assignment
```

3. Run the application.

```bash
python main.py
```

4. Log in using the configured staff login credentials.

## Data Storage

The application uses CSV files to store information:

| File | Purpose |
|---|---|
| `customers.csv` | Customer records |
| `orders.csv` | Laundry order records |
| `payments.csv` | Payment transactions |
| Settings CSV file | Laundry service prices and settings |

Data is stored locally. Users should keep backup copies of important CSV files.

## Order Status Workflow

Orders follow the status sequence:

```text
Pending → Washing → Ready → Completed
```

Staff can update the order status through the Order Tracking module.

## Intended Users

This application is designed for **laundry shop staff and operators**. It is an internal management system rather than a customer-facing ordering application.

## Project Purpose

This project was developed as part of the Software Development Fundamentals assignment. It demonstrates the use of Python programming, object-oriented programming, GUI development, file handling, data validation, and modular program design.

## Future Improvements

Possible future enhancements include:
- Customer and order remarks.
- Estimated laundry completion times.
- More detailed order tracking.
- Additional receipt formats such as PDF.
- Date-based filtering and reporting.

## Disclaimer

This application is an academic prototype intended for demonstration and learning purposes. It is not designed as a complete commercial laundry management solution.


## Acknowledgements

This project was developed with assistance from AI tools:

- **ChatGPT (OpenAI):** Programming guidance, code review, debugging, and documentation support.
- **Claude (Anthropic):** Code suggestions, implementation assistance, and language refinement.
- **Gemini (Google):** GUI development assistance, code suggestions, and debugging support.

AI tools were used as supporting tools throughout the development process. The project requirements, feature decisions, testing, and final integration were managed by the student developer.
