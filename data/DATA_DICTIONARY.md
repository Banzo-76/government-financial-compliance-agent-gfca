# Synthetic Data Dictionary

## Dataset

`sample_government_expenditure.csv`

## Purpose

The dataset provides safe synthetic expenditure data for demonstrating GFCA without using confidential government data. The bundled competition dataset contains 12 records.

## Input Fields

The field names below are case-sensitive and match the CSV header, source code and demonstration script exactly.

| Field | Description |
|---|---|
| `Department` | Synthetic department name |
| `Programme` | Synthetic programme name |
| `Item` | Expenditure item or category |
| `Current_Budget` | Approved current budget for the item |
| `Expenditure` | Recorded expenditure for the item |
| `Quarter` | Reporting quarter |

## Derived Fields

| Field | Description |
|---|---|
| `Utilisation_Percentage` | `Expenditure` divided by `Current_Budget`, multiplied by 100 |
| `Risk_Level` | Risk classification based on `Utilisation_Percentage` |

## Risk Thresholds

| Utilisation | Risk |
|---|---|
| 0 to 90 | Low |
| Above 90 to 100 | Medium |
| Above 100 to 110 | High |
| Above 110 | Critical |

## Governance Note

The sample data is synthetic and is intended only for demonstration, testing and competition submission purposes.
