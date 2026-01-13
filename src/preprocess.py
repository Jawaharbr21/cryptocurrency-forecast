import pandas as pd
import os

def load_raw_data():
    file_path = "data/raw/bitcoin_price_history.csv"
    df = pd.read_csv(file_path)
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df = df.set_index("timestamp")
    return df


def preprocess_data(df, freq="1H"):
    # Resample to hourly or daily frequency
    df_resampled = df.resample(freq).mean()

    # Fill missing values
    df_resampled = df_resampled.ffill()

    return df_resampled


def save_processed_data(df):
    os.makedirs("data/processed", exist_ok=True)
    output_path = "data/processed/bitcoin_cleaned.csv"
    df.to_csv(output_path)
    print("✔ Processed data saved at:", output_path)


if __name__ == "__main__":
    # Step 1: Load
    raw_df = load_raw_data()

    # Step 2: Clean/resample
    processed_df = preprocess_data(raw_df, freq="1H")

    # Step 3: Save
    save_processed_data(processed_df)

    print(processed_df.head())
