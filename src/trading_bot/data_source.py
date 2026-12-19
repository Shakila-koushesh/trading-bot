import time
import pandas as pd
import requests
from pathlib import Path

KUCOIN_URL="https://api.kucoin.com/api/v1/market/candles"
DATA_DIR=Path("data")

def fetch_candles(symbol="BTC-USDT",interval="1hour",limit=200):
    end=int(time.time())
    start=end-limit*3600
    params={"symbol":symbol,"type":interval,"startAt":start,"endAt":end}
    response=requests.get(KUCOIN_URL,params=params,timeout=15)
    response.raise_for_status()
    row=response.json()["data"]
    df=pd.DataFrame(row,columns=["time", "open", "close", "high", "low", "volume", "turnover"])
    df["time"]=pd.to_datetime(df["time"].astype(int),unit="s")
    numeric=["open","high","low","close","volume"]
    df[numeric]=df[numeric].astype(float)
    df=df[["time"]+numeric].sort_values("time").reset_index(drop=True)
    return df
def save_candles(df,name="btc_1h.csv"):
    DATA_DIR.mkdir(exist_ok=True)
    path=DATA_DIR/name
    df.to_csv(path,index=False)
    return path
def load_candles(name="btc_1h.csv"):
    return pd.read_csv(DATA_DIR/name,parse_dates=["time"])

if __name__=="__main__":
    df = fetch_candles()
    path = save_candles(df)
    print(f"Saved {len(df)} candles to {path}")
    print(load_candles().tail())