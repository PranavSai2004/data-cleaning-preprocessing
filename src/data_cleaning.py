import pandas as pd
import numpy as np

# ----------------------------
# 1. Load Data
# ----------------------------
RAW_DATA_PATH = "data/raw/customers-100.csv"
CLEANED_DATA_PATH = "data/cleaned/customers_cleaned.csv"

df = pd.read_csv(RAW_DATA_PATH)

print("Initial shape:", df.shape)
print(df.info())

# ----------------------------
# 2. Standardize Column Names (CRITICAL FIX)
# ----------------------------
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

print("\nStandardized columns:")
print(df.columns)

# ----------------------------
# 3. Remove Duplicates
# ----------------------------
duplicate_count = df.duplicated().sum()
print(f"\nDuplicate rows: {duplicate_count}")

df = df.drop_duplicates()

# ----------------------------
# 4. Column Management
# ----------------------------
# Drop irrelevant columns
df = df.drop(columns=["index"], errors="ignore")

# Create full name column (optional but good practice)
df["customer_name"] = df["first_name"] + " " + df["last_name"]

# Reorder columns logically
df = df[
    [
        "customer_id",
        "customer_name",
        "company",
        "city",
        "country",
        "email",
        "subscription_date",
        "website",
        "phone_1",
        "phone_2",
    ]
]

# ----------------------------
# 5. Handle Missing Values
# ----------------------------
print("\nMissing values before cleaning:")
print(df.isna().sum())

# Drop rows with missing customer_id
df = df.dropna(subset=["customer_id"])

# Fill missing phone numbers with empty string
df["phone_2"] = df["phone_2"].fillna("")

# ----------------------------
# 6. Data Type Corrections
# ----------------------------
df["subscription_date"] = pd.to_datetime(
    df["subscription_date"], errors="coerce"
)

# ----------------------------
# 7. Format Standardization
# ----------------------------
text_columns = [
    "customer_name",
    "company",
    "city",
    "country",
    "email",
    "website",
]

for col in text_columns:
    df[col] = df[col].str.strip().str.lower()

# ----------------------------
# 8. Validation Checks
# ----------------------------
assert df.duplicated().sum() == 0, "Duplicates still exist!"
assert df["customer_id"].isna().sum() == 0, "Missing customer IDs found!"

print("\nMissing values after cleaning:")
print(df.isna().sum())

# ----------------------------
# 9. Save Cleaned Dataset
# ----------------------------
df.to_csv(CLEANED_DATA_PATH, index=False)

print("\nData cleaning completed successfully!")
print("Final shape:", df.shape)
