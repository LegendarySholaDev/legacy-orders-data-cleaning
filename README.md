Legacy Orders Data Cleaning and Processing

Project Overview

This project demonstrates the use of Python to clean, validate, standardize, and process legacy transaction records.

The dataset contains inconsistent transaction information, duplicate records, malformed entries, different transaction statuses, and varying currency formats.

The objective is to transform raw transaction records into a clean, structured dataset suitable for further processing and analysis.

Tools and Technologies

- Python
- CSV Module
- File Handling
- Lists
- Dictionaries
- Sets
- String Methods

Data Cleaning Operations

The Python script performs the following operations:

- Reads raw transaction records from a CSV file.
- Separates transaction records into individual fields.
- Identifies and excludes malformed records.
- Filters transactions based on completion status.
- Removes zero and negative transaction amounts.
- Standardizes customer names and country names.
- Removes duplicate transaction IDs.
- Calculates total revenue.
- Calculates revenue generated from Nigeria.

Project Files

- "Legacy_order_raw.csv" – Original raw transaction dataset.
- "cleaning_python_script.py" – Python script used to clean and process the records.
- "master_orders_cleaned.csv" – Final cleaned transaction dataset.

Output

The program generates a structured CSV file containing:

- Transaction ID
- Customer Name
- Amount (NGN)
- Country

It also displays:

- Total unique completed orders.
- Total revenue.
- Revenue generated from Nigeria.

Author

Legendary Shola

Python Developer | Data Cleaning & Data Processing
