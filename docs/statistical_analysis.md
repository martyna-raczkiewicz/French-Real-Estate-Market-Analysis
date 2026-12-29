# Statistical Analysis

## 1. Purpose and Scope

Pearson correlation analysis was incorporated into the French Real Estate Market Analysis project to investigate relationships between selected real estate, socioeconomic and healthcare indicators across 94 French department capitals.

The analysis extends the descriptive insights presented in the dashboards by examining relationships between the six selected indicators, covering living standards, property prices, poverty, unemployment, healthcare availability and transaction volumes.

The objective is to identify and quantify statistical relationships, not to establish causal relationships.

The project includes two complementary components:

- **Interactive analysis in Power BI:** users select two indicators and explore their linear relationship through a scatter plot on the DEPARTMENT CAPITALS dashboard.
- **Independent validation:** Pearson correlation coefficients were calculated in Power BI using DAX for all 15 unique pairs of six indicators. The results were exported to CSV and independently recalculated in Python using SciPy. The two sets of coefficients and valid observation counts were compared to verify consistency. Python was also used to calculate p-values and apply the Holm correction for multiple testing.

## 2. Pearson Correlation Methodology

The Pearson correlation coefficient (`r`) measures the strength and direction of a linear relationship between two quantitative variables.

The coefficient ranges from -1 to +1:

- **Positive correlation:** both variables tend to increase together.
- **Negative correlation:** one variable tends to decrease as the other increases.
- **Correlation close to zero:** little or no linear association.

### 2.1. Pearson Correlation Coefficient

The coefficient is calculated using the following formula:

$$
r =
\frac{
\displaystyle\sum_{i=1}^{n}(x_i-\bar{x})(y_i-\bar{y})
}{
\sqrt{
\displaystyle\sum_{i=1}^{n}(x_i-\bar{x})^2
\cdot
\displaystyle\sum_{i=1}^{n}(y_i-\bar{y})^2
}
}
$$

Where:

- `r` - Pearson correlation coefficient.
- `xᵢ`, `yᵢ` - individual observations of variables X and Y.
- `x̄`, `ȳ` - arithmetic means of variables X and Y.
- `n` - number of valid paired observations.

The coefficient is based on how individual observations differ from the mean values of both variables.

### 2.2. Statistical Significance and P-value

The statistical significance of the Pearson correlation coefficient is assessed using a two-sided hypothesis test.

The test statistic is calculated as:

$$
t = r\sqrt{\frac{n-2}{1-r^2}}
$$

The degrees of freedom, denoted by `df`, are calculated as:

$$
df = n-2
$$

The two-sided p-value is obtained from the Student's t-distribution:

$$
p = 2\left[1-F_{t_{df}}(|t|)\right]
$$

Here, `F` represents the cumulative distribution function of the Student's t-distribution with `df = n - 2` degrees of freedom.

The following hypotheses are tested:

- **Null hypothesis (H₀):** the population Pearson correlation coefficient is zero (`ρ = 0`).
- **Alternative hypothesis (H₁):** the population Pearson correlation coefficient is different from zero (`ρ ≠ 0`).

The following distinction applies: `r` represents the sample Pearson correlation coefficient calculated from the observed data, while `ρ` represents the population Pearson correlation coefficient being tested.

The significance level is set to:

$$
\alpha = 0.05
$$

**Interpretation of the original p-value:**

- **p-value < 0.05:** statistically significant result before multiple-testing correction; reject H₀.
- **p-value ≥ 0.05:** statistically non-significant result before multiple-testing correction; do not reject H₀.

#### Correction for Multiple Testing – Holm Method

The analysis involves 15 pairwise correlation tests. Conducting multiple statistical tests increases the probability of obtaining at least one false-positive result across the family of tests.

To account for this, the Holm correction was applied to all 15 p-values using a significance level of α = 0.05.

The Holm procedure is a step-down method based on sequential Bonferroni adjustments. It:

