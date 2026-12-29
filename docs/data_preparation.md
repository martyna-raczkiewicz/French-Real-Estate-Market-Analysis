# Data Preparation, Cleaning and Validation

This document describes the main data-preparation work carried out in
Power Query for the French Real Estate Market Analysis project. It
focuses on the transformations, validation checks and integration
decisions that shaped the analytical datasets.

The preparation process covered the transaction, geographic,
socioeconomic, employment and healthcare datasets used in the analysis.
The sections below describe the main Power Query transformations, the
resulting fields and the decisions applied when preparing and combining
the data.

For information about the data providers, source files, download links and
reference periods, see [Data Sources](data_sources.md). The final table
architecture, grain, relationships and DAX support tables are documented
in [Data Model](data_model.md). This document therefore concentrates on
how the data was prepared rather than repeating those descriptions.

## 1. Preparation Workflow

The preparation workflow covered five main activities:

- selecting relevant records and fields and applying data-quality filters;
- standardising data types, field names and commune identifiers;
- calculating property, healthcare and geographic indicators;
- combining geographic, socioeconomic, employment and healthcare data;
- validating duplicates, join keys and unmatched geographic records.

Records with missing information or unmatched geographic codes were not automatically removed.

## 2. Fact_Transactions

The DVF file `dvf.csv` was prepared in Power Query in the `Fact_Transactions` query.

### Geographic and transaction scope

The analysis was limited to metropolitan France. Departments and territories `971`, `972`, `973`, `974`, `976`, `2A` and `2B` were excluded.

The query retained:

- `Maison` (House) and `Appartement` (Apartment);
- `Vente` (Sale) and `Vente en l'état futur d'achèvement` (Sale of property off-plan, VEFA).

The `nature_mutation` (transaction type) field was used for filtering and then removed.

### Data types and calculated fields

Prices and areas were set as numeric values, room counts as whole numbers, and transaction dates as date values. Geographic codes were stored as text to preserve their original format, including leading zeros.

The calculated field `price_per_m2` was created by dividing `property_price` by `property_area_m2`. It was kept unrounded in Power Query; rounding was applied in Power BI visuals.

### Data quality filters

The following project-specific thresholds were applied:

| Attribute | Rule |
|---|---:|
| `surface_reelle_bati` (actual built area) | ≥ 10 m² |
| `valeur_fonciere` (property transaction value) | ≥ €10,000 |
| `nombre_pieces_principales` (number of main rooms) | ≥ 1 and ≤ 10 |
| `price_per_m2` | ≥ €100 and ≤ €50,000 |

These thresholds were used to limit implausible or extreme values in the analysis. They are project-specific filters, not universal definitions of invalid records.

### Duplicate records

Exact duplicate rows were removed at several stages of preparation. Rows with the same `id_mutation` (DVF transaction identifier) but different property details were retained because one transaction can include more than one property.

### Field names and room groups

Selected field names were translated into English, for example:

- `id_mutation` → `transaction_id`;
- `date_mutation` → `transaction_date`;
- `valeur_fonciere` → `property_price`;
- `surface_reelle_bati` → `property_area_m2`;
- `nombre_pieces_principales` → `rooms`.

The `room_groups` field grouped properties into `1`, `2`, `3`, `4` and `5+` rooms. `Room Groups Sort` was added to keep the groups in the correct order in visuals. `transaction_type` and `land_area_m2` were removed from the final structure.

### Matching historical commune codes

Some historical commune codes in DVF did not match the current codes in the geographic reference data. To address this, the project used the `Communes_new` query, based on the INSEE correspondence file described in [Data Sources](data_sources.md).

A **Left Outer Join** matched `Fact_Transactions[code_commune]` with `Communes_new[CODGEO_INI]` and retrieved `CODGEO_2023`. Additional manual mappings were applied to selected historical codes, including special handling for Paris, Lyon and Marseille. The resulting `code_commune_final` field was used as the commune key for the transaction data.

## 3. Dim_Commune

The geographic reference query was prepared from `communes-france-2026.csv`. The original dataset contained 62 columns. The preparation focused on retaining the geographic and descriptive attributes required by the analysis while removing fields outside the project's scope.

### Import, selection and geographic scope

Fields not required for the analysis were removed, including postal details, alternative geographic classifications and other administrative information.

