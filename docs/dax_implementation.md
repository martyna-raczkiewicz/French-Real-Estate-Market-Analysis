# DAX Implementation

## 1. Purpose and Scope

This document describes the DAX calculations used in the French Real Estate Market Analysis project. It covers calculated tables, the organisation and purpose of measures, selected DAX implementations and dependencies between calculations.

The documentation is organised into three main parts:

- **Calculated Tables:** an overview of the supporting tables created in DAX, explaining their purpose, construction and role in the report.
- **DAX Measures:** an overview of all **30 measures**, grouped according to their display folders in the `_Measures` table. Each measure is described by its purpose and role in the report.
- **DAX Implementation:** full DAX expressions and explanations for five selected measures that demonstrate the main analytical logic used in the report.

The full implementation of the interactive Pearson Correlation measure, along with additional DAX calculations developed specifically for independent correlation validation, is documented in [Statistical Analysis](statistical_analysis.md).

## 2. Calculated Tables

Several calculated tables support date analysis, dynamic selections and interactive calculations. Some are disconnected from the main data model and act as parameter tables for slicers.

### 2.1. `Dim_Date`

**Purpose:** Provides a dedicated date dimension for time-based analysis.

**Construction:** Created in DAX using `CALENDAR`, based on the minimum and maximum transaction dates in `Fact_Transactions`.

The table includes:

- `Date`
- `Year`
- `Quarter`
- `Month Number`
- `Month Name`

`Month Name` is sorted by `Month Number` to ensure chronological ordering in visuals.

**Usage:** Supports year-based filtering, time comparisons and calculations such as year-over-year price changes. The table’s role and relationship with the fact table are described in [Data Model](data_model.md).

### 2.2. `Correlation X` and `Correlation Y`

**Purpose:** Provide independent selections for the two variables used in the Pearson correlation analysis.

Both tables contain the six indicators defined for the Pearson analysis.

**Construction:** Created as disconnected tables using `DATATABLE`.

**Usage:** Each table drives a separate slicer. The selected indicators are evaluated by the `Selected X` and `Selected Y` measures. The tables are intentionally disconnected from the main model because their selections are interpreted by DAX measures rather than through model relationships.

### 2.3. `Correlation Pairs`

**Purpose:** Supplies the indicator pairs used by the independent Pearson validation workflow.

**Construction and usage:** This calculated table is used exclusively to prepare Power BI correlation results for export and comparison with the Python calculations. It does not support report visuals or interactive dashboard functionality.

The complete DAX expression, explanation of `CROSSJOIN` and `FILTER`, and the generation of all 15 unique pairs are documented in [Statistical Analysis](statistical_analysis.md).

### 2.4. `Top3 Indicator`

**Purpose:** Provides a list of indicators that can be used to rank department capitals.

Available indicators:

- Health Score
- Median Living Standard
- Median Property Price/m²
- Poverty Rate
- Unemployment Rate
- Years of Income to Buy 50m²
- Transactions 2023

**Construction:** Created as a disconnected table using `DATATABLE`.

**Usage:** Drives the indicator selection for the dynamic ranking visual.

### 2.5. `Top3 Ranking`

**Purpose:** Allows the user to choose the ranking direction.

Available options:

- Best
- Worst

**Construction:** Created as a disconnected selection table.

**Usage:** Determines whether the ranking should prioritise higher or lower values, depending on the selected indicator.

### 2.6. `Price Range`

**Purpose:** Provides a selectable budget range for property analysis.

**Construction:** Generated using `GENERATESERIES`, with values from €50,000 to €1,000,000 in increments of €1,000.

**Usage:** Supplies the minimum and maximum values selected by the user. These values are used by measures that calculate the number of properties and median property area within the selected budget range.

## 3. DAX Measures

All **30 measures** are organised in the `_Measures` table, which is used to group measures into display folders. It does not represent a separate fact or dimension table in the analytical model.

### 3.1. Measure Organisation

Measures are organised into seven display folders according to their analytical purpose.

| Display folder | Description |
|---|---|
| `Correlation Validation` | Contains two supporting measures required to export Pearson correlation results for independent validation in Python. |
| `Income & Quality of Life` | Includes measures for evaluating housing affordability, living standards and quality-of-life indicators. |
| `Indicator Ranking` | Supports dynamic ranking of department capitals based on user-selected indicators. |
| `Main Measures` | Provides core indicators for analysing the property market, including median prices, property areas and transaction counts. |
| `Pearson Correlation` | Enables dynamic selection of two variables and calculation of their Pearson correlation coefficient. |
| `Price Trends` | Tracks historical changes in median property prices and year-over-year trends. |
| `Property Market` | Supports comparisons between commune-level and department-level prices, as well as budget-based property analysis. |

