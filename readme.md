
# PhoenixProject

### Data Intelligence Workspace

![Version](https://img.shields.io/badge/version-1.0.1-blue)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Tests](https://img.shields.io/badge/tests-32%20passed-brightgreen)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Status](https://img.shields.io/badge/status-active-success)

PhoenixProject is a Python-based data processing
and quality analysis platform designed to automate
spreadsheet cleaning, validation, type conversion,
profiling, auditing, and reporting.

## Overview

PhoenixProject transforms raw spreadsheet data
into structured, validated, and analysis-ready
datasets through an automated processing pipeline
and an interactive web interface.

The platform provides traceability of data
transformations, allowing users to identify
invalid values, evaluate data quality, and
generate comprehensive business reports.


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
- Original data validation
- Pre-conversion validation
- Post-conversion validation
- Before and after quality comparison

### Data Type Conversion

- Configurable numeric type conversion
- Configurable date type conversion
- Mixed date format support
- Invalid numeric value detection
- Invalid date detection
- Non-finite numeric value handling
- Original value preservation
- Invalid value traceability
- Conversion statistics
- Conversion audit reports

Invalid values are replaced with missing values
in the processed dataset while their original
content is preserved in the conversion report.

### Data Profiling

- Descriptive statistics
- Numeric distributions
- Categorical distributions
- Column completeness
- Missing value analysis
- Unique value analysis

### Data Auditing

- Processing metadata
- Unique audit identifiers
- Data retention analysis
- Before and after comparisons
- Column transformation tracking
- Cleaning operation reports
- Data type conversion tracking
- Invalid value traceability
- Original and converted data type comparison
- Consolidated audit reports

### Export

- Processed Excel spreadsheets
- Comprehensive Excel reports
- Executive summaries
- Statistical analysis
- Data quality reports
- Audit documentation
- Data type conversion reports
- Invalid value reports
- Excel formula injection mitigation

The comprehensive Excel report contains ten
dedicated worksheets:

1. Executive Summary
2. Original Data
3. Processed Data
4. Cleaning
5. Type Conversions
6. Invalid Values
7. Data Profiling
8. Statistics
9. Validation
10. Audit

The worksheet names are presented in Portuguese
within the generated reports.

## Processing Pipeline

```mermaid
flowchart TD
    A[Raw Spreadsheet] --> B[Data Import]
    B --> C[Initial Profiling]
    C --> D[Data Cleaning]
    D --> E[Original Data Validation]
    E --> F[Pre-conversion Validation]
    F --> G[Data Type Conversion]
    G --> H[Final Profiling]
    H --> I[Final Validation]
    I --> J[Data Auditing]
    J --> K[Interactive Dashboard]
    J --> L[Excel Export]
    G --> M[Conversion Report]
    M --> J
```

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

Run the automated test suite:

```bash
python -m pytest -v
```

### Test Coverage Areas

- Data importing
- Data cleaning
- Data validation
- Data profiling
- Data processing pipeline
- Data type conversion
- Excel report generation
- Excel export security

### Latest Test Results

| Metric | Result |
|---|---:|
| Total tests | 32 |
| Passed | 32 |
| Failed | 0 |
| Pass rate | 100% |
| Execution time | 1.76s |

Test results correspond to the local validation
of version 1.0.1.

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

The following features are outside the current scope:

- Password-protected workbooks
- Complex spreadsheet layouts
- Macro preservation
- Original Excel formula preservation
- Automatic correction of invalid business values
- Automatic conversion of localized currency formats
- Automatic interpretation of Excel serial dates
- Database integration

Data type conversions require user-defined
column selections.

Invalid values are reported and replaced with
missing values rather than automatically corrected.

## Project Status

**Current version: 1.0.1**

PhoenixProject is an actively maintained portfolio
project focused on Python automation, data
engineering, data quality, and business
intelligence solutions.

For a detailed history of changes, see the
[CHANGELOG](CHANGELOG.md).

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

![Audit Overview](assets/screenshots/audit2.png)

<details>
<summary>View detailed audit and conversion analysis</summary>

![Audit Metadata](assets/screenshots/audit.png)

![Audit Analysis](assets/screenshots/audit3.png)

![Audit Details](assets/screenshots/audit4.png)

![Type Conversion Analysis](assets/screenshots/audit5.png)

![Invalid Value Traceability](assets/screenshots/audit6.png)

</details>

### Export

![Export](assets/screenshots/export.png)

<details>
<summary>More export screenshots</summary>

![Export](assets/screenshots/export2.png)
![Export](assets/screenshots/export3.png)

</details>