The same metropolitan-France scope used for the transaction data was applied. Departments and territories `971`, `972`, `973`, `974`, `976`, `2A` and `2B` were excluded. The source field `code_insee` (INSEE commune code) was renamed to `code_commune`.

### Translating and grouping urbanisation categories

The source field `grille_densite_texte` (urbanisation category) contained French categories describing the level of urbanisation. These were translated into `urbanisation_type` and then combined into four broader groups in `urbanisation_group`:

| `urbanisation_group` | Categories included |
|---|---|
| Urban | Large Urban Centres; Intermediate Urban Centres |
| Peri-Urban | Urban Rings |
| Towns | Small Towns; Rural Towns |
| Rural | Dispersed Rural Areas; Highly Dispersed Rural Areas |

The broader groups were created to make comparisons between communes easier. The original French classification field was removed after the translated categories had been created.

### Matching transactions to communes

The final geographic match used a **Left Outer Join** between `Fact_Transactions[code_commune_final]` and `Dim_Commune[commune_code]`.

A total of **1,560 transaction records** had no matching commune in `Dim_Commune`. These records were retained in `Fact_Transactions`, but cannot be included in analyses that require a matching commune.

### Preserving communes with incomplete indicators

Not every commune had all socioeconomic or healthcare indicators available. Some source values were missing or confidential. The decision was to retain all communes in the geographic dimension rather than remove communes with incomplete indicator data. Missing values were not automatically replaced with zero.

## 4. Department Capitals and Geographic Distance

### Preparing department capital reference queries

The department-capital queries were created to provide one consistent reference linking each French department to its capital commune. This reference was needed for two parts of the project:

- identifying the department capital associated with every commune and retrieving the capital's coordinates for the distance calculation;
- selecting department-capital records for the comparative analysis, without having to recreate the department-to-capital mapping in each query.

The two queries had separate roles:

| Query | Purpose |
|---|---|
| `Dim_Department_Capital_Base` | Holds the initial department-to-capital reference fields: `code_departement` (department code), `dep_nom` (department name), `capital_commune` (capital commune name) and `capital_code_commune` (capital commune code). |
| `Dim_Department_Capital` | Provides the prepared department identifier, department name, capital commune name and capital commune INSEE code used in joins and capital-level queries. |

Neither query was loaded as a separate table in the final model. They served as supporting reference queries for `Dim_Commune` and the department-capital analysis.

The queries were kept separate to avoid a circular dependency in Power Query. `Dim_Department_Capital` reads the source file independently and is used by `Dim_Commune` to assign department capitals. In contrast, `Dim_Department_Capital_Base` also references `Dim_Commune` to retrieve capital coordinates and regional information. Using the latter query inside `Dim_Commune` would create a circular reference.

A **Left Outer Join** connected `Dim_Commune[dep_code]` with `Dim_Department_Capital[code_departement]`. The capital commune name and code were expanded, preserving all communes in the geographic dimension. A second join matched the capital commune code to the commune reference data to retrieve its centre coordinates.

The original commune coordinates were retained as `commune_latitude` and `commune_longitude`; the capital coordinates were stored as `capital_latitude` and `capital_longitude`.

## Haversine Function

The custom Power Query function `fn_Haversine` calculates the shortest distance over the Earth's spherical surface between a commune centre and its department capital, using their latitude and longitude coordinates.

The Haversine formula is applied in three steps:

**1. Calculate the intermediate value:**

$$
a = \sin^2\left(\frac{\Delta\varphi}{2}\right)
+ \cos(\varphi_1)\cos(\varphi_2)
\sin^2\left(\frac{\Delta\lambda}{2}\right)
$$

**2. Calculate the angular distance:**

$$
c = 2\arcsin(\sqrt{a})
$$

**3. Calculate the distance in kilometres:**

$$
d = R \cdot c
$$

where:

- $\varphi_1, \varphi_2$ - latitudes of the commune centre and its department capital, respectively, in radians,
- $\Delta\varphi$ - difference in latitude,
- $\Delta\lambda$ - difference in longitude,
- $R = 6{,}371\text{ km}$ - mean Earth radius,
- $d$ - distance in kilometres.

The Power Query M function:

