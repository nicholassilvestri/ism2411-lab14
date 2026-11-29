import pandas as pd
# ISM2411 Lab 14- Clean a Messy Sales CSV
# Name: Nicholas Silvestri

# Self-Assessment
# 1. Dropping rows feels the most ambiguous because missing dtata might still contain useful information. I would want to know why the information is missing and whether or not it can be recovered before being deleted.
# 2. Yes, because my comments explain why I fill missing values, drop rows, and remove invalid placeholder quantities.
# 3. I was surprised by the inconsistent data types, missing values, and unusual sales quantities. 

#---Exercise 1: Inspect data---
df=pd.read_csv("data/messy_sales.csv")
print("Initial data information")
df.info()
print("\nMissing values")
print(df.isnull().sum())
# Data quality observations:
# 1. Some columns contain missing values
# 2. Data and price columns have incorrect data types
# 3. Some numeric values may contain text or formatting characters.

#---Exercise 2: Standardize column names---
df.columns=df.columns.str.lower().str.replace(" ", "_")
print("\nUpdated column names")
print(df.columns.tolist())

#---Exercise 3: Handle missing values---
print("\nShape before cleaning")
print(df.shape)
 # Fill missing numeric values with their column means. 
 # This perserves rows when only a numeric measurement is missing.
numeric_columns=["unit_price", "quantity_sold"]
for column in numeric_columns:
    df[column]=pd.to_numeric(df[column], errors="coerce")
    df[column]=df[column].fillna(df[column].mean())
# Drop rows that are missing essential identifiers
# Without an order ID or date, the transaction cannot be identified or placed in the correct time period.
df=df.dropna(subset=["order_id","order_date"])
print("\nShape after cleaning")
print(df.shape)

print("\nMissing values after cleaning")
print(df.isnull().sum())

#---Exercise 4: Fix data types---
# Convert dates to datetime.
# Invalid dates become NaT so they can be identified.
df["order_date"]=pd.to_datetime(df["order_date"], errors="coerce")
print("\nInvalid dates")
print(df["order_date"].isna().sum())
# Drop invalid dates because they cannot be used for date-based sales analysis.
df=df.dropna(subset=["order_date"])
#Convert prices to numeric values
# Remove dollar signs and commas before conversion
df["unit_price"]=(df["unit_price"]
                  .astype(str)
                  .str.replace("$","", regex=False)
                  .str.replace(",", "", regex=False)
                  .asptype(float))
# Convert quantities to integers
df["quantity_sold"]=df["quantity_sold"].astype(int)
# Calcuate revenue
# Negative revenue is preserved because it represents returns
df["revenue"]=(df["unit_price"]*df["quantity_sold"]).round(2)
print("\nUpdated data types")
print(df.dtypes)

#---Exercise 5: Check duplicates---
print("\nDuplicate rows")
print(df.duplicated().sum())
# Remove duplicate transactions to prevent double-counting.
df=df.drop_duplicates()

print("\nShape after removing duplicates")
print(df.shape)

#---Exercise 6: Describe data---
print("\nDescriptive statistics")
print(df.describe())

# Analytical observations:
# 1. Negative revenue can represent product returns.
# 2. A very high maximum quantity may show a data-entry mistake or placeholder rather than an actual transaction

# A quantity of 9999 is a placeholder, not a real sale.
# Remove these rows while perserving negative revenue.

df=df[df["quantity_sold"]!= 9999]
print("\nShape after removing placeholders")
print(df.shape)

print("\nUpdated descriptive statistics")
print(df.describe())

#---Exercise 7: Save cleaned data---
df.to_csv("data/clean_sales.csv", index=False)
print("\nCleaned CSV saved successfully")
# Reload without parse_dates to show CSV date behavior
reloaded=pd.read_csv("data/clean_sales.csv")
print("\nReloaded data information")
reloaded.info()
# Reload with parse_dates to restore the datetime type.
reloaded=pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
print("\nFinal data information")
reloaded.info()
print("\nFinal data shape")
print(reloaded.shape)
