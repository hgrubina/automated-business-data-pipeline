import pandas as pd
from pathlib import Path


SUPPORTED_EXTENSIONS = [".csv", ".xlsx"]


def load_data(file_path: str) -> pd.DataFrame:
    """
    Load raw business data from CSV or Excel files.

    Parameters
    ----------
    file_path : str
        Path to the input file.

    Returns
    -------
    pd.DataFrame
        Loaded data.

    Raises
    ------
    FileNotFoundError
        If the file does not exist.
    ValueError
        If the file extension is not supported.
    """
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    if path.suffix not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            f"Unsupported file format: {path.suffix}. "
            f"Supported formats: {SUPPORTED_EXTENSIONS}"
        )

    if path.suffix == ".csv":
        return pd.read_csv(path)

    if path.suffix == ".xlsx":
        return pd.read_excel(path)
