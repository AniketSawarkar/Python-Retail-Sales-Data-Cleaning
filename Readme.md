
# Retail Sales Data Cleaning Using Python

## 1. Project Overview

This project demonstrates an end-to-end data cleaning process using Python.

The objective is to read raw retail sales data from a CSV file, identify data quality issues, clean and transform the data, and generate a cleaned CSV file for further analysis in Databricks.

## 2. Technologies Used

- Python 3.11
- Pandas
- NumPy
- VS Code
- Databricks
- Spark SQL

## 3. Project Workflow

1. Read raw CSV data using Pandas.
2. Inspect the dataset and identify data quality issues.
3. Remove unnecessary spaces.
4. Standardize category and payment method values.
5. Handle missing values.
6. Remove duplicate transactions.
7. Convert columns into appropriate data types.
8. Remove invalid records.
9. Calculate total sales.
10. Export cleaned data into a new CSV file.
11. Upload cleaned data into Databricks for analysis.

## 4. Data Quality Issues Addressed

- Missing values
- Duplicate records
- Inconsistent text formats
- Invalid dates
- Incorrect data types
- Invalid quantity and price values
- Unnecessary spaces

## 5. Project Structure

```text
PracticeProject_readcsv/
│
├── data/
│   ├── raw_retail_sales.csv
│   └── clean_retail_sales.csv
│
├── CleanData_Silver.py
├── README.md
└── .gitignore
```

## 6. How to Run

Install dependencies:

```bash
pip install pandas numpy
```

Execute the Python script:

```bash
python CleanData_Silver.py
```

## 7. Future Enhancements

- Implement data quality checks.
- Generate rejected records separately.
- Add logging and exception handling.
- Rebuild the cleaning pipeline using PySpark.
- Load the cleaned dataset into Databricks.
- Perform analysis using Spark SQL.

## 8. Learning Objective

This project is part of my hands-on learning journey in Python, Data Engineering, and Databricks.
