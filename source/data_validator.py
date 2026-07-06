REQUIRED_COLUMNS = ["Department", "Programme", "Item", "Current_Budget", "Expenditure"]


def validate_dataset(df):
    """Validate that the dataset contains the required columns."""
    missing = [column for column in REQUIRED_COLUMNS if column not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    if (df["Current_Budget"] < 0).any() or (df["Expenditure"] < 0).any():
        raise ValueError("Budget and expenditure values must not be negative.")
    return True
