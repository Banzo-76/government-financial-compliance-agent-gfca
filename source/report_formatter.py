from pathlib import Path


def money(value):
    return f"R {value:,.2f}"


def format_markdown_report(scored_df, risk_summary, department_profiles, programme_profiles, observations, recommendations):
    lines = []
    lines.append("# Government Financial Compliance Agent Report")
    lines.append("")
    lines.append("## Executive Summary")
    lines.append("")
    lines.append(f"Records processed: {len(scored_df)}")
    lines.append("")
    high_critical = int(scored_df["Risk_Level"].isin(["High", "Critical"]).sum())
    lines.append(f"High or critical findings: {high_critical}")
    lines.append("")
    lines.append("The report was generated from synthetic expenditure data using deterministic financial calculations and Treasury-style narrative logic.")
    lines.append("")

    lines.append("## Risk Summary")
    lines.append("")
    lines.append("| Risk Level | Records | Total Expenditure |")
    lines.append("|---|---:|---:|")
    for _, row in risk_summary.iterrows():
        lines.append(f"| {row['Risk_Level']} | {int(row['Records'])} | {money(row['Total_Expenditure'])} |")
    lines.append("")

    lines.append("## Department Profiles")
    lines.append("")
    lines.append("| Department | Utilisation | High/Critical |")
    lines.append("|---|---:|---:|")
    for _, row in department_profiles.iterrows():
        lines.append(f"| {row['Department']} | {row['Utilisation_Percentage']}% | {int(row['High_Critical'])} |")
    lines.append("")

    lines.append("## Treasury Observations")
    lines.append("")
    if observations:
        for item in observations:
            lines.append(f"- {item['Observation']}")
    else:
        lines.append("No high or critical observations were identified in the sample dataset.")
    lines.append("")

    lines.append("## Recommendations")
    lines.append("")
    if recommendations:
        for item in recommendations:
            lines.append(f"- {item['Recommendation']}")
    else:
        lines.append("No high or critical recommendations were required for the sample dataset.")
    lines.append("")

    lines.append("## Governance Note")
    lines.append("")
    lines.append("The AI layer must not invent financial figures. Calculations are performed by deterministic tools and the narrative layer interprets verified outputs.")
    return "\n".join(lines)


def save_report(markdown_text, output_path):
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(markdown_text, encoding="utf-8")
    return path