- Orders the p-values from smallest to largest.
- Adjusts them sequentially according to the number of remaining tests.
- Controls the family-wise error rate at the selected significance level.
- Does not require the individual tests to be independent.

Both original and Holm-adjusted p-values are retained in the final results. Statistical significance after correction is determined using the adjusted p-values.

The correction is implemented in Python using `multipletests()` from the `statsmodels` library. The method is set to `holm`.

### 2.3. Correlation Strength Classification

The following interpretation thresholds were adopted for this project:

| Absolute Pearson r | Interpretation |
|---|---|
| Below 0.20 | Very weak |
| 0.20 to below 0.40 | Weak |
| 0.40 to below 0.60 | Moderate |
| 0.60 to below 0.80 | Strong |
| 0.80 to 1.00 | Very strong |

The thresholds above are used as reference values for interpreting correlation strength in this analysis.

## 3. Variables and Analytical Scope

The analysis includes six indicators:

| Indicator | Role in the analysis |
|---|---|
| Health Score | Selected healthcare professionals per 1,000 inhabitants |
| Median Living Standard | Median annual disposable income per consumption unit |
| Median Property Price/m² | Median residential property price per square metre |
| Poverty Rate | Poverty rate |
| Unemployment Rate | Unemployment rate |
| Transactions 2023 | Number of property transactions in 2023 |

The analysis covers **94 French department capitals**.

The property market and socioeconomic indicators refer to 2023, while Health Score is based on 2025 data. Therefore, the reference periods are largely aligned, with healthcare availability being the main exception.

For detailed information about data sources, indicator definitions and reference periods, see [Data Sources](data_sources.md).

`Years of Income to Buy 50m²` was excluded from the correlation analysis because it is mathematically derived from `Median Property Price/m²` and `Median Living Standard`. Including it alongside its underlying variables could introduce relationships resulting from the construction of the indicator itself.

## 4. Interactive Pearson Analysis in the Dashboard

The DEPARTMENT CAPITALS dashboard allows users to select two indicators independently and investigate their linear relationship using a scatter plot.

The interactive calculation is based on the `Pearson Correlation` measure. It evaluates the selected X and Y indicators across department capitals and calculates the Pearson coefficient using the mathematical definition described in Section 2.1.

```dax
Pearson Correlation =
VAR Capitals =
    FILTER(
        VALUES(Dim_Commune[capital]),
        NOT ISBLANK([Selected X])
            && NOT ISBLANK([Selected Y])
    )

VAR AvgX =
    AVERAGEX(
        Capitals,
        [Selected X]
    )

VAR AvgY =
    AVERAGEX(
        Capitals,
        [Selected Y]
    )

VAR Numerator =
    SUMX(
        Capitals,
        ([Selected X] - AvgX) * ([Selected Y] - AvgY)
    )

VAR Denominator =
    SQRT(
        SUMX(
            Capitals,
            ([Selected X] - AvgX) ^ 2
        )
        *
        SUMX(
            Capitals,
            ([Selected Y] - AvgY) ^ 2
        )
    )

RETURN
    DIVIDE(Numerator, Denominator)
```

The measure performs the following operations:

1. Creates a virtual table of department capitals with non-blank values for both selected indicators.
2. Calculates the arithmetic mean of each selected variable using `AVERAGEX`.
3. Calculates the numerator using `SUMX`.
4. Calculates the denominator from the squared deviations from the respective means.
5. Uses `SQRT` to calculate the square root of the denominator components.
6. Returns the final coefficient using `DIVIDE`.

The `FILTER` condition excludes department capitals for which either selected indicator is blank. Consequently, the coefficient is calculated using only valid paired observations.

The supporting measures `Selected X` and `Selected Y` return the value of the indicator selected in the respective slicer. They provide the X and Y values used by the `Pearson Correlation` measure. Their technical definitions are documented in [DAX Implementation](dax_implementation.md).

## 5. Independent Validation in Power BI (DAX)

