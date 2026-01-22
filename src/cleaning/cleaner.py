import pandas as pd


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and normalize raw business data.
    """
    df = df.copy()

    # Normalize strings
    df["product_category"] = (
        df["product_category"]
        .astype(str)
        .str.strip()
        .str.title()
    )

    # Parse dates
    df["sale_date"] = pd.to_datetime(
        df["sale_date"],
        errors="coerce"
    )

    # Ensure numeric IDs
    df["sale_id"] = pd.to_numeric(
        df["sale_id"],
        errors="coerce"
    )

    # Ensure numeric amounts
    df["amount"] = pd.to_numeric(
        df["amount"],
        errors="coerce"
    )

    # Drop invalid rows
    df = df.dropna(
        subset=["sale_id", "sale_date", "amount"]
    )

    # Cast sale_id to integer (after NaNs removed)
    df["sale_id"] = df["sale_id"].astype(int)

    return df
