import pandas as pd
import numpy as np

df = pd.read_csv(r"C:\Users\karth\Downloads\Luxury_Housing_Bangalore.csv")

print("Original Shape:", df.shape)

df.columns = (
    df.columns.str.strip().str.lower().str.replace(" ", "_")
)

text_cols = [
    "micro_market","configuration","transaction_type","buyer_type","possession_status","sales_channel","nri_buyer"
]

for col in text_cols:
    if col in df.columns:
        df[col] = df[col].astype(str).str.lower().str.strip()

# Fix configuration formatting (e.g., 3bhk → 3 bhk)
if "configuration" in df.columns:
    df["configuration"] = df["configuration"].str.replace("bhk", " bhk", regex=False)
    df["configuration"] = df["configuration"].str.replace(r"\s+", " ", regex=True)

# Convert Datatypes
if "ticket_price_cr" in df.columns:
    df["ticket_price_cr"] = pd.to_numeric(df["ticket_price_cr"], errors="coerce")

if "purchase_quarter" in df.columns:
    df["purchase_quarter"] = pd.to_datetime(df["purchase_quarter"], errors="coerce")

if "nri_buyer" in df.columns:
    df["nri_buyer"] = df["nri_buyer"].map({"yes": 1, "no": 0})

#  Remove Invalid Values
if "unit_size_sqft" in df.columns:
    df.loc[df["unit_size_sqft"] <= 0, "unit_size_sqft"] = np.nan

# Handle Missing Values
numeric_cols = [
    "unit_size_sqft","ticket_price_cr","amenity_score"
]

for col in numeric_cols:
    if col in df.columns:
        df[col] = df[col].fillna(df[col].median())

if "buyer_comments" in df.columns:
    df["buyer_comments"] = df["buyer_comments"].fillna("no comment")

# Feature Engineering (Date Split)
if "purchase_quarter" in df.columns:
    df["year"] = df["purchase_quarter"].dt.year
    df["quarter"] = df["purchase_quarter"].dt.quarter
    df = df.drop(columns=["purchase_quarter"])

# Remove Price Outliers (IQR Method)
if "ticket_price_cr" in df.columns:
    Q1 = df["ticket_price_cr"].quantile(0.25)
    Q3 = df["ticket_price_cr"].quantile(0.75)
    IQR = Q3 - Q1

    df = df[
        (df["ticket_price_cr"] >= Q1 - 1.5 * IQR) &
        (df["ticket_price_cr"] <= Q3 + 1.5 * IQR)
    ]

# Final Output
print("Cleaned Shape:", df.shape)

df.to_csv("cleaned_house_sales.csv", index=False)

print(" data cleaned")