The dashboard calculation described in Section 4 is designed for interactive exploration. A separate validation workflow was created to calculate all 15 indicator pairs in a consistent way, export the results and compare them with independent Python calculations.

These supporting DAX calculations do not drive dashboard visuals or user interactions.

### 5.1. Data Preparation and Export from Power BI

The underlying datasets and indicators were prepared as part of the project's data preparation workflow. Details of the source data transformations and integration process are provided in [Data Preparation](data_preparation.md).

For independent validation in Python, two tables were prepared directly in Power BI and exported as CSV files.

Both tables used the following filters:

- `is_department_capital = TRUE` - includes department capitals only.
- `Year = 2023` - evaluates `Median Property Price/m²` for 2023.

#### Department Capitals Dataset

The first table was created in Power BI using `Dim_Commune[capital]` and the selected indicator measures.

It contains the following columns:

- `capital`
- `Health Score`
- `Median Living Standard`
- `Median Price per m2`
- `Poverty Rate`
- `Unemployment Rate`
- `Transactions 2023`

The exported file is [department_capitals_2023_pearson_validation.csv](../pearson_validation/department_capitals_2023_pearson_validation.csv).

It contains indicator values for individual department capitals and serves as the input dataset for the independent Pearson calculations in Python.

#### Power BI Correlation Results

The second table was created using the calculated DAX table `Correlation Pairs` and two measures:

- `N - Valid Observations`
- `Pearson Correlation - Validation`

The `Correlation Pairs` table generates all unique combinations of the six indicators, resulting in 15 unique pairs.

`N - Valid Observations` counts department capitals for which both selected indicators have non-blank values. `Pearson Correlation - Validation` calculates the coefficient directly in DAX.

The exported file is [pearson_correlation_powerbi_2023.csv](../pearson_validation/pearson_correlation_powerbi_2023.csv).

It contains the correlation coefficients and valid observation counts calculated in Power BI. It serves as the reference dataset for comparison with the Python results.

### 5.2. Generating Indicator Pairs

The calculated table `Correlation Pairs` generates all unique combinations of the six indicators.

```dax
Correlation Pairs =
VAR Indicators =
    SELECTCOLUMNS(
        'Correlation X',
        "Indicator X", 'Correlation X'[Indicator]
    )
RETURN
    FILTER(
        CROSSJOIN(
            Indicators,
            SELECTCOLUMNS(
                Indicators,
                "Indicator Y", [Indicator X]
            )
        ),
        [Indicator X] < [Indicator Y]
    )
```

`CROSSJOIN` generates combinations of the available indicators. The comparison between `Indicator X` and `Indicator Y` removes identical pairs and reversed duplicates. With six indicators, the resulting table contains 15 unique pairs.

### 5.3. Counting Valid Observations

The `N - Valid Observations` measure determines the sample size used for each correlation calculation. It counts department capitals for which both selected indicators have non-blank values.

```dax
N - Valid Observations =
VAR IndicatorX =
    SELECTEDVALUE('Correlation Pairs'[Indicator X])

VAR IndicatorY =
    SELECTEDVALUE('Correlation Pairs'[Indicator Y])

VAR Capitals =
    ADDCOLUMNS(
        VALUES(Dim_Commune[capital]),

        "@X",
            SWITCH(
                IndicatorX,
                "Median Living Standard", [Median Living Standard],
                "Median Property Price/m²", [Median Price per m2],
                "Health Score", [Health Score],
                "Poverty Rate", [Poverty Rate],
                "Unemployment Rate", [Unemployment Rate],
                "Transactions 2023", [Transactions 2023]
            ),

        "@Y",
            SWITCH(
                IndicatorY,
                "Median Living Standard", [Median Living Standard],
                "Median Property Price/m²", [Median Price per m2],
                "Health Score", [Health Score],
                "Poverty Rate", [Poverty Rate],
                "Unemployment Rate", [Unemployment Rate],
                "Transactions 2023", [Transactions 2023]
            )
    )

VAR ValidCapitals =
    FILTER(
        Capitals,
        NOT ISBLANK([@X])
            && NOT ISBLANK([@Y])
    )

RETURN
    COUNTROWS(ValidCapitals)
```

