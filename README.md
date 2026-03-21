# Sales ETL Pipeline

## Version 1:

> A production-style ETL pipeline built with Python and Pandas for processing, cleaning, and validating sales data.

---

## Project Overview

This project is a Data Engineering ETL (Extract, Transform, Load) pipeline that extracts raw sales data, transforms it into clean and consistent data, performs data quality checks, and loads the processed data into a structured CSV file.

The pipeline is designed to simulate real-world ETL processes used in modern data engineering workflows.

---

## ETL Architecture

![ETL Architecture](docs/etl_architecture.png)

---

## Problem Statement

Companies often have raw sales data scattered across multiple sources (CSV files, databases, APIs, etc.) that is inconsistent, incomplete, and difficult to analyze.

The goals of this pipeline are:

* Extract raw data from a source (CSV in this case)
* Transform the data into a clean and standardized format
* Handle missing or invalid values
* Add calculated fields (e.g., `total_price`) and metadata (`processed_at`)
* Perform automated data quality checks
* Load the cleaned data into a structured output CSV
* Maintain a logging system to track pipeline runs and errors

---

## Project Structure

```text
sales_etl_pipeline/
│
├── data/
│   ├── raw/
│   │   └── sales_raw_1000.csv
│   └── processed/
│       └── sales_cleaned.csv
│
├── logs/
│   └── pipeline.log
│
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── utils.py
│   ├── quality_check.py
│   └── main.py
│
├── docs/
│   └── etl_architecture.png
│
├── README.md
└── requirements.txt
```

---

## Pipeline Workflow

### 1. Extract

* Reads raw CSV data using Pandas
* Loads data into a DataFrame
* Handles file paths dynamically

---

### 2. Transform

* Standardizes column names (lowercase, trimmed)
* Removes duplicate records
* Handles missing values:

  * `name` → filled with "Unknown"
  * `amount` → filled with mean
  * `date` → filled with a default date
* Converts data types:

  * `amount` → numeric
  * `quantity` → integer
  * `date` → datetime
* Removes invalid rows (amount <= 0)
* Creates new features:

  * `total_price = amount × quantity`
* Adds metadata:

  * `processed_at` timestamp

---

### 3. Data Quality Checks

* Checks for missing values
* Detects duplicate records
* Validates numeric fields
* Identifies non-positive values
* Analyzes categorical consistency
* Logs all findings into `logs/pipeline.log`

---

### 4. Load

* Saves cleaned data to:

  ```
  data/processed/sales_cleaned.csv
  ```
* Automatically creates directories if they do not exist

---

## Features

* Modular ETL design (Extract, Transform, Load)
* Data quality validation layer
* Logging system for monitoring pipeline execution
* Automatic handling of missing and invalid data
* Clean, analysis-ready output dataset
* Scalable structure for future extensions

---

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/evanbosire/SALES_ETL_PIPELINE.git
cd SALES_ETL_PIPELINE
```

---

### 2. Create and activate a virtual environment

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Run the pipeline

```bash
python src/main.py
```

---

### 5. Check outputs

* Cleaned data: `data/processed/sales_cleaned.csv`
* Logs: `logs/pipeline.log`

---

## Key Learnings

* Building modular ETL pipelines
* Handling missing and inconsistent data
* Data validation and quality checks
* Logging and error handling in pipelines
* Structuring real-world data engineering projects

---

## Future Improvements

* Support for multiple data sources (APIs, databases)
* Incremental data loading
* Pipeline scheduling with tools such as Airflow or Prefect
* Advanced data validation rules
* Integration with visualization tools such as Power BI or Tableau

---

## Version 2:

- Integrated PostgreSQL as a data warehouse

**Updates Made:**

- Replaced CSV output with a PostgreSQL database load.
- Used SQLAlchemy and psycopg2 to connect and write data to PostgreSQL.
- Ensured data is inserted into a structured table (`sales_cleaned`).
- Retained all ETL transformations and data quality checks.
- Verified that the pipeline runs successfully and stores data in PostgreSQL.
- Ready for next step: Incremental loading to avoid duplicate inserts.

![ETL Architecture](docs/etl_architecture2.png)

**How to Run Now:**

1. Make sure PostgreSQL is installed and running locally or on a cloud instance.
2. Update `engine` connection in your ETL code with your database credentials.
3. Run the ETL pipeline:
   ```bash
   python src/main.py

## Author

* Brian Bosire Evans
* Aspiring Data Engineer

---

## Acknowledgment

If you find this project useful, consider giving it a star on GitHub.
