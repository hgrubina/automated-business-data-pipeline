from src.ingestion.loader import load_data
from src.cleaning.cleaner import clean_data
from src.validation.schema import validate_schema


def main():
    df = load_data("data/raw/sales.csv")
    df = clean_data(df)
    validate_schema(df)
    print("Pipeline OK")
    print(df)


if __name__ == "__main__":
    main()
