import time
import pandas as pd
import requests

KUCOIN_URL="https://api.kucoin.com/api/v1/market/candles"

def feth_candles(symbol="BTC-USDT",interval="1hour",limit=200):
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
if __name__=="__main__":
    print(feth_candles().tail())