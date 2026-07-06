from pathlib import Path
import sys
from data_loader import load_dataset
from data_validator import validate_dataset
from risk_scoring import score_dataset, summarise_risk
from department_profiler import build_department_profiles
from programme_profiler import build_programme_profiles
from treasury_observation_engine import generate_observations
from recommendation_engine import generate_recommendations
from report_formatter import format_markdown_report, save_report


def run_pipeline(dataset_path):
    df = load_dataset(dataset_path)
    validate_dataset(df)
    scored = score_dataset(df)
    risk_summary = summarise_risk(scored)
    departments = build_department_profiles(scored)
    programmes = build_programme_profiles(scored)
    observations = generate_observations(scored)
    recommendations = generate_recommendations(scored)
    report = format_markdown_report(scored, risk_summary, departments, programmes, observations, recommendations)
    output = save_report(report, Path("outputs") / "gfca_treasury_report.md")
    return {
        "records_processed": len(scored),
        "high_or_critical_findings": int(scored["Risk_Level"].isin(["High", "Critical"]).sum()),
        "report_path": str(output),
    }


if __name__ == "__main__":
    dataset = sys.argv[1] if len(sys.argv) > 1 else "../05_Data/sample_government_expenditure.csv"
    result = run_pipeline(dataset)
    print("Government Financial Compliance Agent")
    print("Pipeline completed successfully.")
    print(f"Records processed: {result['records_processed']}")
    print(f"High or critical findings: {result['high_or_critical_findings']}")
    print(f"Report saved to: {result['report_path']}")
