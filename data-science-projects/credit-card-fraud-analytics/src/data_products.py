import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine

# Connect to Database
engine = create_engine('postgresql+psycopg2://admin:secret@localhost:5432/projectdb')

# ---------------------------------------------------------
# DATA PRODUCT 1: FRAUD RISK PROFILE
# ---------------------------------------------------------
print("Generating Data Product 1...")
df = pd.read_sql('SELECT * FROM clean_transactions', engine)

# Story 1A: Fraud by Channel and Time (Heatmap)
df['hour'] = pd.to_datetime(df['transaction_timestamp']).dt.hour
fraud_time = df[df['is_fraud'] == 1].groupby(['channel', 'hour']).size().unstack(fill_value=0)

plt.figure(figsize=(12, 5))
sns.heatmap(fraud_time, cmap="Reds", linewidths=.5)
plt.title('Story 1A: Fraud Occurrences by Channel and Hour of Day')
plt.xlabel('Hour of Day (0-23)')
plt.ylabel('Channel')
plt.tight_layout()
plt.savefig('story_1A_fraud_heatmap.png')
plt.close()

# Story 1B: Device/IP Risk Signals
risk_data = df.copy()
risk_data['ip_proxy_type'] = risk_data['ip_proxy_type'].fillna('none')
risk_data['is_new_device'] = risk_data['is_new_device'].fillna('missing')
risk_plot = risk_data.groupby(['is_new_device', 'ip_proxy_type'])['is_fraud'].mean().reset_index()

plt.figure(figsize=(10, 5))
sns.barplot(data=risk_plot, x='is_new_device', y='is_fraud', hue='ip_proxy_type')
plt.title('Story 1B: Fraud Rate by Device Status and IP Proxy Type')
plt.ylabel('Fraud Rate')
plt.xlabel('Is New Device (1=Yes, 0=No)')
plt.tight_layout()
plt.savefig('story_1B_device_ip_risk.png')
plt.close()


# ---------------------------------------------------------
# DATA PRODUCT 2: HIGH-VALUE & CROSS-BORDER TRANSACTIONS
# ---------------------------------------------------------
print("Generating Data Product 2...")
high_val = df[df['amount_usd'] > 500]

# Story 2A: High-Value Transactions by Category
plt.figure(figsize=(12, 5))
sns.boxplot(data=high_val, x='merchant_category', y='amount_usd')
plt.xticks(rotation=45)
plt.title('Story 2A: Distribution of High-Value Transactions (>$500) by Category')
plt.ylabel('Amount (USD)')
plt.xlabel('Merchant Category')
plt.tight_layout()
plt.savefig('story_2A_high_value_categories.png')
plt.close()

# Story 2B: Cross-Border Behavior
cross_border_data = df.groupby('is_cross_border')['amount_usd'].mean().reset_index()
plt.figure(figsize=(6, 4))
sns.barplot(data=cross_border_data, x='is_cross_border', y='amount_usd')
plt.title('Story 2B: Average Amount for Cross-Border vs Domestic')
plt.ylabel('Average Amount (USD)')
plt.xlabel('Is Cross Border (1=Yes, 0=No)')
plt.tight_layout()
plt.savefig('story_2B_cross_border.png')
plt.close()

print("✅ Success! 4 charts have been saved as PNG images in your folder.")