The following sections follow the display-folder structure used in Power BI.

### 3.2. Correlation Validation

The following two measures are included in the 30-measure inventory. They are supporting calculations used only to prepare Power BI results for independent validation in Python. They are not used by report visuals or interactive dashboard functionality.

| Measure | Purpose |
|---|---|
| `N - Valid Observations` | Counts department capitals with non-blank values for both indicators in a given pair. |
| `Pearson Correlation - Validation` | Calculates the Pearson coefficient for each pair generated by `Correlation Pairs`. |

Their full DAX expressions, calculation steps and validation workflow are documented in [Statistical Analysis](statistical_analysis.md) and are intentionally not repeated here.

### 3.3. Income & Quality of Life

| Measure | Description | Key DAX functions |
|---|---|---|
| `Health Score` | Returns the Health Score for the current department capital. | `SELECTEDVALUE` |
| `Median Living Standard` | Returns the median living standard indicator for the current department capital. | `SELECTEDVALUE` |
| `Median Years of Income` | Calculates the median affordability ratio across department capitals. | `MEDIANX`, `VALUES` |
| `Poverty Rate` | Returns the poverty rate for the current department capital. | `SELECTEDVALUE` |
| `Unemployment Rate` | Returns the unemployment rate for the current department capital. | `SELECTEDVALUE` |
| `Years of Income to Buy 50m2` | Estimates how many annual equivalents of the median living standard correspond to the median price of a 50 m² property. | `DIVIDE` |

**Interpretation note:** `Years of Income to Buy 50m2` is a simplified price-to-income ratio. It does not represent the actual number of years required to save for a property purchase.

### 3.4. Indicator Ranking

| Measure | Description | Key DAX functions |
|---|---|---|
| `Top3 Rank` | Assigns a ranking position to each department capital. | `FILTER`, `ALLSELECTED`, `RANKX` |
| `Top3 Ranking Score` | Prepares the selected indicator value for ranking. | `SELECTEDVALUE`, `SWITCH`, `ISBLANK`, `IF` |
| `Top3 Selected Value` | Returns the numerical value of the indicator selected in the `Top3 Indicator` slicer. | `SWITCH`, `SELECTEDVALUE` |
| `Top3 Selected Value Formatted` | Formats the selected indicator for display using the appropriate unit, such as euros, percentages or years. | `SELECTEDVALUE`, `FORMAT`, `SWITCH` |
| `Top3 Value Label` | Generates a dynamic label from the selected ranking direction and indicator. | `SELECTEDVALUE`, `&` |

**Ranking note:** The ranking visual uses the separate filter `Top3 Rank <= 3` to display the top three positions. Because `RANKX` uses dense ranking, tied values can result in more than three rows being displayed.

### 3.5. Main Measures

| Measure | Description | Key DAX functions |
|---|---|---|
| `Median Price per m2` | Calculates the median property price per square metre in the current filter context. | `MEDIAN` |
| `Median Property Area` | Calculates the median property area in square metres. | `MEDIAN` |
| `Total Transactions` | Counts retained transaction records in `Fact_Transactions`. | `COUNTROWS` |
| `Transactions 2023` | Counts retained transaction records for 2023. | `CALCULATE`, `COUNTROWS`; filters `Dim_Date[Year] = 2023` |

### 3.6. Pearson Correlation

| Measure | Description | Key DAX functions |
|---|---|---|
| `Correlation Chart Title` | Generates a dynamic title from the selected X and Y indicator names. | `SELECTEDVALUE`, `&` |
| `Pearson Correlation` | Calculates the Pearson correlation coefficient between the two selected indicators. | `FILTER`, `VALUES`, `AVERAGEX`, `SUMX`, `SQRT`, `DIVIDE` |
| `Pearson Correlation Strength` | Converts the coefficient into a descriptive category for strength and direction. | `IF`, `ISBLANK`, `SWITCH`, `ABS` |
| `Selected X` | Returns the measure corresponding to the indicator selected in the `Correlation X` slicer. | `SELECTEDVALUE`, `SWITCH` |
| `Selected Y` | Returns the measure corresponding to the indicator selected in the `Correlation Y` slicer. | `SELECTEDVALUE`, `SWITCH` |