```powerquery
(
    lat1 as number,
    lon1 as number,
    lat2 as number,
    lon2 as number
) as number =>
let
    lat1Rad = lat1 * Number.PI / 180,
    lat2Rad = lat2 * Number.PI / 180,
    dLat = (lat2 - lat1) * Number.PI / 180,
    dLon = (lon2 - lon1) * Number.PI / 180,

    a =
        Number.Power(Number.Sin(dLat / 2), 2) +
        Number.Cos(lat1Rad) *
        Number.Cos(lat2Rad) *
        Number.Power(Number.Sin(dLon / 2), 2),

    c = 2 * Number.Asin(Number.Sqrt(a)),
    distance = 6371 * c
in
    distance
```

The `fn_Haversine` function was used in `Dim_Commune` to calculate `distance_to_capital_km`. Before calculating the distance, Power Query checked whether all four coordinates were available. If any coordinate was null, the distance was also set to null.

### Creating distance groups

The `distance_group` field classifies communes into distance bands:

| Distance from the capital | `distance_group` |
|---|---|
| Exactly 0 km | Capital |
| More than 0 km and up to 5 km | 0-5 km |
| More than 5 km and up to 10 km | 5-10 km |
| More than 10 km and up to 20 km | 10-20 km |
| More than 20 km and up to 30 km | 20-30 km |
| More than 30 km | Outside 30 km |
| Missing distance | `null` |

The exact zero-distance condition was evaluated separately so that the department capital itself received the `Capital` category rather than being grouped into `0-5 km`.

The result is an approximate distance along the Earth's spherical surface between commune centres and department capital centres, not road distance or travel time. The function was not loaded into the model; only the resulting distance fields were retained.

## 5. Socioeconomic Indicators

Socioeconomic and demographic indicators were prepared from the INSEE Comparateur dataset in the query `Fact_Indicators`. The selected measures were:

| Original source field | Project field | Meaning |
|---|---|---|
| `MED_SL` | `median_living_standard_eur` | Median standard of living |
| `POP_AGE_Y15T64` | `population_15_64` | Population aged 15-64 |
| `PR_MD60` | `poverty_rate` | Poverty rate |

The data was restricted to commune-level observations (`GEO_OBJECT = COM`) and the reference year 2023 (`TIME_PERIOD = 2023`).

The definition and interpretation of `MED_SL` are provided in [Data Sources](data_sources.md).

### Transforming the data from long to wide format

The source stored indicators in long format, with a separate row for each indicator. The data was filtered to the selected communes, indicators and year. Technical fields were removed, and `TAB_MEASURE` (indicator name) was pivoted using `OBS_VALUE` (indicator value) as the values column. The resulting columns were assigned appropriate data types and renamed.

The technical fields removed included `GEO_REF`, `DS`, `UNIT_MULT`, `OBS_STATUS`, `UNIT_MEASURE` and `CONF_STATUS`. Removing `CONF_STATUS` was a structural preparation decision: it was not used to filter observations. Confidential or missing values were not automatically replaced with zero.

The prepared base query contained `code_commune`, `year`, `population_15_64`, `poverty_rate` and `median_living_standard_eur`. It was subsequently used as the base for integration with healthcare and unemployment indicators.

## 6. Healthcare Data and Health Score

Healthcare availability was prepared using INSEE's BPE 2025 dataset, `DS_BPE_2025_data.csv`. The project deliberately selected three professional categories for the Health Score:

- general practitioners;
- medical specialists;
- nurses.

Other healthcare categories were not included in this indicator.

### Filtering and aggregating BPE records

The BPE data was filtered to commune-level observations (`GEO_OBJECT = COM`) in the healthcare domain (`FACILITY_DOM = D`). The selected healthcare subdomain and professional categories were retained, while excluded categories and unnecessary technical fields were removed.

Observation values were converted to numeric types, grouped by commune and summed into `health_staff`.

This produced an aggregated healthcare-staff value for each commune represented in the prepared data.

### Preparing the ADEME population denominator

The Health Score required a population denominator from the same reference year as the healthcare staff data. Since the BPE healthcare counts refer to 2025, population data from 2025 was needed as well.

The population field in `Dim_Commune` comes from the 2023 commune reference data, so it was not used as the denominator for this calculation.

The project therefore used ADEME's `geo-pop-communes.csv`, retaining 2025 population records (`ANNEE_POPULATION = 2025`). Commune codes were normalised to match the healthcare data, and population values were aggregated by commune where required.

