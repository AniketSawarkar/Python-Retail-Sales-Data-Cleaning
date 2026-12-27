# Import libraries and read the CSV
import  pandas as pd
import numpy as np

filepath ="D:\\Python\\PythonProject\\first_project\\PracticeProject_readcsv\\raw_retail_sales.csv"
df = pd.read_csv(filepath,dtype=str)

### Step 1 -  strip extra space from columns

string_columns = df.select_dtypes(include="object").columns

for col in string_columns:
    df[col] = df[col].str.strip()

#print(df.head())

###Step 2 -   Below line converts every string in the category column of a pandas DataFrame df to title case 
# (first letter of each word capitalised, rest lowercase) and overwrites the column in place

df["category"] = df["category"].str.title()

###Step 3 - Standardise paymet menthod names
payment_mapping = {

    "upi" : "UPI",
    "cash" : "Cash",
    "card": "Credit Card",
    "credit card": "Credit Card"
}

df["payment_method"] = df["payment_method"] \
    .str.lower()\
    .map(payment_mapping)\
    .fillna(df["payment_method"])


### Step 4 -Remove records where quantity or product name is missing
# if you wrote df[["quantity", "product_name"]].dropna(), that only drops missing values inside the temporary 2-column slice—
# it won't automatically drop the matching rows from the full df
# subset=["quantity", "product_name"] tells dropna():
#  Check for missing values only in quantity and product_name (ignoring NaNs in payment_method, category, etc.).
#   Drop rows from the full df where either of those two columns is missing.

df =df.dropna(subset=["quantity","product_name"])

# Replace missing city and payment method
df["city"] = df["city"].fillna("Unknown")
df["payment_method"] = df["payment_method"].fillna("Unknown")

### Step 5 - check for duplicate records based on Transaction id
#subset=["transaction_id"] — Checks for duplicates using only transaction_id instead of comparing every column in the row. 
# (If two rows have the same ID but different payment_method or quantity, they still count as duplicates here.)
#keep="first" — Keeps the earliest row (by current DataFrame order) and discards subsequent duplicates.
df = df.drop_duplicates(subset=["transaction_id"],keep="first")

### Step 6 - convert datatypes
#format="mixed" — Lets pandas infer the format per element instead of forcing one strict pattern across the whole column 
# (useful when exports mix 27/12/2026, 2026-12-27, and 27 Dec 2026).
#errors="coerce" — Replaces invalid or corrupted dates (like "N/A" or "2026-13-45") with NaT instead of raising a ValueError.
#dayfirst=True — Resolves ambiguous slash dates like 03/04/2026 as 3 April 2026 rather than 4 March (standard for India).

# Convert dates
df["order_date"] = pd.to_datetime(
    df["order_date"],
    format="mixed",
    errors="coerce"
    dayfirst= True
)

# Convert quantity to numeric
df["quantity"] = pd.to_numeric(df["quantity"],errors="coerce")

# Remove commas from price and convert to numeric
df["unit_price"] = df["unit_price"].str.replace(",","",regex= False)
df["unit_price"] = pd.to_numeric(df["unit_price"],errors='coerce')

# Display first 50 records
print(df.head(50))



### STD code ######
# Check number of rows and columns
#print(df.shape)

# Check column names and datatypes
#print(df.info())

# Check missing values
#print(df.isnull().sum())

# Check duplicate records
#print(df.duplicated().sum())