### 3.7. Price Trends

| Measure | Description | Key DAX functions |
|---|---|---|
| `Price Change YoY %` | Calculates the percentage change in median property price per square metre compared with the previous year. | `CALCULATE`, `DATEADD`, `DIVIDE` |
| `Price Growth 2021-2025` | Calculates the percentage change in median property price per square metre between 2021 and 2025. | `CALCULATE`, `ALL`, `DIVIDE`; uses `[Median Price per m2]` |

The interaction of `Price Growth 2021-2025` with other report visuals is controlled separately in the report.

### 3.8. Property Market

| Measure | Description | Key DAX functions |
|---|---|---|
| `Commune vs Department %` | Calculates the percentage difference between the commune median price per square metre and its department benchmark. | `DIVIDE` |
| `Department Median Price per m2` | Returns the median property price per square metre for the current department. | `CALCULATE`, `ALLEXCEPT` |
| `Median Area - Price Range` | Calculates the median property area for properties within the selected price range. | `CALCULATE`, `MEDIAN`, `FILTER` |
| `Selected Max Price` | Returns the maximum price selected in the `Price Range` table. | `MAX` |
| `Selected Min Price` | Returns the minimum price selected in the `Price Range` table. | `MIN` |
| `Transactions in Price Range` | Counts transaction records whose prices fall within the selected budget range. | `CALCULATE`, `COUNTROWS`, `FILTER`, `ALL` |

## 4. DAX Calculations

This section presents the full DAX expressions for five selected non-Pearson measures that demonstrate the main calculation logic used in the report.

Supporting measures are described in Section 3 and are not repeated here.

The additional DAX calculations developed for Pearson correlation validation, including the `Correlation Pairs` calculated table and the measures stored in the `Correlation Validation` display folder, are documented in [Statistical Analysis](statistical_analysis.md).

### 4.1. `Median Years of Income`

```dax
Median Years of Income =
MEDIANX(
    VALUES(Dim_Commune[capital]),
    [Years of Income to Buy 50m2]
)
```

**Key logic:**

1. `VALUES` returns the distinct capital names in the current context.
2. `MEDIANX` iterates over those capitals, evaluates the affordability measure for each one and calculates the median of the resulting values.

`Years of Income to Buy 50m2` returns the affordability value for the current capital context. `Median Years of Income` calculates this value separately for each capital in the current selection and then returns the median of those values.

### 4.2. `Top3 Ranking Score`

```dax
Top3 Ranking Score =
VAR Indicator =
    SELECTEDVALUE('Top3 Indicator'[Indicator])
VAR SelectedValue =
    [Top3 Selected Value]
VAR Ranking =
    SELECTEDVALUE('Top3 Ranking'[Ranking])
VAR Score =
    SWITCH(
        Indicator,
        "Health Score", SelectedValue,
        "Median Living Standard", SelectedValue,
        "Median Property Price/m²", -SelectedValue,
        "Poverty Rate", -SelectedValue,
        "Unemployment Rate", -SelectedValue,
        "Years of Income to Buy 50m²", -SelectedValue,
        "Transactions 2023", SelectedValue
    )
RETURN
IF(
    ISBLANK(SelectedValue),
    IF(
        Ranking = "Best",
        -1E30,
        1E30
    ),
    Score
)
```

**Key logic:**

The measure reverses the sign of indicators for which lower values are considered better:

- **Higher values preferred:** Health Score, Median Living Standard and Transactions 2023.
- **Lower values preferred:** Median Property Price/m², Poverty Rate, Unemployment Rate and Years of Income to Buy 50m².

This standardisation allows the ranking measure to use a consistent comparison approach.

**Handling missing values:** The measure checks whether the selected indicator value is blank. If so, it assigns a placeholder score based on the selected ranking direction:

- **Best:** a large negative value (`-1E30`).
- **Worst:** a large positive value (`1E30`).

This places missing values outside the meaningful ranking results rather than treating them as valid indicator values.

### 4.3. `Top3 Rank`