Special code handling aligned the population data with the geographic identifiers used by the healthcare data:

| Location | Source code pattern | Target commune code |
|---|---|---|
| Paris | Codes beginning with `751` | `75056` |
| Lyon | Codes beginning with `6938` | `69123` |
| Marseille | `13201`-`13216` | `13055` |

This normalisation was necessary because the population and healthcare sources did not always use the same geographic representation. The ADEME data was used during healthcare preparation; it was not directly merged into the later `Fact_Indicators` integration query.

### Calculating the Health Score

The project-defined Health Score was calculated as:

`Health Score = (Health Staff / Population) × 1,000`

The result was rounded to two decimal places and represents the number of selected healthcare professionals per 1,000 inhabitants. It is a project-specific indicator based on the three categories listed above, not a general measure of healthcare quality or accessibility. Both inputs refer to 2025.

## 7. Unemployment Rate

The unemployment indicator was prepared from the INSEE workbook `base_cc_emploi_pop_active_2023_xlsx.xlsx`, using the `COM_2023` worksheet.

The following fields were retained and renamed:

| Original field | English meaning | Project field |
|---|---|---|
| `Code géographique` | Geographic code | `code_commune` |
| `Pop 15-64 ans (princ)` | Population aged 15-64 | `population_15_64` |
| `Actifs 15-64 ans (princ)` | Economically active population aged 15-64 | `active_population_15_64` |
| `Chômeurs 15-64 ans (princ)` | Unemployed population aged 15-64 | `unemployed_15_64` |

The unemployment rate was calculated as:

`unemployment_rate = (unemployed_15_64 / active_population_15_64) × 100`

The denominator is the economically active population aged 15-64, not the entire population in that age group. The result was rounded to two decimal places; the helper fields were then removed.

The query was not loaded as a separate model table; it was used as an input to `Fact_Indicators`.

## 8. Fact_Indicators

`Fact_Indicators` served as an intermediate Power Query integration layer. It brought together prepared commune-level socioeconomic, demographic, employment and healthcare information using commune identifiers.

The integration used three prepared inputs:

- Comparateur data: median standard of living, poverty rate and population aged 15-64;
- BPE data: selected healthcare staff and Health Score;
- `COM_2023`: unemployment rate.

The ADEME population dataset was used earlier to prepare the Health Score and was not directly merged into this integration query.

### Join strategy

The prepared Comparateur data served as the base query. A **Left Outer Join** added the healthcare data, matching the base `code_commune` with `GEO` from the prepared BPE data. The fields `health_staff` and `health_score` were expanded.

A second **Left Outer Join** connected the base query to `COM_2023` using the commune code. Only `unemployment_rate` was expanded.

### Checking join keys and row counts

Commune codes in the healthcare and employment inputs were checked for duplicates, and row counts were compared before and after the joins. This helped detect multiple matches that could duplicate rows in the integrated query.

### Handling different reference years

The integrated query combined socioeconomic and employment indicators for 2023 with healthcare staff and the Health Score for 2025.

This difference is an important analytical limitation: the socioeconomic and unemployment indicators describe 2023, while the healthcare-related indicators refer to 2025. The integrated data should not be interpreted as a simultaneous snapshot of all aspects of commune-level conditions.

### Transferring selected indicators to the geographic dimension

`Fact_Indicators` was retained as an intermediate query rather than a separate final model table because the selected indicators describe communes and share the geographic granularity of `Dim_Commune`.

A **Left Outer Join** connected `Dim_Commune[commune_code]` with `Fact_Indicators[code_commune]`. Four fields were expanded into the geographic dimension:

- `poverty_rate`;
- `median_living_standard_eur`;
- `health_score`;
- `unemployment_rate`.

The fields `year`, `population_15_64` and `health_staff` were not transferred. The Left Outer Join preserved all communes in `Dim_Commune`, including those without a complete set of socioeconomic or healthcare indicators. Missing values were not replaced with zero.

## 9. Supporting Queries for Department Capital Analysis

Three supporting queries were prepared for the Department Capitals analysis. They served different purposes: `Capital_Data` retained indicator values for individual capitals, while `Capital_Indicators` and `Capital_Benchmarks` prepared aggregated reference values.

### `Capital_Data`

