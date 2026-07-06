def generate_recommendations(scored_df):
    recommendations = []
    risk_df = scored_df[scored_df["Risk_Level"].isin(["High", "Critical"])]
    for _, row in risk_df.iterrows():
        action = "urgent corrective action" if row["Risk_Level"] == "Critical" else "targeted management review"
        recommendations.append(
            {
                "Department": row["Department"],
                "Programme": row["Programme"],
                "Item": row["Item"],
                "Risk_Level": row["Risk_Level"],
                "Recommendation": (
                    f"It is recommended that {row['Department']} undertake {action} on {row['Item']}, "
                    "confirm the drivers of expenditure pressure, and provide evidence of mitigation measures "
                    "before the next reporting cycle."
                ),
            }
        )
    return recommendations
