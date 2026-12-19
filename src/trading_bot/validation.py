REQUIRED_COLUMNS=["time","open","high","low","close","volume"]

def validate_candles(df):
    missing=[c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"missing columns: {missing}")
    if df.empty:
        raise ValueError("No candles")
    if (df["high"]<df["low"]).any():
        raise ValueError("Found candles where high < low")
    if (df[["open","high","low","close"]] <=0).any().any():
        raise ValueError("Found non-positive prices")
    if not df["time"].is_monotonic_increasing:
        raise ValueError("Times are not sorted")
    if df["time"].duplicated().any():
        raise ValueError("Duplicate timestamps")
    return df