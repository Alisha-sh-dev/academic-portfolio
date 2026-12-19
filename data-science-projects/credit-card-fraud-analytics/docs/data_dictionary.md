# Data Dictionary

## 1. Overview

This document describes the data used in the Credit Card Fraud Analytics project.

The project uses synthetic credit-card transaction records to investigate transaction characteristics, data quality and potential fraud-related patterns.

The dictionary should be maintained alongside the dataset to ensure that fields, data types and analytical definitions remain consistent.

## 2. Dataset Information

| Attribute | Description |
|---|---|
| Dataset | Credit Card Transactions |
| Format | CSV |
| Data type | Synthetic transaction data |
| Primary use | Fraud analytics and transaction analysis |
| Processing | Python and Pandas |
| Analytical tools | Trino SQL and MongoDB |

## 3. Data Dictionary Structure

The following table is the required documentation format for the actual dataset columns.

| Column name | Data type | Description | Example | Nullable |
|---|---|---|---|---|
| To be verified | To be verified | Business meaning of the field | Actual value | Yes/No |

**Important:** Populate this table from the actual CSV headers and values. Do not assume field names or data types.

## 4. Data Quality Dimensions

The project considers the following data quality dimensions:

### 4.1 Completeness

Checks whether required transaction attributes contain missing or null values.

### 4.2 Validity

Checks whether values conform to expected formats, types and business rules.

### 4.3 Consistency

Identifies inconsistent representations of transaction attributes, categories and other fields.

### 4.4 Uniqueness

Checks for duplicate transaction records and potential duplicate identifiers.

### 4.5 Accuracy

Evaluates whether available values are plausible and suitable for the intended analysis.

Because the dataset is synthetic, these checks establish data consistency rather than real-world financial accuracy.

## 5. Derived Analytical Attributes

The following analytical concepts are explored in the project:

| Analytical attribute | Purpose |
|---|---|
| Fraud indicator | Supports fraud-related transaction analysis |
| Transaction channel | Enables comparison between transaction channels |
| Device/IP risk | Supports investigation of device and network-related indicators |
| Transaction category | Enables category-level analysis |
| Cross-border activity | Supports geographical transaction comparisons |
| Transaction value | Supports high-value transaction analysis |

The exact source fields and transformation rules must be documented against the implemented SQL and Python code.

## 6. Data Processing Rules

The data preparation process should document:

- Missing-value handling.
- Duplicate-record handling.
- Type conversions.
- Category standardisation.
- Invalid-value treatment.
- Derived-field calculations.

Any transformation that changes the original transaction records should be documented in the relevant Python or SQL implementation.

## 7. Data Governance

- Use authorised datasets.
- Preserve the original raw dataset where practical.
- Keep processed data separate from raw data.
- Document transformations.
- Avoid exposing sensitive financial information.
- Maintain consistent field definitions across processing and analytics stages.

## 8. Maintenance

Update this document whenever:

- Dataset columns change.
- New fields are introduced.
- Data types are modified.
- Transformation rules change.
- New analytical attributes are created.
