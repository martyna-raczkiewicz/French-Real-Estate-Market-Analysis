# Dashboard Guide

## 1. Report Navigation and Common Interface

The Power BI report contains three interactive dashboards. Each page uses the same left-hand navigation panel, providing consistent access to report navigation and page-specific filters.

### 1.1. Navigation Menu

The navigation menu allows users to move between the report pages:

- **01 OVERVIEW** - general view of the French residential property market.
- **02 DEPARTMENT CAPITALS** - comparison of department capitals based on housing affordability, selected socio-economic and healthcare indicators, rankings and interactive Pearson correlation analysis.
- **03 PROPERTY MARKET INSIGHTS** - property-market exploration based on budget, geographical distance and commune-level comparisons.

The active page is highlighted in the navigation panel.

### 1.2. Filters and Clear Filters

The left-hand panel contains filters relevant to the selected dashboard. The available filters differ between pages and are described in the corresponding dashboard sections.

The **Clear Filters** button resets the user-applied selections on the current page and returns the dashboard to its default filter state.

---

## 2. OVERVIEW

![Overview dashboard](../images/overview.png)

### 2.1. Purpose

The OVERVIEW dashboard presents the French residential property market at a glance. It brings together headline market indicators, price developments, transaction activity and selected property characteristics for the 2021-2025 period.

The page is intended for an initial exploration of the market: users can review overall trends and then narrow the results by geography or urbanisation category.

### 2.2. Key Performance Indicators

Four KPI cards appear at the top of the dashboard:

| KPI | Description |
|---|---|
| **Total Transactions** | Number of retained property records in the dataset. |
| **Median Price/m²** | Median residential property price per square metre. |
| **Median Area** | Median property area, expressed in square metres. |
| **Price Growth 2021-2025** | Percentage change in the median property price per square metre between 2021 and 2025. |

All KPI cards and other dashboard visualisations respond to the applicable page filters and to selections made in other visuals, according to the interaction settings described in Section 2.5.

### 2.3. Dashboard Visualisations

#### 2.3.1. Historical Property Price Trends

A line chart shows the annual median property price per square metre from 2021 to 2025. The **Annual Price Change** table next to it presents the year-over-year percentage change.

Directional indicators in the table make annual increases and decreases easier to identify. Together, the chart and table show both the longer-term price trajectory and changes between consecutive years.

#### 2.3.2. Transaction Distribution by Property Type

A doughnut chart displays the share of retained property records represented by the two property categories:

- House
- Apartment

It provides a view of the composition of the dataset by property type.

#### 2.3.3. Prices and Transactions by Number of Rooms

A combination chart compares the number of property records and median property price per square metre across room-count categories.

- Columns represent the number of property records.
- The line represents the median property price per square metre.

This makes it possible to compare market activity and prices across properties with different numbers of rooms.

#### 2.3.4. Transaction Activity Over Time

A line chart displays the number of property records for each year from 2021 to 2025. A dashed trend line provides a visual indication of the overall direction of transaction activity during the period.

### 2.4. Dashboard Filters

The OVERVIEW page provides two filters in the left-hand panel:

| Filter | Function |
|---|---|
| **Region** | Restricts the analysis to a selected French region. |
| **Urbanisation** | Filters the results by urbanisation category: Peri-Urban, Rural, Towns and Urban. The **Select all** option includes all available categories. |

The filters apply to the dashboard indicators and visualisations, allowing users to examine different geographical and settlement contexts.

### 2.5. Interactions Between Visualisations

Visuals on this page use cross-filtering. Selecting a data point, category or year filters the visuals configured to respond to that selection. The interaction settings are not identical for every visual.

| Source visualisation | Visualisations not affected by the selection |
|---|---|
| **Historical Property Price Trends** | Price Growth 2021-2025 KPI, Annual Price Change table and Transaction Activity Over Time chart |
| **Annual Price Change** | Price Growth 2021-2025 KPI, Historical Property Price Trends chart and Transaction Activity Over Time chart |
| **Transaction Distribution by Property Type** | None - all other visualisations are filtered |
| **Prices and Transactions by Number of Rooms** | None - all other visualisations are filtered |
| **Transaction Activity Over Time** | Price Growth 2021-2025 KPI, Annual Price Change table and Historical Property Price Trends chart |

The active interactions use filtering rather than highlighting. A selected item therefore restricts the affected visuals to the corresponding data, while unaffected visuals retain their existing context.

---

## 3. DEPARTMENT CAPITALS

