import pandas as pd
from pandas.api.types import (
    is_integer_dtype,
    is_numeric_dtype,
    is_string_dtype,
)


REQUIRED_COLUMNS = [
    "sale_id",
    "sale_date",
    "product_category",
    "amount",
]


def validate_schema(df: pd.DataFrame) -> None:
    """
    Validate schema and basic business rules.
    """
    # Check required columns
    missing = set(REQUIRED_COLUMNS) - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    # Null checks
    for col in REQUIRED_COLUMNS:
        if df[col].isnull().any():
            raise ValueError(f"Null values found in column: {col}")

    # Type checks (pandas-aware)
    if not is_integer_dtype(df["sale_id"]):
        raise ValueError("Column 'sale_id' must be integer")

    if not is_string_dtype(df["product_category"]):
        raise ValueError("Column 'product_category' must be string")

    if not is_numeric_dtype(df["amount"]):
        raise ValueError("Column 'amount' must be numeric")

    # Business rules
    if (df["amount"] <= 0).any():
        raise ValueError("Invalid amount values: must be greater than zero")

