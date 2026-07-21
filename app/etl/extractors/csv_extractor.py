import pandas as pd


def extract_customers(filepath: str) -> pd.DataFrame:
    df = pd.read_csv(filepath)

    print(f"Se han leído {len(df)} registros.")

    return df