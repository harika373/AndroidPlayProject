import pandas as pd
import numpy as np
import re

def parse_installs(s):
    """Convert strings like '1,000,000+' to integer 1000000; return NaN for invalid."""
    if pd.isna(s):
        return np.nan
    s = str(s).strip().replace("+","").replace(",","")
    return pd.to_numeric(s, errors="coerce")

def parse_price(s):
    """Convert strings like '$2.99' or '0' to float dollars."""
    if pd.isna(s):
        return np.nan
    s = str(s).strip().replace("$","")
    return pd.to_numeric(s, errors="coerce")

def parse_size(s):
    """Normalize sizes like '19M', '200k', 'Varies with device' -> bytes (float)."""
    if pd.isna(s):
        return np.nan
    s = str(s).strip().lower()
    if "varies" in s:
        return np.nan
    m = re.match(r"([0-9]*\.?[0-9]+)\s*([kmg]?)", s)
    if not m:
        return np.nan
    val = float(m.group(1))
    unit = m.group(2)
    factor = {"k": 1e3, "m": 1e6, "g": 1e9}.get(unit, 1.0)
    return val * factor

def basic_clean_apps(df):
    """Standardize core columns and drop obvious bad rows."""
    df = df.copy()
    if "Installs" in df.columns:
        df["Installs_num"] = df["Installs"].apply(parse_installs)
    if "Price" in df.columns:
        df["Price_num"] = df["Price"].apply(parse_price)
    if "Size" in df.columns:
        df["Size_bytes"] = df["Size"].apply(parse_size)
    if "Reviews" in df.columns:
        df["Reviews_num"] = pd.to_numeric(df["Reviews"], errors="coerce")
    if "Rating" in df.columns:
        df["Rating_num"] = pd.to_numeric(df["Rating"], errors="coerce")
        df.loc[(df["Rating_num"] < 0) | (df["Rating_num"] > 5), "Rating_num"] = np.nan
    # minimal filtering
    if "App" in df.columns:
        df = df.dropna(subset=["App"]).drop_duplicates(subset=["App", "Category"], keep="first")
    return df

def price_band(x):
    """Bin price into meaningful buckets."""
    if pd.isna(x) or x == 0:
        return "Free"
    if x <= 0.99:
        return "$0.01–$0.99"
    if x <= 2.99:
        return "$1–$2.99"
    if x <= 4.99:
        return "$3–$4.99"
    if x <= 9.99:
        return "$5–$9.99"
    return "$10+"
