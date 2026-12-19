# Data

The raw dataset (`credit_card_transactions.csv`, 200,000 rows × 25 columns)
and the cleaned dataset (`clean_transactions.csv`, 198,054 rows) are **not
committed to this repository** for the following reasons:

- **Size** — both files exceed GitHub's recommended 50 MB limit.
- **Licensing** — the dataset was supplied as course material for
  assignment and is not redistributed here.
- **Academic integrity** — course-provided data is for assessment use only.

## Where the data lives

| Dataset | Location |
|---|---|
| Raw | DigiXT S3 lakehouse: `s3a://lakehouse/.../credit_card_transactions` |
| Cleaned | DigiXT S3 lakehouse: `s3a://lakehouse/.../clean_transactions` |

## How to reproduce

1. Obtain `credit_card_transactions.csv` from the course portal.
2. Place it at `data/credit_card_transactions.csv` (git-ignored).
3. Run `python src/clean_data.py` to produce `data/clean_transactions.csv`.

## Data dictionary

| Column | Type | Description |
|---|---|---|
| `transaction_timestamp` | datetime (UTC) | Transaction time |
| `local_hour` | int | Hour of day (0–23) |
| `minutes_since_last_transaction` | decimal | Velocity feature |
| `amount_usd` | decimal | Transaction amount in USD |
| `merchant_category` | string | 13 categories |
| `channel` | string | pos / ecommerce / mobile_app / atm |
| `is_recurring` | bool | Recurring transaction flag |
| `is_cross_border` | bool | Cross-border flag |
| `merchant_risk_score` | int (0–100) | Merchant risk |
| `device_trust_score` | int (0–100) | Device trust (online only) |
| `is_new_device` | bool | New device flag |
| `ip_proxy_type` | string | none / vpn / hosting / tor |
| `ip_risk_score` | int | IP risk |
| `is_ip_country_mismatch` | bool | IP/country mismatch |
| `authentication_result` | string | Auth outcome |
| `three_ds_result` | string | 3-D Secure result |
| `cvv_result` | string | CVV check |
| `avs_result` | string | Address verification |
| `distance_from_home_km` | decimal | Geo distance |
| `transaction_count_1h` | int | Velocity (1h) |
| `transaction_count_24h` | int | Velocity (24h) |
| `transaction_amount_24h_usd` | decimal | Velocity amount (24h) |
| `amount_to_avg_ratio` | decimal | Amount vs. average |
| `declined_count_24h` | int | Declines in 24h |
| `is_fraud` | binary (0/1) | **Target** |
