def calculate_utilisation(expenditure, budget):
    if budget == 0:
        return 0
    return round((expenditure / budget) * 100, 2)


def assign_risk(utilisation):
    if utilisation <= 90:
        return "Low"
    if utilisation <= 100:
        return "Medium"
    if utilisation <= 110:
        return "High"
    return "Critical"


def score_dataset(df):
    result = df.copy()
    result["Utilisation_Percentage"] = result.apply(
        lambda row: calculate_utilisation(row["Expenditure"], row["Current_Budget"]), axis=1
    )
    result["Risk_Level"] = result["Utilisation_Percentage"].apply(assign_risk)
    return result


def summarise_risk(df):
    return (
        df.groupby("Risk_Level")
        .agg(Records=("Risk_Level", "count"), Total_Expenditure=("Expenditure", "sum"))
        .reset_index()
    )
