import pandas as pd
from sqlalchemy import create_engine

print("Connecting to PostgreSQL...")
# Notice the +psycopg2 in the line below
engine = create_engine('postgresql+psycopg2://admin:secret@localhost:5432/projectdb')

print("Reading CSV...")
# Read everything as string first so we don't lose any messy data during load
df = pd.read_csv('credit_card_transactions.csv', dtype=str)

print("Uploading to PostgreSQL (this might take a minute)...")
# Create a table called 'raw_transactions' in PostgreSQL
df.to_sql('raw_transactions', engine, if_exists='replace', index=False)

print("Data loaded successfully!")