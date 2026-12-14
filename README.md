# Brazilian E-Commerce Sales & Customer Analytics

## Project Overview
An end-to-end e-commerce data analytics project using the Brazilian E-Commerce Public Dataset by Olist. The project analyzes sales performance, customer behavior, product categories, payment methods, order statuses, and delivery performance.

The goal is to transform raw e-commerce data into meaningful business insights using Python, MySQL, and Power BI.

## Tools & Technologies
- **Python:** Data cleaning, exploratory data analysis (EDA), and visualization
- **Pandas & NumPy:** Data manipulation and analysis
- **Matplotlib & Seaborn:** Data visualization
- **MySQL:** Data storage and SQL-based analysis
- **Power BI:** Interactive dashboard and business reporting

## Dataset
Source: Brazilian E-Commerce Public Dataset by Olist.

The project uses nine CSV datasets covering:
- Customers
- Geolocation
- Orders
- Order items
- Payments
- Reviews
- Products
- Sellers
- Product category translation

## Project Workflow

### 1. Data Exploration
- Examined dataset dimensions and data types.
- Checked missing values and duplicate records.
- Analyzed order status, payment types, and customer reviews.

### 2. Data Cleaning
- Converted order timestamp columns to appropriate datetime formats.
- Removed exact duplicate rows.
- Standardized text fields.
- Handled selected missing values.
- Exported cleaned datasets to `processed_data/`.

### 3. SQL Analysis
Used MySQL to analyze:
- Order status distribution
- Monthly revenue trends
- Repeat customers
- Product and category performance
- Seller performance
- Customer satisfaction

### 4. Python Visualization
Created visual reports for:
- Monthly revenue
- Order status distribution
- Payment methods
- Customer review scores

### 5. Power BI Dashboard
Built an interactive dashboard containing:
- Total orders
- Total revenue
- Average order value
- Delivered and cancelled orders
- Delivery rate
- Average delivery time
- Repeat customers and repeat customer rate
- Average customer rating
- Revenue and customer behavior visualizations

## Key Business Metrics
The analysis includes:
- Revenue from delivered orders, based on item prices
- Delivery and cancellation rates
- Average order value
- Repeat customer analysis
- Average delivery time
- Customer review scores

## Project Structure

```text
ecommerce-sales-customer-analytics/
│
├── dataset_ecommerce/
├── processed_data/
├── python/
├── sql/
├── powerbi/
├── reports/
├── README.md
└── requirements.txt
```

## How to Run

1. Clone this repository.
2. Create and activate a Python virtual environment.
3. Install the dependencies from `requirements.txt`.
4. Place the original Olist CSV datasets inside `dataset_ecommerce/`.
5. Run the Python scripts in the `python/` folder in the appropriate sequence.
6. Import the SQL files from the `sql/` folder into MySQL Workbench.
7. Open the Power BI report from the `powerbi/` folder.

## Project Objective
To demonstrate practical skills in data cleaning, exploratory analysis, SQL querying, data visualization, and business intelligence reporting through a real-world e-commerce dataset.