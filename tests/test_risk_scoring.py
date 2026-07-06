import pandas as pd
from risk_scoring import calculate_utilisation, assign_risk, score_dataset


def test_calculate_utilisation():
    assert calculate_utilisation(50, 100) == 50.0
    assert calculate_utilisation(10, 0) == 0


def test_assign_risk():
    assert assign_risk(80) == "Low"
    assert assign_risk(95) == "Medium"
    assert assign_risk(105) == "High"
    assert assign_risk(120) == "Critical"


def test_score_dataset():
    df = pd.DataFrame([
        {"Department": "A", "Programme": "P", "Item": "I", "Current_Budget": 100, "Expenditure": 120}
    ])
    result = score_dataset(df)
    assert result.loc[0, "Risk_Level"] == "Critical"
