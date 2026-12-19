# Data Directory

This directory contains the datasets used in the Credit Card Fraud Analytics project.

## Dataset Overview

The project analyses synthetic credit-card transaction data to explore transaction patterns, identify potential fraud indicators and demonstrate data engineering workflows.

## Dataset Files

| Dataset | Description |
|---|---|
| `credit_card_transactions.csv` | Original transaction dataset |
| `clean_transactions.csv` | Cleaned and processed transaction records |

*Update filenames above to match the actual files included in the repository.*

## Data Processing

The data preparation workflow includes:

1. Loading the original transaction records.
2. Inspecting missing values and inconsistent data.
3. Identifying duplicate records.
4. Standardising data formats and field values.
5. Validating transaction attributes.
6. Exporting the cleaned dataset for further analysis.

## Data Privacy and Usage

- Do not upload confidential, personal or identifiable financial information.
- Do not include payment card numbers, authentication details or private customer records.
- Use only datasets that are appropriately licensed or authorised for publication.
- Large datasets may be excluded from GitHub. Refer to the project README for instructions on obtaining or preparing the data.

## Reproducibility

Run the data preparation script from the project root:

```bash
python src/clean_data.py
```

Refer to the main project README for complete installation and execution instructions.
