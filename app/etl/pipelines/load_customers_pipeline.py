from app.etl.extractors.csv_extractor import extract_customers
from app.etl.loaders.customer_loader import load_customers


def main():

    df = extract_customers("data/sample/customers.csv")

    load_customers(df)


if __name__ == "__main__":
    main()