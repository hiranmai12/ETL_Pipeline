# Automated Data Cleaning and ETL Tool

A Python-based desktop application that automates Excel data cleaning, handles missing values, generates data quality reports, and loads cleaned datasets into a PostgreSQL database.

## Overview

The Automated Data Cleaning and ETL Tool simplifies data preprocessing through a user-friendly graphical interface built with Tkinter. Users can upload raw Excel datasets, select cleaning operations, handle missing values when required, review data quality metrics, and export cleaned data or load it into PostgreSQL.

## Features

### 1. Excel File Handling
- Browse and select raw Excel files.
- Read datasets using Pandas.
- Automatically detect column names and data.

### 2. Data Cleaning
- Remove duplicate rows.
- Remove completely blank rows.
- Trim leading and trailing spaces from text columns.
- Convert text values into Title Case.

### 3. Missing Value Handling
Users can optionally handle missing values using:
- Mean
- Median
- Mode
- Zero
- Custom value
- Remove rows
- Forward fill
- Backward fill

Missing value handling is optional. Users can skip it and retain existing missing values.

### 4. Data Quality Report
Automatically generates a report containing:
- Original and cleaned row counts.
- Total rows removed.
- Total columns.
- Duplicate rows removed.
- Blank rows removed.
- Missing values before and after cleaning.
- Missing values filled.
- Data retention percentage.

The quality report can be exported as an Excel file with separate summary and column analysis sheets.

### 5. Data Export
- Export cleaned datasets as Excel files.
- Export data quality reports as Excel files.
- Save output files in a user-selected folder.

### 6. PostgreSQL Integration
- Connect to a PostgreSQL database.
- Load cleaned datasets into database tables.
- Support three loading methods:
  - `fail` – Prevent loading if the table already exists.
  - `append` – Add records to an existing table.
  - `replace` – Replace an existing table and its data.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Tkinter | Graphical user interface |
| Pandas | Data manipulation and cleaning |
| OpenPyXL | Excel file processing |
| PostgreSQL | Relational database |
| SQLAlchemy | Database connectivity |
| Psycopg2 | PostgreSQL driver |

## Project Structure

```text
Automated_Data_Cleaning_Tool/
│
├── main.py
├── gui.py
├── data_cleaning.py
├── missing_values.py
├── quality_report.py
├── database.py
├── requirements.txt
├── README.md
│
├── input/
│   └── raw_data.xlsx
│
└── output/
    ├── cleaned_data.xlsx
    └── quality_report.xlsx
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Automated_Data_Cleaning_Tool
```

### 2. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

- Install PostgreSQL and pgAdmin.
- Create a database named `data_cleaning_db`.

```sql
CREATE DATABASE data_cleaning_db;
```

- Enter your PostgreSQL connection details in the application's database loading window.

### 5. Run the Application

```bash
python main.py
```

## ETL Workflow

The application follows an Extract, Transform, Load workflow.

**Extract**
- Upload and read raw Excel datasets.

**Transform**
- Remove duplicate and blank rows.
- Standardize text values.
- Handle missing values when required.
- Generate data quality metrics.

**Load**
- Export cleaned datasets to Excel.
- Load cleaned records into PostgreSQL.

## How to Use

1. Launch the application.
2. Browse and select a raw Excel file.
3. Choose the required data cleaning operations.
4. Optionally select a column and missing value handling method.
5. Select an output folder.
6. Click **Clean Data**.
7. Review the cleaning summary and generated quality report.
8. Click **Load to PostgreSQL** if database storage is required.
9. Verify the loaded records using SQL queries.

## Sample SQL Queries

View loaded records:

```sql
SELECT * FROM cleaned_data;
```

Count the loaded records:

```sql
SELECT COUNT(*) FROM cleaned_data;
```

Check the table structure:

```sql
SELECT column_name, data_type
FROM information_schema.columns
WHERE table_name = 'cleaned_data';
```
## Screenshots

### Main GUI
![Main GUI](screenshots/1(1).png)
![Main GUI](screenshots/1(2).png)
### Cleaning Options
![Cleaning Options](screenshots/1(3).png)
![Cleaning Options](screenshots/1(4).png)
### Quality Report
![Quality Report](screenshots/1(5).png)
![Quality Report](screenshots/1(6).png)
![Quality Report](screenshots/Screenshot 2026-12-22 170057.png)

## Future Enhancements

- Before-and-after dataset preview.
- Multiple Excel worksheet support.
- Column-level cleaning configuration.
- Additional data validation rules.
- Cleaning history and execution logs.
- Data visualization and profiling.
- Large dataset processing with progress indicators.

## Learning Outcomes

This project demonstrates practical implementation of:

- Python GUI development.
- Data manipulation using Pandas.
- Data preprocessing and missing value imputation.
- Data quality assessment.
- Excel automation.
- ETL workflow development.
- PostgreSQL database integration.
- SQLAlchemy database operations.

