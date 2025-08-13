from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine

def write_parquet(df, out_path):
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(out_path, index=False)

def write_to_sqlite(df, sqlite_path, table_name):
    sqlite_path = Path(sqlite_path)
    sqlite_path.parent.mkdir(parents=True, exist_ok=True)
    engine = create_engine(f"sqlite:///{sqlite_path}")
    df.to_sql(table_name, con=engine, if_exists='replace', index=False)