The measure follows these steps:

1. Retrieves the selected X and Y indicators from the current row of `Correlation Pairs`.
2. Evaluates both indicators for each department capital using `SWITCH`.
3. Excludes observations where either indicator is blank.
4. Counts the remaining valid observations using `COUNTROWS`.

The sample size is therefore calculated separately for each indicator pair. This is important because not all indicators have complete data for all 94 department capitals.

### 5.4. Calculating the Validation Coefficient

The `Pearson Correlation - Validation` measure independently calculates the Pearson coefficient in DAX for each indicator pair generated by `Correlation Pairs`.

Unlike the interactive `Pearson Correlation` measure used by the dashboard, this measure obtains the X and Y indicators from the current row of the `Correlation Pairs` table. It then evaluates both indicators for every department capital and calculates the coefficient for that pair.

```dax
Pearson Correlation - Validation =
VAR IndicatorX =
    SELECTEDVALUE('Correlation Pairs'[Indicator X])

VAR IndicatorY =
    SELECTEDVALUE('Correlation Pairs'[Indicator Y])

VAR Capitals =
    ADDCOLUMNS(
        VALUES(Dim_Commune[capital]),

        "@X",
            SWITCH(
                IndicatorX,
                "Median Living Standard", [Median Living Standard],
                "Median Property Price/m²",
                    CALCULATE(
                        [Median Price per m2],
                        Dim_Date[Year] = 2023
                    ),
                "Health Score", [Health Score],
                "Poverty Rate", [Poverty Rate],
                "Unemployment Rate", [Unemployment Rate],
                "Transactions 2023", [Transactions 2023]
            ),

        "@Y",
            SWITCH(
                IndicatorY,
                "Median Living Standard", [Median Living Standard],
                "Median Property Price/m²",
                    CALCULATE(
                        [Median Price per m2],
                        Dim_Date[Year] = 2023
                    ),
                "Health Score", [Health Score],
                "Poverty Rate", [Poverty Rate],
                "Unemployment Rate", [Unemployment Rate],
                "Transactions 2023", [Transactions 2023]
            )
    )

VAR ValidCapitals =
    FILTER(
        Capitals,
        NOT ISBLANK([@X])
            && NOT ISBLANK([@Y])
    )

VAR AvgX =
    AVERAGEX(ValidCapitals, [@X])

VAR AvgY =
    AVERAGEX(ValidCapitals, [@Y])

VAR Numerator =
    SUMX(
        ValidCapitals,
        ([@X] - AvgX) * ([@Y] - AvgY)
    )

VAR Denominator =
    SQRT(
        SUMX(
            ValidCapitals,
            ([@X] - AvgX) ^ 2
        )
        *
        SUMX(
            ValidCapitals,
            ([@Y] - AvgY) ^ 2
        )
    )

RETURN
    IF(
        COUNTROWS(ValidCapitals) < 2,
        BLANK(),
        DIVIDE(Numerator, Denominator)
    )
```

The measure performs the calculation in the following stages:

