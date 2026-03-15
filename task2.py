import pandas as pd
# Load dataset
df = pd.read_csv("task2.csv")
print("Original Data Info:")
print(df.info())
# Check missing values
print("\nMissing values:")
print(df.isnull().sum())
# Drop duplicates
df = df.drop_duplicates()
# Convert date columns
df["Order.Date"] = pd.to_datetime(df["Order.Date"], errors="coerce")
df["Ship.Date"] = pd.to_datetime(df["Ship.Date"], errors="coerce")
# Rename columns (remove dots)
df.columns = df.columns.str.replace(".", "_", regex=False)
# Standardize text columns
df["City"] = df["City"].str.title()
df["Country"] = df["Country"].str.title()
# Save cleaned file
df.to_csv("cleaned_data.csv", index=False)
print("\nCleaning completed. File saved as cleaned_data.csv")
