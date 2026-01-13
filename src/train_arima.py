import pandas as pd
from statsmodels.tsa.arima.model import ARIMA
from sklearn.metrics import mean_squared_error
import numpy as np
import os

def load_data():
    df = pd.read_csv("data/processed/bitcoin_cleaned.csv", parse_dates=True, index_col="timestamp")
    return df

def train_arima(df):
    # ARIMA requires only the price column
    data = df["price"]

    # Train-test split (80%-20%)
    train_size = int(len(data) * 0.8)
    train, test = data[:train_size], data[train_size:]

    # ARIMA(p, d, q) = (5,1,0)
    model = ARIMA(train, order=(5, 1, 0))
    model_fit = model.fit()

    # Forecast
    forecast = model_fit.forecast(steps=len(test))

    # Evaluate
    rmse = np.sqrt(mean_squared_error(test, forecast))
    print("✔ ARIMA Model Trained Successfully")
    print("RMSE:", rmse)

    return model_fit, forecast, test

def save_model(model):
    os.makedirs("models", exist_ok=True)
    model.save("models/arima_model.pkl")
    print("✔ Model saved at: models/arima_model.pkl")

if __name__ == "__main__":
    df = load_data()
    model, forecast, test = train_arima(df)
    save_model(model)
