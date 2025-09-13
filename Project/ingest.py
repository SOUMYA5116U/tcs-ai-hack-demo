import pandas as pd
import os

def load_logs():
    filepath = r"C:\Users\hp\Desktop\tcs-ai-hack\data\synthetic_logs.csv"
    df = pd.read_csv(filepath)
    return df

if __name__ == "__main__":
    df = load_logs()
    print("✅ Data loaded successfully!")
    print(df.head())  # sirf first 5 rows dikhegi
