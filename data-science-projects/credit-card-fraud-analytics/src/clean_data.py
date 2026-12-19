import pandas as pd
import numpy as np
from sqlalchemy import create_engine

print("Connecting to database...")
engine = create_engine('postgresql+psycopg2://admin:secret@localhost:5432/projectdb')

print("Reading raw data...")
df = pd.read_sql('SELECT * FROM raw_transactions', engine)

# 1. FIX TIMESTAMPS
print("Cleaning timestamps...")
def parse_timestamp(s):
    if pd.isna(s): return pd.NaT
    s = str(s).strip()
    try: return pd.to_datetime(s, format="ISO8601", utc=True)
    except: pass
    for fmt in ("%Y-%m-%d %H:%M:%S", "%m/%d/%Y %H:%M:%S"):
        try: return pd.to_datetime(s, format=fmt, utc=True)
        except: continue
    return pd.NaT # The invalid 2025-13-40T25:61:00Z becomes NaT here

df["transaction_timestamp"] = df["transaction_timestamp"].apply(parse_timestamp)

# 2. FIX AMOUNTS (COMMA DECIMALS)
print("Cleaning amounts...")
def clean_amount(x):
    if pd.isna(x): return np.nan
    x = str(x).strip().replace('"', '')
    if ',' in x and '.' not in x:
        x = x.replace(',', '.') # Fixes "1010,89" to "1010.89"
    return pd.to_numeric(x, errors="coerce")

df["amount_usd"] = df["amount_usd"].apply(clean_amount)

# 3. NORMALIZE CATEGORIES & CHANNELS
print("Cleaning categories...")
df["merchant_category"] = df["merchant_category"].str.strip().str.lower().replace({"e-comerce": "ecommerce"})
df["channel"] = df["channel"].str.strip().str.lower()

# 4. FIX LABELS
df["is_fraud"] = pd.to_numeric(df["is_fraud"], errors="coerce")

# 5. DROP INVALID ROWS (The one with the broken timestamp)
df = df.dropna(subset=['transaction_timestamp', 'amount_usd', 'is_fraud'])

print(f"Cleaned data rows: {len(df)}")
print("Saving to database as 'clean_transactions'...")

# Save to a new table
df.to_sql('clean_transactions', engine, if_exists='replace', index=False)
print("✅ Done! Clean data saved to PostgreSQL.")

df = pd.read_sql('SELECT * FROM clean_transactions', engine)
df.to_csv('clean_transactions.csv', index=False)