![Department Capitals dashboard](../images/department_capitals.png)

### 3.1. Purpose

The DEPARTMENT CAPITALS dashboard is designed to compare French department capitals through three complementary perspectives:

- housing affordability;
- rankings based on selected indicators;
- relationships between selected real estate, socio-economic and healthcare indicators.

The page-level filter restricts the analysis to department capitals. Users can further narrow the comparison using the Region slicer.

### 3.2. Dashboard Visualisations

#### 3.2.1. Housing Affordability

The **Housing Affordability** section compares the median living standard with the median property price for a hypothetical 50 m² property.

It contains two visual elements:

- **Selected area median** - displays the median number of years of median living standard needed to purchase a 50 m² property across the department capitals included in the current selection.
- **Department capital comparison** - a horizontal bar chart comparing department capitals using the same affordability indicator. Capitals are sorted in descending order, from the highest to the lowest value.

The calculation logic for this indicator is documented in [DAX Implementation](dax_implementation.md).

#### 3.2.2. Best 3 / Worst 3 Ranking

The ranking visual identifies the three highest- or lowest-ranked department capitals according to a user-selected indicator.

Two slicers control the ranking:

**Ranking Direction**

- **Best** - ranks capitals with the most favourable values for the selected indicator.
- **Worst** - ranks capitals with the least favourable values for the selected indicator.

**Indicator Selection**

Users can select one of seven indicators:

- Health Score
- Median Living Standard
- Median Property Price/m²
- Poverty Rate
- Transactions 2023
- Unemployment Rate
- Years of Income to Buy 50m²

The preferred direction depends on the meaning of each indicator:

| Indicator | Preferred direction |
|---|---|
| Health Score | Higher values |
| Median Living Standard | Higher values |
| Median Property Price/m² | Lower values |
| Poverty Rate | Lower values |
| Transactions 2023 | Higher values |
| Unemployment Rate | Lower values |
| Years of Income to Buy 50m² | Lower values |

The table displays the department, its capital and the selected indicator value. Capitals with tied values receive the same rank; as a result, more than three rows may be displayed.

#### 3.2.3. Quality of Life and Correlation Analysis

This section allows users to explore the relationship between two selected indicators across department capitals.

**Variable Selection**

The X and Y variables are selected independently. Both slicers contain the following six indicators:

- Health Score
- Median Living Standard
- Median Property Price/m²
- Poverty Rate
- Transactions 2023
- Unemployment Rate

**Correlation Result**

The Pearson Correlation value updates when either selected indicator changes. A text label provides a description of the strength and direction of the calculated relationship.

**Scatter Plot**

The scatter plot presents the selected pair of indicators:

- each point represents a department capital;
- the horizontal axis represents the selected X variable;
- the vertical axis represents the selected Y variable;
- a trend line illustrates the direction of the linear relationship.

The visual helps users identify patterns and possible linear associations between the selected indicators.

The statistical method, interpretation thresholds, analytical scope and validation process are documented in [Statistical Analysis](statistical_analysis.md).

#### 3.2.4. Department Capitals Comparison Table

The comparison table brings together the main characteristics of each department capital.

| Column | Description |
|---|---|
| **Region** | Administrative region. |
| **Department** | Department name. |
| **Capital** | Department capital city. |
| **Median Price/m² (2021-2025)** | Median residential property price per square metre over the analysed period. |
| **Health Score** | Indicator of the availability of selected healthcare professionals. |
| **Living Standard** | Median living standard indicator. |
| **Poverty Rate** | Percentage of the population below the poverty threshold. |
| **Unemployment Rate** | Unemployment rate. |

**Conditional Formatting**

Coloured indicators compare each capital with median benchmarks calculated across the analysed department capitals.

- Green indicates a more favourable value than the benchmark.
- Red indicates a less favourable value than the benchmark.

The direction considered favourable depends on the indicator. Higher values are preferred for Health Score and Living Standard, while lower values are preferred for property prices, Poverty Rate and Unemployment Rate.

