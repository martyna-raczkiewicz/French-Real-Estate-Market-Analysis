# Data Sources

## 1. Introduction

The project combines data from several official French public data sources, including DGFiP, INSEE and ADEME, as well as manually prepared project reference files.

The datasets provide complementary information about real estate transactions, communes, population, income, poverty, employment, healthcare professionals and geographical locations.

The sources were selected to support the analysis of the French residential property market and its socioeconomic, demographic and healthcare context.

## 2. DVF - Real Estate Transactions

| Field | Description |
|---|---|
| Source | Direction Générale des Finances Publiques (DGFiP) |
| Dataset | Demandes de valeurs foncières (DVF) |
| Source link | [Official DVF dataset - data.gouv.fr](https://www.data.gouv.fr/datasets/demandes-de-valeurs-foncieres) |
| File used in the project | `dvf.csv` |
| Power Query object | `Fact_Transactions` |
| Period used | 2021-2025 |

The DVF dataset contains information about real estate transactions recorded in France, including transaction dates, transaction types, property values, geographical locations and property characteristics such as surface area and number of rooms.

The project uses transaction data covering the period from 2021 to 2025. The selection of property and transaction types retained for the analysis was performed during data preparation in Power Query. Further details are provided in [Data Preparation](data_preparation.md).

## 3. Commune Reference Data

| Field | Description |
|---|---|
| Source | data.gouv.fr |
| Dataset | Liste des communes de France - 62 indicators |
| Source link | [Liste des communes de France - data.gouv.fr](https://www.data.gouv.fr/datasets/liste-des-communes-de-france-code-insee-codes-postaux-epci-population-superficie-62-indicateurs) |
| File | `communes-france-2026.csv` |
| Power Query object | `Dim_Commune` |
| Reference year | 2026 |

This dataset provides geographical and administrative reference information about French communes.

It contains the following information used in the project:

- INSEE commune codes and commune names.
- Department and region identification.
- Geographical coordinates (latitude and longitude).
- Urbanisation classification.

The dataset serves as the main geographical reference for the project, supporting commune identification, geographical analysis, mapping and urbanisation-based filtering.

The geographical filtering applied during project preparation is described in [Data Preparation](data_preparation.md).

## 4. INSEE Comparateur - Commune-Level Socio-Economic Indicators

| Field | Description |
|---|---|
| Source | INSEE |
| Dataset | Base du dossier complet - Comparateur de territoires |
| Source link | [INSEE - Comparateur de territoires](https://www.insee.fr/fr/statistiques/2521169) |
| File | `comparateur.csv` |
| Power Query object | `Fact_Indicators` |
| Period used | 2023 |

The INSEE Comparateur dataset provides statistical indicators describing the demographic and socioeconomic situation of French communes.

The original dataset contains observations for multiple reference periods. For this project, commune-level observations from 2023 were selected.

`Fact_Indicators` is an intermediate Power Query query used during data preparation and is not loaded as a separate table into the final data model.

The indicators used include:

- **Median standard of living (MED_SL)** - median disposable income per consumption unit, after taxes and social contributions. It includes employment and self-employment income, pensions and social benefits. Consumption units account for household size and composition. The indicator represents household living standards rather than individual salary.

- **Poverty rate (PR_MD60)** - the proportion of people whose standard of living is below the poverty threshold, set at 60% of the national median standard of living.

- **Population aged 15-64 (POP_AGE_Y15T64)** - the population within the working-age range used in the analysis.

## 5. INSEE Employment and Population Data

| Field | Description |
|---|---|
| Source | INSEE |
| Dataset | Base communale - Emploi et population active 2023 |
| Source link | [INSEE - Employment and active population 2023](https://www.insee.fr/fr/statistiques/9002680) |
| File | `base_cc_emploi_pop_active_2023_xlsx.xlsx` |
| Power Query object | `COM_2023` |
| Reference year | 2023 |

This dataset provides commune-level information about the working-age population and its labour market status.

The project uses the following indicators:

- Population aged 15-64.
- Economically active population aged 15-64.
- Unemployed population aged 15-64.

These indicators are used to support the analysis of local employment conditions and unemployment rates.

## 6. INSEE - Base Permanente des Équipements (BPE) 2025

| Field | Description |
|---|---|
| Source | INSEE |
| Dataset | Base permanente des équipements (BPE) 2025 |
| Source link | [INSEE - Dénombrement des équipements 2025](https://www.insee.fr/fr/statistiques/8217527) |
| File used in the project | `DS_BPE_2025_data.csv` |
| Power Query object | `DS_BPE_2025_data` |
| Reference year | 2025 |

The BPE dataset contains information about services and professional activities available in French communes.

The project uses selected healthcare professional categories:

- General practitioners.
- Medical specialists.
- Nurses.

The number of professionals in these categories is used to calculate the healthcare workforce component of the Health Score.

## 7. ADEME - Commune Population Data

| Field | Description |
|---|---|
| Source | ADEME |
| Dataset | GEO - Population by commune |
| Source link | [ADEME - GEO Population by commune](https://data-interne.ademe.fr/datasets/geo-pop-communes) |
| File | `geo-pop-communes.csv` |
| Power Query object | `geo-pop-communes` |
| Reference year | 2025 |

This dataset provides population figures assigned to French communes.

The project uses 2025 population data as the denominator when calculating the Health Score, which expresses the number of selected healthcare professionals per 1,000 inhabitants.

The population figures serve as an input to this calculation rather than as a separate table in the final data model.

## 8. Departmental Capital Reference Data

| Field | Description |
|---|---|
| Source | Manually prepared project reference file |
| File | `department_capitals_france_metropolitan.csv` |
| Power Query objects | `Dim_Department_Capital_Base`, `Dim_Department_Capital` |

This manually prepared reference file identifies the capital commune of each department in metropolitan France and contains the corresponding department and commune information.

It supports the identification and analysis of department capitals in the Power BI report.

## 9. INSEE Geographic Correspondence Table and Commune-Code Mapping

| Field | Description |
|---|---|
| Source | INSEE |
| Dataset | Table de passage géographique 2003-2023 |
| Source link | [INSEE - Geographic correspondence tables](https://www.insee.fr/fr/information/7671867) |
| Original reference file | `table_passage_geo2003_geo2023.xlsx` |
| Project file | `table_communes_new.xlsx` |
| Power Query object | `Communes_new` |

The project uses a customised mapping file based on the official INSEE geographic correspondence table to match historical commune codes with their corresponding 2023 codes.

## 10. Reference Periods

The following table summarises the data used from each source and their corresponding reference periods.

| Data source | Data used | Reference period |
|---|---|---|
| DVF (`dvf.csv`) | Real estate transactions, property prices and characteristics | 2021-2025 |
| `communes-france-2026.csv` (data.gouv.fr) | Commune codes, names, department and region identifiers, and geographical coordinates | 2026 |
| INSEE Comparateur (`comparateur.csv`) | Median Living Standard, Poverty Rate and population aged 15-64 | 2023 |
| INSEE Employment and Population (`COM_2023`) | Economically active population and unemployed population aged 15-64 | 2023 |
| INSEE BPE (`DS_BPE_2025_data.csv`) | Number of general practitioners, medical specialists and nurses | 2025 |
| ADEME (`geo-pop-communes.csv`) | Commune population used as the denominator in the Health Score calculation | 2025 |
| Departmental capital reference (`department_capitals_france_metropolitan.csv`) | Department capital communes and their corresponding department information | Project reference data |
| INSEE geographic correspondence (`table_passage_geo2003_geo2023.xlsx`) | Historical commune-code correspondence with 2023 codes | 2003-2023 |

The project combines data with different reference periods. These differences should be considered when interpreting the results, particularly when comparing indicators from different years. The reference year of each indicator is retained as part of its analytical context.