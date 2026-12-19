# Big Data Analytics Project: Credit Card Fraud Detection

## 📌 Project Overview
This repository contains the end-to-end Big Data Analytics pipeline developed for the **CDS 3533 Final Project**. The objective is to ingest, clean, and analyze a 200,000-row synthetic credit card transactions dataset to identify patterns and characteristics of fraudulent activity.

The solution utilizes a **dual-architecture approach**:
1. **Local Prototype:** A Python-based local environment using Docker, PostgreSQL, and VS Code to write and test data cleaning scripts and NoSQL aggregations.
2. **Cloud Lakehouse:** The **DigiXT / Discovery Hub** platform (powered by Amazon S3 and Trino SQL) for distributed data storage, quality validation, and interactive Exploratory Data Analysis (EDA).

---

## 🛠️ Technology Stack
* **Cloud Storage & Engine:** DigiXT, Amazon S3 (Lakehouse), Trino SQL
* **Local Prototype:** Docker, Docker Compose, PostgreSQL 15
* **Programming:** Python 3.x, Pandas, NumPy, SQLAlchemy
* **NoSQL Database:** MongoDB, PyMongo
* **Data Visualization:** Matplotlib, Seaborn
* **IDE / Tools:** Visual Studio Code (VS Code), Trino Web UI, MongoDB Compass

---

## 📂 Repository Structure

```text
📦 Project
 ┣ 📜 docker-compose.yml           # Provisions local PostgreSQL & MongoDB for prototyping
 ┣ 📜 load_data.py                 # Ingests raw CSV to local PostgreSQL
 ┣ 📜 clean_data.py                # Cleans raw data and exports clean_transactions.csv
 ┣ 📜 data_products.py             # Generates 4 visual stories (PNG charts)
 ┣ 📜 mongo_setup.py               # Samples clean data and loads it into MongoDB
 ┣ 📜 mongo_queries.py             # Runs 3 NoSQL aggregation pipelines
 ┣ 📜 credit_card_transactions.csv # Raw, corrupted dataset
 ┣ 📜 clean_transactions.csv       # Processed, clean dataset
 ┗ 📜 README.md                    # Project documentation
```

---

## 🚀 Execution Workflow

### Phase 1: Local Prototyping & Data Cleaning
To resolve intentional data quality defects (invalid timestamps, comma-decimals, messy categories), a Python pipeline was built and tested locally.

1. **Start Local Services:**
   ```bash
   docker-compose up -d
   ```

2. **Ingest Raw Data:**
   ```bash
   python load_data.py
   ```

3. **Run the Cleaning Pipeline:**
   ```bash
   python clean_data.py
   ```
   > **Note:** This script parses timestamps, fixes comma-decimals, normalizes categories, and drops unanalysable rows. It exports the final result as `clean_transactions.csv` (reducing the dataset from 200,000 to 198,054 rows).

---

### Phase 2: Cloud Analytics & EDA (DigiXT)
1. Log in to the **HCT DigiXT / Discovery Hub** platform.
2. **Ingest Raw Data:** Upload `credit_card_transactions.csv` as `credit_card_transactions`. Ensure all columns are set to `STRING` type to preserve the raw defects for **Task 4 (Before Cleaning)**.
3. **Ingest Clean Data:** Upload `clean_transactions.csv` as `clean_transactions`. DigiXT will automatically infer proper `TIMESTAMP` and `DOUBLE` types (**Task 6 - After Cleaning**).
4. Execute the SQL quality checks and EDA queries directly in the **DigiXT Trino SQL** workspace.

---

### Phase 3: NoSQL Analysis (MongoDB via VS Code)
1. **Load the NoSQL Database:**
   ```bash
   python mongo_setup.py
   ```
   > **Note:** This samples 1,000 fraudulent and 4,000 authentic transactions into a MongoDB collection.

2. **Run the Aggregation Pipelines:**
   ```bash
   python mongo_queries.py
   ```
   > **Note:** This compares fraud amounts, finds temporal fraud spikes, and identifies high-risk device/proxy combinations.

---

### Phase 4: Generate Data Products
```bash
python data_products.py
```
> **Note:** This generates four PNG charts (heatmaps, box plots, bar charts) used in the final report.

---

## 📊 Key Results & Findings
* **Data Quality Resolution:** DigiXT initially flagged **3,041 invalid timestamps** and **381 comma-decimal amounts**. The Python pipeline successfully cleaned the data, resulting in **0 errors** during re-validation in DigiXT.
* **Fraud Characteristics:** Fraudulent transactions average a significantly higher amount (**\$207** vs **\$162**) than authentic ones.
* **Risk Indicators:** The strongest indicators of fraud are **new devices**, **VPN/Proxy usage**, and **late-night transactions (00:00 - 05:00)**.