```dax
Top3 Rank =
VAR Ranking =
    SELECTEDVALUE('Top3 Ranking'[Ranking])
VAR Capitals =
    FILTER(
        ALLSELECTED(Dim_Commune),
        Dim_Commune[is_department_capital]
    )
RETURN
IF(
    Ranking = "Best",
    RANKX(
        Capitals,
        [Top3 Ranking Score],
        ,
        DESC,
        DENSE
    ),
    RANKX(
        Capitals,
        [Top3 Ranking Score],
        ,
        ASC,
        DENSE
    )
)
```

**Key logic:**

1. `Ranking` retrieves the selected direction: Best or Worst.
2. `Capitals` creates the comparison set from the selected department-capital records.
3. `RANKX` evaluates the ranking score for each capital.
4. `DESC` is used for Best, while `ASC` is used for Worst.
5. `DENSE` ensures that tied values receive the same rank without leaving gaps in subsequent positions.

### 4.4. `Price Change YoY %`

```dax
Price Change YoY % =
VAR CurrentPrice =
    [Median Price per m2]
VAR PreviousYearPrice =
    CALCULATE(
        [Median Price per m2],
        DATEADD(
            'Dim_Date'[Date],
            -1,
            YEAR
        )
    )
RETURN
    DIVIDE(
        CurrentPrice - PreviousYearPrice,
        PreviousYearPrice
    )
```

**Key logic:**

1. `CurrentPrice` retrieves the median price per square metre in the current filter context.
2. `PreviousYearPrice` recalculates the same measure for the corresponding period one year earlier using `DATEADD`.
3. `DIVIDE` calculates the relative difference between the two values.

### 4.5. `Transactions in Price Range`

```dax
Transactions in Price Range =
VAR MinPrice = [Selected Min Price]
VAR MaxPrice = [Selected Max Price]
RETURN
CALCULATE(
    COUNTROWS(Fact_Transactions),
    FILTER(
        ALL(Fact_Transactions[property_price]),
        Fact_Transactions[property_price] >= MinPrice
            && Fact_Transactions[property_price] <= MaxPrice
    )
)
```

**Key logic:**

1. Retrieves the selected minimum and maximum prices.
2. `ALL(Fact_Transactions[property_price])` removes the existing filter on property price.
3. `FILTER` keeps records whose prices fall within the selected range.
4. `CALCULATE` evaluates the row count using the resulting filter context.

Other relevant filters, such as commune and date selections, remain applicable.

## 5. Measure Dependencies

The following table summarises the dependencies between the main report measures.

| Measure | Depends on |
|---|---|
| `Price Change YoY %` | `Median Price per m2`, `Dim_Date` |
| `Price Growth 2021-2025` | `Median Price per m2`, `Dim_Date` |
| `Department Median Price per m2` | `Median Price per m2`, department context |
| `Commune vs Department %` | `Median Price per m2`, `Department Median Price per m2` |
| `Selected Min Price` | `Price Range` |
| `Selected Max Price` | `Price Range` |
| `Transactions in Price Range` | `Selected Min Price`, `Selected Max Price` |
| `Median Area - Price Range` | Selected price boundaries |
| `Years of Income to Buy 50m2` | `Median Price per m2`, `Median Living Standard` |
| `Median Years of Income` | `Years of Income to Buy 50m2`, department-capital context |
| `Correlation Chart Title` | `Correlation X`, `Correlation Y` |
| `Selected X` | `Correlation X`, corresponding indicator measure |
| `Selected Y` | `Correlation Y`, corresponding indicator measure |
| `Pearson Correlation` | `Selected X`, `Selected Y` |
| `Pearson Correlation Strength` | `Pearson Correlation` |
| `Top3 Selected Value` | `Top3 Indicator`, selected indicator measure |
| `Top3 Ranking Score` | `Top3 Selected Value`, `Top3 Indicator`, `Top3 Ranking` |
| `Top3 Rank` | `Top3 Ranking Score`, `Top3 Ranking` |
| `Top3 Selected Value Formatted` | `Top3 Selected Value`, `Top3 Indicator` |
| `Top3 Value Label` | `Top3 Indicator`, `Top3 Ranking` |

The `Correlation Pairs` table and the validation measures are excluded from this summary because they support independent statistical validation rather than the report's main measure calculations.

## 6. Technical and Interpretation Notes

- **Filter context:** Measures respond to the active report filters and selections. Their results can change when users select different years, communes, departments or other filter values.
- **Transaction counts:** `Total Transactions` and `Transactions in Price Range` count retained rows in `Fact_Transactions`, not verified unique transfers.