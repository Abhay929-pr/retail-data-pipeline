from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine

def extract_from_sql(sqlite_path, table_name):
    engine = create_engine(f"sqlite:///{sqlite_path}")
    with engine.connect() as conn:
        df = pd.read_sql_table(table_name, conn)
    return df

def extract_from_parquet(parquet_path):
    return pd.read_parquet(parquet_path)
