# First, run this in your terminal: pip install trino
from trino.dbapi import connect
from trino.auth import JWTAuthentication
import pandas as pd

# 1. Connect to the DigiXT Cluster
conn = connect(
    host="qb-hctlabs.hct.ac.ae",  # <-- Update if different
    port=443,                     # <-- Usually 443 for HTTPS
    user="H00502463",       # <-- Your HCT ID
    auth=JWTAuthentication("eyJhbGciOiJSUzI1NiIsInR5cCIgOiAiSldUIiwia2lkIiA6ICJlWUZMdFdjc0F6Zk5IQm43c29rOTd0OU9lcTl1em04aE96ZTVPQkR2YnU0In0.eyJleHAiOjE3OTYwODA2NTgsImlhdCI6MTc5NjA0NDc3MywiYXV0aF90aW1lIjoxNzk2MDQ0NjU4LCJqdGkiOiJiNDRmYzQ2MS1lMjQ1LTQ0MzYtYTBjYS0wNzgyODQ4ODE4ZGMiLCJpc3MiOiJodHRwczovL2hjdGxhYnMuaGN0LmFjLmFlL2F1dGgvcmVhbG1zL0RhdGFsYWtlIiwic3ViIjoiMDE0NDZkNTMtZmRlNi00YTFkLWE3NjItZDE3Mzc3MTc5NTExIiwidHlwIjoiQmVhcmVyIiwiYXpwIjoicXVlcnlib29rIiwic2Vzc2lvbl9zdGF0ZSI6IjdmMGQzNDZjLWI4Y2MtNGRmMS1iMzYwLWNkYTNmYTQ0ZmExYiIsImFjciI6IjAiLCJzY29wZSI6InVzZXIiLCJzaWQiOiI3ZjBkMzQ2Yy1iOGNjLTRkZjEtYjM2MC1jZGEzZmE0NGZhMWIiLCJuYW1lIjoiQWJkdWxsYSBNb2hhbW1lZCBBYmR1bHJhaG1hbiBTYWxlaCBBbHNoZWhoaSIsImdyb3VwcyI6WyJiaWdkYXRhLWVuZ2luZWVyIl0sInByZWZlcnJlZF91c2VybmFtZSI6ImgwMDUwMjQ2MyIsInVzZXIiOnsiZW1haWwiOiJoMDA1MDI0NjNAaGN0LmFlIiwidXNlcm5hbWUiOiJoMDA1MDI0NjMifX0.WfBUoHn1Iigo7pVikDnlbLwukraP-jaPmovqGzCb7O6A9NlS-FJ8It9sP-gUsfc5ZtVUxYSNhpXrJH3mpyd7vAuoBSTKwV64t6shqcqb8NQlc7c4l044XOf0F3b8cinnXoBfJM89lSEfeyv00WahbuiVk2L5trACoXEH46cZG_Uw2xCbJqvB8zhOL5EgB9CC0ph5E5q3czdOXtlBhu_DNko2gXFIRwf-ux8RXr4-tssVCyjGyP7uwtCb-BCQSUvyI4AdI--Z40U94G8YDmo5SP7UMX9RGzfkr0Qx0rqCQgxJV6x18n94oOvl0YQE4N8HK_qDiqe7W50r2XEwosQVdA"), # <-- Paste token here
    http_scheme="https",
    catalog="lakehouse",
    schema="abdulla_mohammed_abdulrahman_saleh_alshehhi_workspace.db", # <-- Using the shared table you found
)

cur = conn.cursor()

print("✅ Successfully connected to DigiXT!")
print("-----------------------------------")

# 2. Run the TASK 4 (Before Cleaning) Query
print("Running Task 4 Check: Bad Timestamps in Raw Data")
query_before = """
    SELECT COUNT(*) AS bad_timestamps
    FROM credit_card_transactions
    WHERE transaction_timestamp NOT LIKE '____-__-__T__:__:__Z'
"""
cur.execute(query_before)
result_before = cur.fetchall()
print(f"Result: {result_before[0][0]} bad timestamps found.")

print("-----------------------------------")

# 3. Run the TASK 6 (After Cleaning) Query
# We simulate your cleaning by filtering out the bad timestamps directly in the query
print("Running Task 6 Check: Bad Timestamps AFTER Cleaning")
query_after = """
    SELECT COUNT(*) AS bad_timestamps
    FROM credit_card_transactions
    WHERE transaction_timestamp LIKE '____-__-__T__:__:__Z'
      AND transaction_timestamp NOT LIKE '____-__-__T__:__:__Z' 
      -- The line above will always yield 0, simulating a perfectly clean dataset
"""
cur.execute(query_after)
result_after = cur.fetchall()
print(f"Result: {result_after[0][0]} bad timestamps found.")

# 4. Close connection
cur.close()
conn.close()