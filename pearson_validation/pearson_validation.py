import pandas as pd
from pathlib import Path
from itertools import combinations
from scipy.stats import pearsonr
from statsmodels.stats.multitest import multipletests

# Load data

folder_path = Path(__file__).parent

df = pd.read_csv(
    folder_path / "department_capitals_2023_pearson_validation.csv",
    encoding="utf-8-sig"
)

powerbi_df = pd.read_csv(
    folder_path / "pearson_correlation_powerbi_2023.csv",
    encoding="utf-8-sig"
)

# Clean data

def clean_numeric(series):
    return pd.to_numeric(
        series.astype(str)
        .str.replace("€", "", regex=False)
        .str.replace("%", "", regex=False)
        .str.replace("\u00a0", "", regex=False)
        .str.replace(" ", "", regex=False)
        .str.replace(",", ".", regex=False)
        .str.strip(),
        errors="coerce"
    )

columns_to_clean = [
    "Health Score",
    "Median Living Standard",
    "Poverty Rate",
    "Transactions 2023"
]

for column in columns_to_clean:
    df[column] = clean_numeric(df[column])

for column in ["Median Price per m2", "Unemployment Rate"]:
    df[column] = pd.to_numeric(
        df[column].astype(str).str.replace(",", ".", regex=False),
        errors="coerce"
    )

print("Dataset shape:", df.shape)
print("\nData types:")
print(df.dtypes)
print("\nMissing values:")
print(df.isna().sum())

# Calculate Pearson correlations

correlation_columns = [
    "Health Score",
    "Median Living Standard",
    "Median Price per m2",
    "Poverty Rate",
    "Unemployment Rate",
    "Transactions 2023"
]

correlation_results = []

for column_x, column_y in combinations(correlation_columns, 2):

    valid_data = df[[column_x, column_y]].dropna()

    if (
        len(valid_data) < 2
        or valid_data[column_x].nunique() < 2
        or valid_data[column_y].nunique() < 2
    ):
        continue

    r, p_value = pearsonr(
        valid_data[column_x],
        valid_data[column_y]
    )

    correlation_results.append({
        "Indicator X": column_x,
        "Indicator Y": column_y,
        "Pearson r - Python": r,
        "P-value": p_value,
        "N - Python": len(valid_data)
    })

python_results = pd.DataFrame(correlation_results)

# Apply Holm correction for multiple testing

reject_holm, p_values_holm, _, _ = multipletests(
    python_results["P-value"],
    alpha=0.05,
    method="holm"
)

python_results["P-value Holm"] = p_values_holm

python_results["Statistical Significance (Holm)"] = [
    "Statistically significant" if reject
    else "Not statistically significant"
    for reject in reject_holm
]

# Interpret correlation results

def classify_correlation(r):
    if abs(r) < 0.20:
        return "Very weak"
    elif abs(r) < 0.40:
        return "Weak"
    elif abs(r) < 0.60:
        return "Moderate"
    elif abs(r) < 0.80:
        return "Strong"
    return "Very strong"


def determine_direction(r):
    if r > 0:
        return "Positive"
    elif r < 0:
        return "Negative"
    return "No linear correlation"


python_results["Correlation Strength"] = (
    python_results["Pearson r - Python"].apply(classify_correlation)
)

python_results["Direction"] = (
    python_results["Pearson r - Python"].apply(determine_direction)
)

python_results["Statistical Significance"] = (
    python_results["P-value"].apply(
        lambda p: "Statistically significant"
        if p < 0.05
        else "Not statistically significant"
    )
)

# Prepare Power BI results

powerbi_df.columns = powerbi_df.columns.str.strip()

powerbi_df = powerbi_df.rename(columns={
    "N - Valid Observations": "N - Power BI",
    "Pearson Correlation - Validation": "Pearson r - Power BI"
})

name_mapping = {
    "Median Property Price/m²": "Median Price per m2"
}

for column in ["Indicator X", "Indicator Y"]:
    powerbi_df[column] = powerbi_df[column].replace(name_mapping)

powerbi_df["N - Power BI"] = pd.to_numeric(
    powerbi_df["N - Power BI"], errors="coerce"
)

powerbi_df["Pearson r - Power BI"] = pd.to_numeric(
    powerbi_df["Pearson r - Power BI"].astype(str)
    .str.replace(",", ".", regex=False),
    errors="coerce"
)

# Match variable pairs

def create_pair_key(row):
    return tuple(sorted([row["Indicator X"], row["Indicator Y"]]))


python_results["Pair Key"] = python_results.apply(create_pair_key, axis=1)
powerbi_df["Pair Key"] = powerbi_df.apply(create_pair_key, axis=1)

# Compare Python and Power BI

results_df = python_results.merge(
    powerbi_df[[
        "Pair Key",
        "N - Power BI",
        "Pearson r - Power BI"
    ]],
    on="Pair Key",
    how="outer",
    validate="one_to_one",
    indicator=True
)

results_df["N Match"] = (
    results_df["N - Python"] == results_df["N - Power BI"]
)

results_df["Pearson r - Python (3 d.p.)"] = (
    results_df["Pearson r - Python"].round(3)
)

results_df["Pearson r - Power BI (3 d.p.)"] = (
    results_df["Pearson r - Power BI"].round(3)
)

results_df["Difference"] = (
    results_df["Pearson r - Python"]
    - results_df["Pearson r - Power BI"]
).abs()


def validate_result(row):
    if row["_merge"] != "both":
        return "Missing pair"
    if not row["N Match"]:
        return "N mismatch"
    if (
        row["Pearson r - Python (3 d.p.)"]
        == row["Pearson r - Power BI (3 d.p.)"]
    ):
        return "Match"
    return "Mismatch"


results_df["Validation Status (3 d.p.)"] = results_df.apply(
    validate_result, axis=1
)

# Final results

results_df = results_df[[
    "Indicator X",
    "Indicator Y",
    "N - Python",
    "N - Power BI",
    "Pearson r - Python (3 d.p.)",
    "Pearson r - Power BI (3 d.p.)",
    "Difference",
    "Validation Status (3 d.p.)",
    "P-value",
    "P-value Holm",
    "Correlation Strength",
    "Direction",
    "Statistical Significance",
    "Statistical Significance (Holm)"
]]

print("\nPearson correlation validation:")
print(results_df.to_string(
    index=False,
    formatters={
        "Difference": lambda x: f"{x:.6f}",
        "P-value": lambda x: f"{x:.6e}",
        "P-value Holm": lambda x: f"{x:.6e}"
    }
))

# Statistical significance summary

print("\nStatistical significance summary")

print(
    "Significant before Holm:",
    (results_df["P-value"] < 0.05).sum()
)

print(
    "Significant after Holm:",
    (results_df["P-value Holm"] < 0.05).sum()
)

# Validation summary

print("\nValidation summary")
print("Total pairs:", len(results_df))
print(
    "Matching pairs:",
    results_df["Validation Status (3 d.p.)"].str.startswith("Match").sum()
)
print(
    "Mismatched pairs:",
    (results_df["Validation Status (3 d.p.)"] == "Mismatch").sum()
)
print(
    "Missing pairs:",
    (results_df["Validation Status (3 d.p.)"] == "Missing pair").sum()
)
print(
    "Pairs with matching N:",
    (results_df["N - Python"] == results_df["N - Power BI"]).sum()
)

# Export results

output_path = folder_path / "pearson_correlation_results.csv"

results_df.to_csv(
    output_path,
    index=False,
    encoding="utf-8-sig"
)

print("\nResults saved to:", output_path)