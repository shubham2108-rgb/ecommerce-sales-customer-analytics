# Brazilian E-Commerce Sales & Customer Analytics

An end-to-end data analytics project exploring sales, customer behavior, product performance, payments, reviews, and delivery operations using the Olist Brazilian E-Commerce Public Dataset.

**Tech Stack:** Python · Pandas · NumPy · MySQL · SQL · Power BI

## Project Overview

The objective of this project is to transform raw e-commerce transaction data into meaningful business insights.

The workflow covers data exploration, cleaning, SQL analysis, Python visualizations, and an interactive Power BI dashboard.

Key business questions include:
- How are sales and revenue changing over time?
- What proportion of orders are delivered or cancelled?
- Which product categories and sellers contribute most to sales?
- How do customers pay and rate their experience?
- How frequently do customers place repeat orders?
- How long does delivery take?

## Tools & Technologies

| Tool | Purpose |
|---|---|
| Python | Data exploration, cleaning, and analysis |
| Pandas, NumPy | Data manipulation |
| Matplotlib, Seaborn | Data visualization |
| MySQL, MySQL Workbench | Data storage and SQL analysis |
| Power BI | Interactive dashboard and KPI reporting |

## Dataset

**Source:** Brazilian E-Commerce Public Dataset by Olist.

The project uses nine CSV datasets covering customers, geolocation, orders, order items, payments, reviews, products, sellers, and product-category translation.

## Project Workflow

### 1. Data Exploration
- Inspected dataset dimensions, data types, missing values, and duplicates.
- Reviewed order-status distribution, payment types, and customer review scores.

### 2. Data Cleaning
- Converted order timestamp fields to datetime values.
- Removed exact duplicate rows and standardized text fields.
- Handled selected missing values.
- Exported cleaned datasets to `processed_data/`.

### 3. MySQL & SQL Analysis

Created SQL scripts for:
- Order status and delivery performance
- Monthly revenue trends
- Repeat customer behavior
- Product and category performance
- Seller performance
- Customer satisfaction

Revenue calculations use item prices for delivered orders and exclude freight charges.

### 4. Python Analysis & Visualization

Generated reports for:
- Monthly revenue
- Order-status distribution
- Payment methods
- Customer review scores

Charts are stored in `reports/`.

### 5. Power BI Dashboard

The dashboard includes:
- Total orders and revenue
- Average order value
- Delivered and cancelled orders
- Delivery rate and average delivery days
- Repeat customers and repeat-customer rate
- Average review score
- Monthly revenue, payment methods, order statuses, and product categories

## Key Business Metrics

| Metric | Result |
|---|---:|
| Total orders | 99,441 |
| Delivered orders | 96,478 |
| Cancelled orders | 625 |
| Delivered-order rate | 97.02% |
| Revenue from delivered order items | R$13.22M |
| Average order value | R$137.04 |
| Average delivery time | 12.50 days |
| Repeat customers | 2,997 |
| Repeat-customer rate | 3.12% |
| Average review score | 4.09 / 5 |

*These are results from the current project dashboard, not industry benchmarks.*

## Repository Structure

```text
ecommerce-sales-customer-analytics/
├── dataset_ecommerce/   # Original Olist CSV files
├── processed_data/      # Cleaned CSV files
├── python/              # Python scripts
├── sql/                 # SQL analysis scripts
├── powerbi/             # Power BI report
├── reports/             # Generated charts
├── README.md
└── requirements.txt
```

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/shubham2108-rgb/ecommerce-sales-customer-analytics.git
cd ecommerce-sales-customer-analytics
```

2. Create a virtual environment:

```bash
python -m venv .venv
```

3. Activate it in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Place the original Olist CSV files inside `dataset_ecommerce/`.

6. Run the Python scripts in the appropriate sequence. Check their input paths and MySQL configuration first.

7. Configure your local MySQL connection and execute the SQL scripts using MySQL Workbench.

8. Open the `.pbix` report from the `powerbi/` folder using Power BI Desktop.

**Note:** Database credentials are environment-specific. Never commit passwords, API keys, or other secrets.

## Skills Demonstrated

- Data cleaning and preprocessing
- Exploratory data analysis
- SQL querying and relational data analysis
- KPI definition and business analysis
- Data visualization and dashboard development
- Analytical reporting

## Author

**Shubham Kaushik**

[GitHub Repository](https://github.com/shubham2108-rgb/ecommerce-sales-customer-analytics)

## Power BI Dashboard Preview

![Dashboard Overview](reports/dashboard_overview.png)

