def build_programme_profiles(df):
    grouped = (
        df.groupby(["Department", "Programme"])
        .agg(
            Records=("Programme", "count"),
            Current_Budget=("Current_Budget", "sum"),
            Expenditure=("Expenditure", "sum"),
            High_Critical=("Risk_Level", lambda s: int(s.isin(["High", "Critical"]).sum())),
        )
        .reset_index()
    )
    grouped["Utilisation_Percentage"] = grouped.apply(
        lambda row: round((row["Expenditure"] / row["Current_Budget"]) * 100, 2) if row["Current_Budget"] else 0,
        axis=1,
    )
    return grouped
