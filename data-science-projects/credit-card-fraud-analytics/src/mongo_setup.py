import pandas as pd
from pymongo import MongoClient

print("Reading cleaned CSV...")
# Make sure clean_transactions.csv is in the same folder
df = pd.read_csv('clean_transactions.csv') 

print("Connecting to MongoDB...")
client = MongoClient("mongodb://localhost:27017/")
db = client["cds3533_project"]
collection = db["transactions_sample"]

# Take a sample: 1000 fraud, 4000 normal
fraud = df[df['is_fraud'] == 1].head(1000)
normal = df[df['is_fraud'] == 0].head(4000)
sample_df = pd.concat([fraud, normal])

# Convert timestamps to proper format for MongoDB
sample_df["transaction_timestamp"] = pd.to_datetime(sample_df["transaction_timestamp"])
records = sample_df.where(pd.notnull(sample_df), None).to_dict("records")

print("Uploading to MongoDB...")
collection.delete_many({}) # Clear old data if any
collection.insert_many(records)
print(f"✅ Success! Inserted {len(records)} documents.")