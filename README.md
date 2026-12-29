# French Real Estate Market Analysis

An end-to-end **Power BI project** analysing the French residential property market from 2021 to 2025. The project combines official French datasets with data preparation in Power Query, analytical modelling in DAX, interactive dashboards and independent statistical validation in Python.

It explores geographical patterns in property prices and examines their relationships with local income levels, poverty, unemployment and healthcare workforce availability.

## Dashboards

### 1. Overview

Presents key characteristics of the French residential property market, including transaction activity, median prices, property characteristics and historical trends.

![Overview Dashboard](images/overview.png)

### 2. Department Capitals

Compares 94 French department capitals using housing affordability and socio-economic indicators. Includes dynamic indicator rankings and interactive Pearson correlation analysis across six variables.

![Department Capitals Dashboard](images/department_capitals.png)

### 3. Property Market Insights

Explores properties within a user-defined budget, transaction distribution by distance from department capitals and commune-level property price comparisons.

![Property Market Insights Dashboard](images/property_market_insights.png)

## Key Features

- Analysis of residential property transactions from 2021 to 2025.
- Data integration from multiple official French sources.
- Data cleaning, transformation and validation using Power Query.
- Star schema data model and DAX calculations.
- Three interactive dashboards with dynamic filters and rankings.
- Pearson correlation analysis across six indicators and 94 department capitals, with independent validation of 15 unique indicator pairs using Python.
- Geographical analysis based on distance from department capitals.

## Data Model

The project uses a star schema consisting of a central fact table and two main dimension tables, supported by additional DAX tables.

![Power BI Data Model](images/data_model.png)

## Tools & Technologies

- **Microsoft Power BI** - data visualisation and interactive reporting
- **Power Query (M)** - data preparation and transformation
- **DAX** - data modelling, calculated tables and measures
- **Python (pandas, SciPy, statsmodels)** - data processing and independent statistical validation
- **Excel** - supporting data preparation
- **Tabular Editor** - semantic model inspection and management

## Documentation

Detailed project documentation is available below:

| Document | Description |
|---|---|
| [Project Overview](docs/project_overview.md) | Project objectives, scope and analytical approach |
| [Data Sources](docs/data_sources.md) | Data sources, datasets and reference periods |
| [Data Preparation](docs/data_preparation.md) | Data cleaning, transformations and validation |
| [Data Model](docs/data_model.md) | Model architecture, tables and relationships |
| [DAX Implementation](docs/dax_implementation.md) | Calculated tables, measures and calculation logic |
| [Statistical Analysis](docs/statistical_analysis.md) | Pearson correlation methodology and Python validation |
| [Dashboard Guide](docs/dashboard_guide.md) | Dashboard functionality, visuals and interactions |

## Power BI Report

The complete Power BI report is available for download:

[Download Power BI Report (.pbix)](https://github.com/martyna-raczkiewicz/French-Real-Estate-Market-Analysis/releases/tag/v1.0.0)