1. **Identify the indicator pair.** `SELECTEDVALUE` retrieves the current X and Y indicator names from `Correlation Pairs`.
2. **Evaluate both indicators for each capital.** `ADDCOLUMNS` creates a virtual table based on the department capitals in `Dim_Commune[capital]`. The two `SWITCH` expressions evaluate the selected indicators and store their values in the virtual columns `@X` and `@Y`.
3. **Apply the 2023 property-price filter.** When either selected indicator is `Median Property Price/m²`, `CALCULATE` evaluates `[Median Price per m2]` with `Dim_Date[Year] = 2023`. The other indicators are evaluated using their corresponding measures.
4. **Keep complete pairs.** `FILTER` creates `ValidCapitals`, retaining only capitals for which both `@X` and `@Y` are non-blank. This is pairwise deletion: a capital is excluded only from pairs in which one of the selected values is missing.
5. **Calculate the means.** `AVERAGEX` calculates the average of `@X` and `@Y` across the valid capitals.
6. **Calculate the numerator and denominator.** `SUMX` aggregates the products of deviations from the means for the numerator and the squared deviations for each variable in the denominator. `SQRT` calculates the square root of the product of those two sums.
7. **Return the coefficient.** The measure checks that at least two valid observations are available. If fewer than two remain, it returns `BLANK()`. Otherwise, `DIVIDE` returns the Pearson coefficient. `DIVIDE` also safely handles a zero denominator.

The resulting values form the Power BI reference dataset used to validate the independent Python calculations. This measure is used for validation and export; it does not drive the interactive correlation visual on the dashboard.

## 6. Independent Validation Using Python

Python was used as an independent environment to recalculate the Pearson coefficients, calculate p-values, apply the Holm correction and verify the results obtained in Power BI.

The validation script is available at [pearson_validation.py](../pearson_validation/pearson_validation.py).

### 6.1. Libraries

| Library | Purpose |
|---|---|
| `pandas` | Loading, cleaning and processing tabular data. |
| SciPy (`scipy.stats`) | Calculating Pearson correlation coefficients and p-values. |
| `statsmodels` (`statsmodels.stats.multitest`) | Applying the Holm correction to p-values using `multipletests()`. |
| `pathlib` | Handling file paths. |
| `itertools` | Provides `combinations()`, which selects two different indicators at a time. Each pair is generated only once, so (X, Y) and (Y, X) are not treated as separate pairs. |

### 6.2. Validation Workflow

The Python validation script follows a 12-step workflow, from importing the exported datasets to producing the final comparison file.

| Step | Stage | Description |
|---:|---|---|
| 1 | **Load data** | Imports the two CSV files exported from Power BI. |
| 2 | **Clean data** | Removes currency symbols, percentage signs and unnecessary spaces, standardises decimal separators, and converts values to numeric types. |
| 3 | **Inspect data** | Checks dataset dimensions, column data types and missing values. |
| 4 | **Generate combinations** | Creates all 15 unique indicator pairs using `itertools.combinations()`. |
| 5 | **Handle missing observations** | Removes incomplete observations separately for each pair using `dropna()` (pairwise deletion). |
| 6 | **Check variable variation** | Uses `nunique()` to verify that both variables contain at least two distinct values. |
| 7 | **Calculate correlations** | Uses `scipy.stats.pearsonr()` to calculate Pearson correlation coefficients and p-values before multiple-testing correction. |
| 8 | **Apply Holm correction** | Uses `multipletests()` from `statsmodels` to calculate adjusted p-values and determine statistical significance after correction. |
| 9 | **Interpret results** | Assigns correlation strength, direction and statistical significance categories, before and after correction. |
| 10 | **Match indicator pairs** | Creates a common `Pair Key` to match the same pair regardless of the order of its indicators. |
| 11 | **Compare results** | Merges the Python and Power BI outputs and compares observation counts and correlation coefficients. |
| 12 | **Export results** | Saves the final validation report as a CSV file. |

The workflow ensures that each indicator pair is processed consistently and that the Python results can be compared directly with the corresponding Power BI calculations.

### 6.3. Handling Missing Values

Three department capitals have no corresponding transaction records in the DVF dataset. Consequently, `Median Property Price/m²` and `Transactions 2023` contain three missing values.

These values are represented as `null` in the exported dataset and converted to `NaN` during Python data preparation.

The script uses pairwise deletion: `dropna()` removes a department capital from a calculation only when one or both indicators in the particular pair are missing.

As a result:

- Pairs involving indicators without missing values use **94 observations**.
- Pairs involving `Median Property Price/m²` or `Transactions 2023` use **91 observations**.

