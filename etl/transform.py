import pandas as pd

def clean_products(df):
    df = df.rename(columns=lambda c: c.strip().lower())
    df['category'] = df['category'].fillna('unknown')
    df['price'] = pd.to_numeric(df['price'], errors='coerce').fillna(0.0)
    return df

def clean_transactions(df):
    df = df.rename(columns=lambda c: c.strip().lower())
    df['date'] = pd.to_datetime(df['date'], errors='coerce')
    df = df[df['product_id'].notna()]
    df['quantity'] = pd.to_numeric(df['quantity'], errors='coerce').fillna(0).astype(int)
    df = df[df['quantity'] >= 0]
    return df

def join_and_enrich(transactions, products):
    transactions = clean_transactions(transactions)
    products = clean_products(products)
    transactions['product_id'] = transactions['product_id'].astype(str)
    products['product_id'] = products['product_id'].astype(str)
    df = transactions.merge(products, on='product_id', how='left')
    df['price'] = df['price'].fillna(0.0)
    df['revenue'] = df['price'] * df['quantity']
    return df
