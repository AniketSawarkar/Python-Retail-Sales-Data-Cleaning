# Import libraries and read the CSV
import  pandas as pd
import numpy as np

filepath ="D:\\Python\\PythonProject\\first_project\\PracticeProject_readcsv\\raw_retail_sales.csv"
df = pd.read_csv(filepath,dtype=str)

# Display first 5 records
print(df.head())

# Check number of rows and columns
print(df.shape)

# Check column names and datatypes
print(df.info())

# Check missing values
print(df.isnull().sum())

# Check duplicate records
print(df.duplicated().sum())