This approach prevents missing values from being treated as zeros while retaining all available observations for each pair.

The script also checks for variables with fewer than two distinct values using `nunique()`. A variable with identical values across all observations has zero variance, so its Pearson correlation coefficient cannot be calculated.

## 7. Validation Results

The independently calculated Python results were compared with the coefficients exported from Power BI.

The comparison included:

- Indicator pair matching.
- Number of valid observations (N).
- Pearson coefficients.
- Absolute differences between the coefficients.

All 15 indicator pairs produced matching coefficients to three decimal places. The number of valid observations also matched across all pairs.

| Validation metric | Result |
|---|---:|
| Total indicator pairs | 15 |
| Matching pairs | 15 |
| Mismatched pairs | 0 |
| Missing pairs | 0 |
| Pairs with matching observation counts | 15 |

**Final result: 15 out of 15 pairs matched.**

### 7.1. Multiple-Testing Correction Results

The Holm correction was applied to the 15 original p-values calculated in Python.

| Statistical significance | Before Holm correction | After Holm correction |
|---|---:|---:|
| Statistically significant | 8 | 8 |
| Not statistically significant | 7 | 7 |
| Total pairs | 15 | 15 |

All eight correlations that were statistically significant before correction remained significant after applying the Holm procedure. The correction did not change the overall number of significant results.

The final comparison, including original p-values, Holm-adjusted p-values and both significance classifications, is available in [pearson_correlation_results.csv](../pearson_validation/pearson_correlation_results.csv).

## 8. Selected Statistical Findings

The following table presents selected relationships identified in the Pearson correlation analysis. All listed relationships remain statistically significant after the Holm correction.

| Indicator pair | Pearson r | Strength | Direction | Holm-adjusted p-value |
|---|---:|---|---|---:|
| Median Living Standard - Poverty Rate | -0.848 | Very strong | Negative | 6.60 × 10⁻²⁶ |
| Poverty Rate - Unemployment Rate | 0.865 | Very strong | Positive | 4.13 × 10⁻²⁸ |
| Median Living Standard - Median Property Price/m² | 0.680 | Strong | Positive | 1.51 × 10⁻¹² |
| Median Property Price/m² - Transactions 2023 | 0.678 | Strong | Positive | 1.81 × 10⁻¹² |
| Median Property Price/m² - Unemployment Rate | -0.451 | Moderate | Negative | 7.21 × 10⁻⁵ |

Out of the 15 analysed indicator pairs, **8 correlations remained statistically significant after Holm correction**, while **7 were not statistically significant**, based on a significance level of **α = 0.05**.

The complete results, including original and adjusted p-values, Pearson correlation coefficients, sample sizes, correlation strength, direction and statistical significance, are available in [pearson_correlation_results.csv](../pearson_validation/pearson_correlation_results.csv).

## 9. Limitations and Interpretation

Several limitations should be considered when interpreting the results:

- **Geographical scope:** The analysis covers 94 department capitals rather than all French communes.
- **Missing observations:** Three capitals have no corresponding DVF transaction records, resulting in different sample sizes across indicator pairs (N = 91 or N = 94).
- **Pearson correlation limitations:** The Pearson coefficient measures linear relationships and can be sensitive to outliers. It may not capture non-linear relationships between variables.
- **Reference periods:** Property market and socioeconomic indicators refer to 2023, while Health Score is based on 2025 data.
- **Multiple testing:** The Holm correction controls the family-wise error rate across the 15 pairwise tests. However, statistical significance does not indicate the practical importance of a relationship.
- **Correlation versus causation:** A statistically significant correlation does not establish a causal relationship.

### Key Takeaway

The analysis combines statistical methodology, DAX implementation and independent Python validation. Pearson correlation was calculated in Power BI, independently recalculated using SciPy and verified across all 15 unique indicator pairs. All results matched to three decimal places. Following Holm correction, eight correlations remained statistically significant.