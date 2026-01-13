from pycoingecko import CoinGeckoAPI
import pandas as pd
import os

# set correct path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DATA_DIR = os.path.join(BASE_DIR, "data", "raw")
os.makedirs(RAW_DATA_DIR, exist_ok=True)

def fetch_historical_data(coin_id="bitcoin", currency="usd", days=365):
    cg = CoinGeckoAPI()

    response = cg.get_coin_market_chart_by_id(
        id=coin_id,
        vs_currency=currency,
        days=days
    )

    prices = response["prices"]
    df = pd.DataFrame(prices, columns=["timestamp", "price"])
    df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms")

    file_path = os.path.join(RAW_DATA_DIR, "bitcoin_price_history.csv")
    df.to_csv(file_path, index=False)

    return df


if __name__ == "__main__":
    df = fetch_historical_data()
    print(df.head())
    print("\n✔ File saved at:", os.path.join(RAW_DATA_DIR, "bitcoin_price_history.csv"))
