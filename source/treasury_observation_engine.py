def generate_observations(scored_df):
    observations = []
    risk_df = scored_df[scored_df["Risk_Level"].isin(["High", "Critical"])]
    for _, row in risk_df.iterrows():
        observations.append(
            {
                "Department": row["Department"],
                "Programme": row["Programme"],
                "Item": row["Item"],
                "Risk_Level": row["Risk_Level"],
                "Observation": (
                    f"Treasury observation: {row['Department']} reflects {row['Risk_Level'].lower()} "
                    f"expenditure pressure on {row['Item']} under {row['Programme']}, with utilisation "
                    f"of {row['Utilisation_Percentage']}%. This requires management attention and evidence "
                    "of budget control measures."
                ),
            }
        )
    return observations
