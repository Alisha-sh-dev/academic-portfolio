# System Architecture

## 1. Project Overview

The Credit Card Fraud Analytics project implements an end-to-end data engineering and analytics workflow using synthetic credit-card transaction data.

The system combines Python-based data preparation, cloud object storage, distributed SQL analytics and MongoDB to explore transaction behaviour and potential fraud indicators.

## 2. Architecture Overview

The project follows a layered data processing architecture.

```mermaid
flowchart TD
    A["Raw Transaction Dataset (CSV)"]
    B["Python Data Preparation"]
    C["Data Quality Validation"]
    D["Clean Transaction Dataset"]
    E["S3-Compatible Object Storage"]
    F["DigiXT Data Platform"]
    G["Trino SQL Analytics"]
    H["Analytical Data Products"]
    I["MongoDB"]
    J["Aggregation and Reporting"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
    D --> I
    I --> J
```

## 3. Architecture Components

### 3.1 Data Source

The project uses synthetic credit-card transaction records as its primary data source.

The dataset provides transaction attributes that can be explored to identify patterns associated with potentially suspicious activity.

### 3.2 Data Preparation

Python and Pandas are used to prepare transaction data.

The preparation workflow includes:

- Loading transaction records.
- Inspecting dataset structure.
- Handling missing and inconsistent values.
- Identifying duplicate records.
- Standardising data formats.
- Producing cleaned transaction data.

Main implementation:
`src/clean_data.py`

### 3.3 Data Storage and Platform

The cleaned data is prepared for storage in an S3-compatible object storage environment.

DigiXT is used as the data platform within the project workflow.

The storage layer supports subsequent analytical processing.

### 3.4 SQL Analytics

Trino is used to execute SQL queries against the available analytical data.

The analysis explores:

- Fraud-related transaction patterns.
- Transaction behaviour across channels.
- Device and IP-related risk indicators.
- High-value transaction categories.
- Cross-border transaction activity.

### 3.5 MongoDB Analytics

MongoDB provides a document-oriented data storage and aggregation component.

The project includes database setup and aggregation query implementations.

Relevant implementation:
- `src/mongo_setup.py`
- `src/mongo_queries.py`

### 3.6 Visualisation

Python visualisation libraries are used to communicate analytical findings.

The project includes visualisations covering:

- Fraud-related transaction patterns.
- Device and IP risk.
- High-value transaction categories.
- Cross-border activity.

## 4. Technology Stack

| Component | Technology |
|---|---|
| Programming | Python |
| Data processing | Pandas, NumPy |
| SQL analytics | Trino |
| Data platform | DigiXT |
| Object storage | S3-compatible storage |
| NoSQL database | MongoDB |
| Visualisation | Matplotlib, Seaborn |
| Containerisation | Docker Compose |

## 5. Data Processing Workflow

1. Obtain the synthetic transaction dataset.
2. Load the dataset into the Python processing environment.
3. Perform data inspection and cleaning.
4. Validate data quality.
5. Prepare the cleaned dataset.
6. Store and organise analytical data.
7. Execute SQL-based analysis using Trino.
8. Perform MongoDB aggregation queries.
9. Generate visualisations.
10. Interpret findings and document limitations.

## 6. Security and Data Considerations

- Use synthetic or authorised datasets only.
- Never commit database credentials or API keys.
- Store environment-specific configuration outside source code.
- Avoid publishing personal or identifiable financial information.
- Validate data before analytical processing.

## 7. Limitations

This project demonstrates analytical methods using synthetic transaction data.

The results should not be interpreted as a production fraud detection system. Transaction patterns and risk indicators require further validation against appropriately labelled real-world data.

The project does not establish that every flagged transaction represents confirmed fraud.