The reference values were prepared using the supporting Power Query query [`Capital_Benchmarks`](data_preparation.md#capital_benchmarks). They were manually transferred into the dashboard's conditional-formatting settings; the dashboard does not retrieve them dynamically from the query. The query is not loaded as a separate table in the final data model.

### 3.3. Dashboard Filters

The DEPARTMENT CAPITALS page provides a **Region** slicer in the left-hand panel. Selecting a region filters the dashboard to display data for department capitals located within the selected region.

A separate page-level filter, `is_department_capital = TRUE`, ensures that the page includes department capitals only. This is a report-level setting rather than a user-facing slicer.

### 3.4. Interactions Between Visualisations

Selecting a data point or row can filter other visuals according to the configured interaction settings.

| Source visualisation | Visualisations affected by filtering |
|---|---|
| **Housing Affordability** | Department Capitals Comparison Table |
| **Best 3 / Worst 3 Ranking** | Housing Affordability, Scatter Plot and Department Capitals Comparison Table |
| **Quality of Life and Correlation Analysis** | Housing Affordability, Scatter Plot and Department Capitals Comparison Table |
| **Department Capitals Comparison Table** | Housing Affordability |

Other interactions are disabled. Active interactions use filtering rather than highlighting: affected visuals display only the data corresponding to the selected item, while unaffected visuals retain their existing context.

---

## 4. PROPERTY MARKET INSIGHTS

![Property Market Insights dashboard](../images/property_market_insights.png)

### 4.1. Purpose

The PROPERTY MARKET INSIGHTS dashboard explores the residential property market from the perspective of budget and geographical location.

It combines three areas of analysis:

- properties available within a user-defined budget;
- distribution of property records and property size by distance from department capitals;
- commune-level property prices compared with departmental median prices.

All dashboard visualisations respond to the selected budget, allowing users to explore the property market within their chosen price range.

The dashboard covers the 2021-2025 period.

### 4.2. Key Performance Indicators

Two KPI cards summarise the property records included in the selected budget:

| KPI | Description |
|---|---|
| **Transactions in Budget** | Number of property records within the selected budget. |
| **Median Property Area** | Median property area, in square metres, for records within the selected budget. |

Both KPIs also respond to other applicable dashboard filters.

### 4.3. Dashboard Visualisations

#### 4.3.1. Set Your Budget

The **Set Your Budget** range slicer allows users to specify the minimum and maximum property price.

#### 4.3.2. Where Do People Buy?

A treemap shows the share of property records in six distance categories:

- Capital
- 0-5 km
- 5-10 km
- 10-20 km
- 20-30 km
- Outside 30 km

Each segment represents the proportion of property records assigned to the corresponding distance category. The treemap helps identify where transaction activity is concentrated in relation to department capitals.

#### 4.3.3. How Much Space Do They Get?

A horizontal bar chart compares the median property area across the same six distance categories. It allows users to examine how typical property size varies with geographical distance from department capitals.

#### 4.3.4. Commune Price Benchmark

The **Commune Price Benchmark** table provides a commune-level comparison of property prices, historical price trends, property areas and property record counts.

| Column | Description |
|---|---|
| **Region** | Administrative region. |
| **Department** | Department name. |
| **Commune** | Commune name. |
| **Median Price/m²** | Median residential property price per square metre. |
| **Price Trend 2021-2025** | Small line chart showing the historical development of median property prices between 2021 and 2025. |
| **vs Dept Median** | Percentage difference between the commune's median price and the corresponding departmental median. |
| **Median Area (m²)** | Median property area in the commune. |
| **Transactions** | Number of property records for the commune. |

**Conditional Formatting**

The `vs Dept Median` column uses background colours to indicate how the commune compares with its department:

- **Green** - the commune's median price is below the departmental median.
- **Red** - the commune's median price is equal to or above the departmental median.

An orange warning icon appears in the `Transactions` column when fewer than 10 property records are available for a commune. It highlights results based on a limited number of observations, which should be interpreted with caution.

### 4.4. Dashboard Filters

The PROPERTY MARKET INSIGHTS page provides three filters in the left-hand navigation panel:

| Filter | Function |
|---|---|
| **Region** | Restricts the analysis to a selected French region. |
| **Department** | Selects a department within the chosen geographical context. |
| **Property Type** | Filters the analysis to Apartment or House records. |

These filters can be combined with the **Set Your Budget** range slicer to narrow the analysis to a specific geographical area, property category and budget.

### 4.5. Interactions Between Visualisations

Selecting a category or data point filters the visuals configured to respond to that selection.

| Source visualisation | Visualisations affected by filtering |
|---|---|
| **Set Your Budget** | All dashboard KPIs and visualisations, including the Commune Price Benchmark table |
| **Where Do People Buy?** | Both KPIs, How Much Space Do They Get? and Commune Price Benchmark |
| **How Much Space Do They Get?** | Both KPIs and Commune Price Benchmark |
| **Commune Price Benchmark** | Both KPI cards |
