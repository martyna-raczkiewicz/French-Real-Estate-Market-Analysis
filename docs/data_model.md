# Data Model

## 1. Model Architecture

The Power BI data model follows a **Star Schema**, with `Fact_Transactions` at its centre and two dimension tables: `Dim_Date` and `Dim_Commune`.

This structure separates transactional data from descriptive attributes, allowing property transactions to be analysed consistently over time and across different geographical and socioeconomic characteristics.

The model also includes disconnected DAX tables used for interactive report functionality, dynamic calculations and supplementary statistical validation. These tables do not participate in the central star-schema relationships.

![Power BI Data Model](../images/data_model.png)

## 2. Core Tables

### 2.1. Fact_Transactions - Fact Table

`Fact_Transactions` is the central fact table. It stores property-level transaction records, including property prices, property areas and prices per square metre.

**Grain:** One row represents one retained property record. A single transfer may contain multiple property records; therefore, `transaction_id` is not unique at row level.

The table contains the following groups of attributes:

- **Geographical identifiers:** `code_commune`, `code_commune_final`, `CODGEO_2023`.
- **Property and transaction values:** `property_price`, `property_area_m2`, `price_per_m2`.
- **Property characteristics:** `property_type`, `rooms`, `room_groups`, `Room Groups Sort`.
- **Transaction information:** `transaction_date`, `transaction_id`.

The table is connected to:

- `Dim_Date` through `transaction_date`.
- `Dim_Commune` through `code_commune_final`.

### 2.2. Dim_Date - Date Dimension

`Dim_Date` is the calendar dimension used for time-based analysis. It contains the date and calendar attributes required to analyse transactions by year, quarter and month.

The table is created in DAX using the minimum and maximum dates in `Fact_Transactions[transaction_date]`.

It includes:

- `Date`
- `Year`
- `Quarter`
- `Month Number`
- `Month Name`

Month names are displayed in English (en-US) and sorted by `Month Number` to maintain chronological order.

### 2.3. Dim_Commune - Geographic Dimension

`Dim_Commune` contains one record per commune and provides the geographical context for analysing the French property market.

The table combines geographical, administrative, demographic and socioeconomic attributes.

Its main attributes include:

- **Geographical identifiers:** `commune_code`, `commune_name`, `department_code`, `department_name`, `region_name`.
- **Geographical coordinates:** `commune_latitude`, `commune_longitude`.
- **Departmental capital information:** `capital`, `capital_commune_code`, `capital_latitude`, `capital_longitude`, `is_department_capital`.
- **Distance information:** `distance_to_capital_km`, `distance_group`, `distance_group_sort`.
- **Demographic and urbanisation attributes:** `population`, `urbanisation_type`, `urbanisation_group`.
- **Socioeconomic and healthcare indicators:** `median_living_standard_eur`, `poverty_rate`, `unemployment_rate`, `health_score`.

These attributes provide the context for comparing property transactions across communes with different geographical, demographic and socioeconomic characteristics.

## 3. Relationships

The dimension tables are connected to the central fact table through the following keys:

| Dimension table | Dimension key | Fact table | Fact table key | Cardinality |
|---|---|---|---|---|
| `Dim_Date` | `Date` | `Fact_Transactions` | `transaction_date` | One-to-many (1:*) |
| `Dim_Commune` | `commune_code` | `Fact_Transactions` | `code_commune_final` | One-to-many (1:*) |

Both relationships are active and use single-direction filtering from the dimension tables to the fact table.

These relationships allow transaction records to be filtered and analysed by date and by commune-level attributes.

## 4. Disconnected DAX Tables

Several additional DAX tables support interactive report functionality, supplementary calculations and measure organisation. They are disconnected from the main fact and dimension tables and do not participate in the central star-schema relationships.

### 4.1. Interactive and Supporting Tables

| Table | Purpose |
|---|---|
| `Correlation X` | Provides an independent selection of the indicator displayed on the X-axis of the interactive correlation analysis. |
| `Correlation Y` | Provides an independent selection of the indicator displayed on the Y-axis of the interactive correlation analysis. |
| `Top3 Indicator` | Allows users to select the indicator used in the department-capital ranking. |
| `Top3 Ranking` | Allows users to select the ranking direction (Best / Worst). |
| `Price Range` | Allows users to define a budget for property analysis. |

### 4.2. Statistical Validation Table

**Correlation Pairs**

`Correlation Pairs` is a calculated DAX table created exclusively to generate all 15 unique combinations of the six indicators used in the Pearson correlation analysis.

It supports the preparation and export of correlation results from Power BI for subsequent independent validation in Python.

The table is not used by report visuals or interactive dashboard functionality.

### 4.3. Measure Organisation

**_Measures**

`_Measures` is a dedicated table used to organise the report's DAX measures into display folders.

Further details about the DAX tables, their implementation and calculation logic are provided in [DAX Implementation](dax_implementation.md).