Based on `Fact_Indicators`, this query used an **Inner Join** with `Dim_Department_Capital` to retain records for department capitals. It did not aggregate the data. The resulting capital-level indicator records supported comparisons and correlation visualisations.

### `Capital_Indicators`

This query also filtered `Fact_Indicators` to department capitals using an **Inner Join** with `Dim_Department_Capital`. It grouped the data by `code_commune` and calculated median values for unemployment rate, poverty rate, median standard of living and Health Score. A technical `Key = 1` was added so these results could later be combined with `Capital_Benchmarks`.

### `Capital_Benchmarks`

Based on `Fact_Transactions`, this query retained transactions associated with department capitals and calculated the median property price per square metre. It then combined this price benchmark with the aggregated indicators from `Capital_Indicators` using the technical `Key` field. The result was one row containing median reference values for department capitals.

These benchmark values were manually transferred into the formatting settings of the Department Capitals dashboard. The dashboard does not retrieve them dynamically from `Capital_Benchmarks`.

None of the three queries was loaded as a separate table in the final model.

## 10. Data Preparation Dependencies

The table below summarises how the prepared datasets and intermediate queries were connected. It is intended as a guide to the preparation workflow; the final model relationships are described in [Data Model](data_model.md).

| Source data / reference | Power Query query or prepared data | Used by / connected to |
|---|---|---|
| DVF transactions (`dvf.csv`) | `Fact_Transactions` | Final transaction table; `Capital_Benchmarks` |
| INSEE commune-code correspondence | `Communes_new` | `Fact_Transactions`, to create `code_commune_final` |
| Commune reference (`communes-france-2026.csv`) | `Dim_Commune` | Final geographic dimension; receives selected indicators from `Fact_Indicators` |
| Department-capital reference file | `Dim_Department_Capital` | `Dim_Commune`; `Capital_Data`; `Capital_Indicators`; `Capital_Benchmarks` |
| Department-capital reference file + `Dim_Commune` | `Dim_Department_Capital_Base` | Supporting capital coordinates and regional information; not used as the input to `Dim_Commune` |
| INSEE Comparateur (`comparateur.csv`) | Socioeconomic base of `Fact_Indicators` | Combined with healthcare and employment data; selected fields transferred to `Dim_Commune` |
| INSEE BPE 2025 | Healthcare staff data and `health_score` | `Fact_Indicators`; selected `health_score` transferred to `Dim_Commune` |
| ADEME population 2025 | Prepared commune-level population denominator | Used with BPE healthcare staff to calculate `health_score` |
| INSEE employment (`COM_2023`) | Unemployment data | `Fact_Indicators`; `unemployment_rate` transferred to `Dim_Commune` |
| `Fact_Indicators` | Intermediate integrated indicator query | `Dim_Commune`; `Capital_Data`; `Capital_Indicators` |
| `Fact_Transactions` + department-capital reference | `Capital_Benchmarks` | Combined with `Capital_Indicators` for capital-level benchmark values |

## 11. Data Quality and Methodological Considerations

The following points should be considered when interpreting the prepared data:

- **Historical commune codes:** standard correspondence was supplemented with selected manual mappings and special handling for Paris, Lyon and Marseille.
- **Duplicates:** exact duplicates were removed, while records sharing a transaction ID but containing different property details were retained.
- **Missing indicators:** missing or confidential values were not automatically replaced with zero; communes were retained even when some indicators were unavailable.
- **Project-specific thresholds:** the transaction filters reflect the scope of this analysis and are not universal definitions of invalid DVF records.
- **Different reference years:** socioeconomic and unemployment indicators refer to 2023, while healthcare staff and the population denominator for the Health Score refer to 2025.
- **Geographic distance:** Haversine estimates distance along the Earth's spherical surface between commune centres and department capital centres; it does not represent road distance or travel time.
- **Health Score scope:** the indicator covers three selected healthcare professional groups per 1,000 inhabitants, not every aspect of healthcare access or quality.

## 12. Preparation Outcome

The preparation produced a cleaned transaction dataset, a geographic dimension enriched with department-capital and distance information, and integrated socioeconomic, employment and healthcare indicators.

Supporting queries supplied the data required for capital-level comparisons and benchmark calculations. Together, these prepared datasets formed the basis for the Power BI model, DAX calculations, statistical analysis and dashboards.
