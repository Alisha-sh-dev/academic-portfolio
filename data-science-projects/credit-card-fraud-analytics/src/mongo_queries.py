from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
collection = client["cds3533_project"]["transactions_sample"]

print("--- 1. Compare Fraud vs Authentic Amounts ---")
pipeline1 = [
    { "$group": {
        "_id": "$is_fraud",
        "count": { "$sum": 1 },
        "avg_amount": { "$avg": "$amount_usd" },
        "max_amount": { "$max": "$amount_usd" }
    }},
    { "$sort": { "_id": 1 } }
]
for doc in collection.aggregate(pipeline1):
    print(doc)

print("\n--- 2. Evolution of Fraud by Time (Top 5 Hours) ---")
pipeline2 = [
    { "$match": { "is_fraud": 1 } },
    { "$group": {
        "_id": { "$dateToString": { "format": "%Y-%m-%d %H:00", "date": "$transaction_timestamp" } },
        "fraud_count": { "$sum": 1 }
    }},
    { "$sort": { "fraud_count": -1 } },
    { "$limit": 5 }
]
for doc in collection.aggregate(pipeline2):
    print(doc)

print("\n--- 3. Characteristics of a Fraudulent Transaction ---")
pipeline3 = [
    { "$match": { "is_fraud": 1 } },
    { "$group": {
        "_id": {
            "new_device": "$is_new_device",
            "proxy": "$ip_proxy_type",
            "cross_border": "$is_cross_border"
        },
        "count": { "$sum": 1 },
        "avg_amount": { "$avg": "$amount_usd" }
    }},
    { "$sort": { "count": -1 } },
    { "$limit": 5 }
]
for doc in collection.aggregate(pipeline3):
    print(doc)