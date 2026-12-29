# Project Overview

## 1. Project Background

The **French Real Estate Market Analysis** project is an interactive analytical solution developed in Microsoft Power BI to explore the residential property market in metropolitan France between 2021 and 2025.

The project combines property transaction records with data from multiple official French sources to examine regional housing market differences and explore relationships between property prices and selected socioeconomic, demographic and healthcare indicators.

The analytical solution brings together data preparation, data modelling, interactive reporting and statistical analysis. It also includes an independent validation workflow in which Pearson correlation results calculated in Power BI are verified using Python.

## 2. Project Objectives

The main objective is to analyse the French residential property market and explore relationships between housing market characteristics and selected socioeconomic and demographic factors.

The project focuses on three main analytical areas.

### 2.1. Real Estate Market Analysis

- Analyse residential property transactions between 2021 and 2025.
- Examine changes in median property prices per square metre over time.
- Compare market activity and transaction volumes across different years.
- Explore differences between houses and apartments.
- Investigate regional variations in property prices and property characteristics.

### 2.2. Socioeconomic Analysis

- Compare department capitals using selected socioeconomic and healthcare indicators.
- Examine relationships between property prices and indicators such as median living standard, poverty rate and unemployment rate.
- Analyse the availability of selected healthcare professionals relative to population size.
- Investigate linear relationships between selected indicators using Pearson's correlation coefficient.
- Compare department capitals through dynamic rankings based on selected indicators.

### 2.3. Property Affordability and Location Analysis

- Explore residential properties within a user-defined budget range.
- Examine the relationship between property prices and available property areas.
- Analyse transaction distribution according to distance from department capitals.
- Compare commune-level property prices with departmental benchmarks.
- Investigate differences in property characteristics depending on geographical proximity to department capitals.

## 3. Project Scope

### 3.1. Geographic Scope

The analysis covers metropolitan France, excluding Corsica and overseas territories.

The geographical analysis operates at different administrative levels, including communes, departments, regions and department capitals.

### 3.2. Real Estate Transaction Scope

- **Transaction period:** 2021-2025.
- **Property types:** Houses and apartments.
- **Transaction types:** Sales (Vente) and off-plan sales (VEFA).

### 3.3. Analytical Scope

The project combines the following analytical dimensions:

- Residential property prices and transaction activity.
- Geographic and regional differences.
- Housing affordability indicators.
- Socioeconomic conditions.
- Demographic characteristics.
- Selected healthcare workforce indicators.
- Statistical relationships between selected variables.

The project uses datasets with different reference periods. Their sources, definitions and reference years are described in [Data Sources](data_sources.md).

## 4. Analytical Approach

The project combines three complementary analytical approaches.

### 4.1. Exploratory Data Analysis (EDA)

Exploratory analysis is used to identify patterns, variations and relationships within the collected datasets.

It focuses on:

- Examining property price distributions and changes over time.
- Comparing geographical areas.
- Identifying differences in transaction activity.
- Exploring relationships between real estate and socioeconomic indicators.
- Investigating regional variations in selected healthcare and demographic indicators.

### 4.2. Business Intelligence (BI)

The Business Intelligence component transforms data from multiple sources into an integrated analytical solution.

It involves preparing and integrating datasets, developing an analytical data model, implementing DAX calculations and creating interactive dashboards.

The detailed data preparation workflow is described in [Data Preparation](data_preparation.md). The model architecture and relationships are covered in [Data Model](data_model.md), while the measures and calculation logic are documented in [DAX Implementation](dax_implementation.md).

### 4.3. Statistical Analysis

Statistical analysis is used to investigate linear relationships between selected real estate, socioeconomic and healthcare indicators.

The DEPARTMENT CAPITALS dashboard includes an interactive Pearson correlation analysis. Users can independently select two variables and explore their relationship through a scatter plot and a dynamically calculated correlation coefficient.

The project also includes a supplementary validation workflow. Additional DAX calculations generate **15 unique pairs of six selected indicators**, which are exported from Power BI and independently recalculated in Python.

The validation compares Pearson correlation coefficients, the number of valid observations and statistical significance. Depending on the selected indicator pair, calculations use either 91 or 94 department capitals because three capitals have no corresponding DVF transaction data.

The methodology, implementation and validation results are described in [Statistical Analysis](statistical_analysis.md).

## 5. Report Structure

The Power BI report consists of three main interactive dashboards, each addressing a different aspect of the French residential property market.

### 5.1. OVERVIEW

Presents key aspects of the French residential property market, including transaction activity, median prices, property characteristics and historical trends between 2021 and 2025.

### 5.2. DEPARTMENT CAPITALS

Compares French department capitals in terms of housing affordability, property prices and selected socioeconomic and healthcare indicators. It also includes dynamic indicator rankings and interactive Pearson correlation analysis.

### 5.3. PROPERTY MARKET INSIGHTS

Explores the residential property market from the perspective of property budgets and geographical location. It focuses on properties available within a user-defined budget, transaction distribution by distance from department capitals and commune-level price comparisons.

A detailed description of dashboard visuals, filters and interactions is available in [Dashboard Guide](dashboard_guide.md).

## 6. Methodological Considerations

Several aspects should be considered when interpreting the analytical results:

- **Median Living Standard:** Represents median annual disposable income per consumption unit and should not be interpreted as an individual salary.
- **Health Score:** Represents the number of selected healthcare professionals per 1,000 inhabitants. It is an indicator of healthcare workforce availability, not a comprehensive measure of healthcare quality.
- **Housing Affordability:** The 50 m² affordability indicator is a simplified comparative measure and does not represent the actual time required to save for a property purchase.
- **Pearson Correlation:** Measures linear association between variables and does not establish causal relationships.

Further methodological details and calculation-specific limitations are described in the relevant technical documentation.