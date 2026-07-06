from pathlib import Path
import pandas as pd


def load_dataset(path: str | Path) -> pd.DataFrame:
    """Load a CSV dataset from disk."""
    dataset_path = Path(path)
    if not dataset_path.exists():
        raise FileNotFoundError(f"Dataset does not exist: {dataset_path}")
    if dataset_path.suffix.lower() != ".csv":
        raise ValueError("Only CSV input files are supported in this prototype.")
    return pd.read_csv(dataset_path)
