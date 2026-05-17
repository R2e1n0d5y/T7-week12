# Nama : Muhammad Rendi Maulana
# NIM  : F1D02310081gi

import pandas as pd
import os

CSV_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "supermarket_sales.csv")


def load_data() -> pd.DataFrame:
    df = pd.read_csv(CSV_PATH)
    df["Date"] = pd.to_datetime(df["Date"])
    return df


def get_filter_options(df: pd.DataFrame) -> dict:
    return {
        "Branch": ["All"] + sorted(df["Branch"].unique().tolist()),
        "City": ["All"] + sorted(df["City"].unique().tolist()),
        "Customer type": ["All"] + sorted(df["Customer type"].unique().tolist()),
        "Gender": ["All"] + sorted(df["Gender"].unique().tolist()),
        "Product line": ["All"] + sorted(df["Product line"].unique().tolist()),
        "Payment": ["All"] + sorted(df["Payment"].unique().tolist()),
    }


def filter_data(df: pd.DataFrame, filters: dict) -> pd.DataFrame:
    result = df.copy()
    for col, value in filters.items():
        if value and value != "All":
            result = result[result[col] == value]
    return result


def compute_summary(df: pd.DataFrame) -> dict:
    return {
        "Total Transaksi": len(df),
        "Total Pendapatan": f"${df['Sales'].sum():,.2f}",
        "Rata-rata Sales": f"${df['Sales'].mean():,.2f}",
        "Rata-rata Rating": f"{df['Rating'].mean():.2f}",
        "Gross Income": f"${df['gross income'].sum():,.2f}",
        "Produk Terlaris": df["Product line"].value_counts().idxmax() if len(df) > 0 else "-",
    }