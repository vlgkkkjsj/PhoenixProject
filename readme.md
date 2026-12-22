
# PhoenixProject

### Data Intelligence Workspace

PhoenixProject is a Python-based data processing
and quality analysis platform designed to automate
spreadsheet cleaning, validation, profiling,
auditing, and reporting.

## Overview

PhoenixProject transforms raw spreadsheet data
into structured, validated, and analysis-ready
datasets through an automated processing pipeline
and an interactive web interface.

## Features

### Data Import

- Excel support: XLSX, XLS and XLSM
- CSV support
- Worksheet selection
- Custom header configuration
- CSV delimiter configuration
- Character encoding selection

### Data Cleaning

- Duplicate removal
- Empty row and column removal
- Column name normalization
- Text field standardization
- Missing value identification

### Data Validation

- Required column validation
- Numeric field validation
- Date field validation
- Issue severity classification
- Before and after quality comparison

### Data Profiling

- Descriptive statistics
- Numeric distributions
- Categorical distributions
- Column completeness
- Missing value analysis
- Unique value analysis

### Data Auditing

- Processing metadata
- Data retention analysis
- Before and after comparisons
- Column transformation tracking
- Cleaning operation reports

### Export

- Processed Excel spreadsheets
- Comprehensive Excel reports
- Executive summaries
- Statistical analysis
- Data quality reports
- Audit documentation

## Application Interface

The application provides seven dedicated workspaces:

1. Dashboard
2. Data Import
3. Data Explorer
4. Data Quality
5. Statistics
6. Audit
7. Export

The interface is built with Streamlit and Plotly,
using a custom monochromatic dark theme.

## Technology Stack

- Python
- Pandas
- NumPy
- OpenPyXL
- XLRD
- Streamlit
- Plotly
- Pytest

## Architecture

The project follows a modular architecture,
separating data processing, business logic,
report generation, and presentation layers.

## Processing Pipeline

Raw Data
    -> Import
    -> Initial Profiling
    -> Cleaning
    -> Validation
    -> Final Profiling
    -> Audit
    -> Export

## Installation

Clone the repository and navigate to the
project directory.

Create a virtual environment:

    python -m venv .venv

Activate the environment on Windows:

    .venv\Scripts\activate

Install dependencies:

    python -m pip install -r requirements.txt

## Running the Application

    python -m streamlit run app.py

Open the application in your browser:

    http://localhost:8501

## Running Tests

    python -m pytest -v

## Use Cases

- Spreadsheet automation
- Business data cleaning
- Sales data preparation
- Inventory data analysis
- Data quality assessment
- Automated business reporting
- ETL preprocessing

## Data Privacy

Uploaded files are processed using temporary
storage. Generated results are available within
the active application session.

Users should review exported reports before
sharing sensitive business information.

## Limitations

PhoenixProject processes structured tabular data.

Password-protected workbooks, complex spreadsheet
layouts, and preservation of macros or original
Excel formulas are outside the current scope.

## Project Status

Version 1.0.0

Developed as a portfolio project focused on
Python automation, data engineering, and
business intelligence solutions.


## Application Preview

### Dashboard

![Dashboard](assets/screenshots/dashboard.png)

<details>
<summary>More dashboard screenshots</summary>

![Dashboard Analytics](assets/screenshots/dashboard2.png)
![Dashboard Details](assets/screenshots/dashboard3.png)

</details>

### Data Import

![Import](assets/screenshots/import.png)

<details>
<summary>More import screenshots</summary>

![Import Settings](assets/screenshots/import2.png)
![Validation Settings](assets/screenshots/import3.png)

</details>

### Data Explorer

![Data Explorer](assets/screenshots/data.png)

<details>
<summary>More data explorer screenshots</summary>

![Data Explorer](assets/screenshots/data2.png)
![Data Explorer](assets/screenshots/data3.png)
![Data Explorer](assets/screenshots/data4.png)

</details>

### Data Quality

![Data Quality](assets/screenshots/quality.png)

<details>
<summary>More quality screenshots</summary>

![Quality Details](assets/screenshots/quality2.png)

</details>

### Statistics

![Statistics](assets/screenshots/statistics2.png)

<details>
<summary>More statistical analysis screenshots</summary>

![Statistics](assets/screenshots/statistics.png)
![Statistics](assets/screenshots/statistics3.png)
![Statistics](assets/screenshots/statistics4.png)

</details>

### Audit

![Audit](assets/screenshots/audit2.png)

<details>
<summary>More audit screenshots</summary>

![Audit](assets/screenshots/audit.png)
![Audit](assets/screenshots/audit3.png)
![Audit](assets/screenshots/audit4.png)

</details>

### Export

![Export](assets/screenshots/export.png)

<details>
<summary>More export screenshots</summary>

![Export](assets/screenshots/export2.png)
![Export](assets/screenshots/export3.png)

</details>
