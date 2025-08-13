from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine
import random, datetime

BASE = Path(__file__).resolve().parent.parent
DATA_DIR = BASE / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

def create_products_parquet():
    products = []
    categories = ['grocery', 'electronics', 'clothing', None]
    for i in range(1, 21):
        products.append({
            "product_id": str(i),
            "product_name": f"product_{i}",
            "category": random.choice(categories),
            "price": round(random.uniform(5.0, 200.0), 2)
        })
    pd.DataFrame(products).to_parquet(DATA_DIR / "products.parquet", index=False)

def create_transactions_sqlite():
    engine = create_engine(f"sqlite:///{DATA_DIR / 'source.db'}")
    transactions = []
    base_date = datetime.datetime.now() - datetime.timedelta(days=30)
    for tx in range(200):
        transactions.append({
            "transaction_id": tx + 1,
            "product_id": str(random.randint(1, 25)),
            "date": (base_date + datetime.timedelta(days=random.randint(0,29))).isoformat(),
            "quantity": random.randint(0,5),
            "store_id": random.randint(1,10)
        })
    pd.DataFrame(transactions).to_sql("transactions", con=engine, if_exists="replace", index=False)

if __name__ == "__main__":
    create_products_parquet()
    create_transactions_sqlite()
    print("Sample data generated!")
