from pathlib import Path
from etl.extract import extract_from_sql, extract_from_parquet
from etl.transform import join_and_enrich
from etl.load import write_parquet, write_to_sqlite

BASE = Path(__file__).resolve().parent.parent
DATA_DIR = BASE / "data"
OUTPUT_DIR = BASE / "output"

def run_etl():
    print("Extracting data...")
    transactions = extract_from_sql(DATA_DIR / "source.db", "transactions")
    products = extract_from_parquet(DATA_DIR / "products.parquet")

    print("Transforming data...")
    cleaned = join_and_enrich(transactions, products)

    print("Loading data...")
    write_parquet(cleaned, OUTPUT_DIR / "cleaned.parquet")
    write_to_sqlite(cleaned, OUTPUT_DIR / "target.db", "cleaned_transactions")

    print("ETL Completed!")

if __name__ == "__main__":
    run_etl()
