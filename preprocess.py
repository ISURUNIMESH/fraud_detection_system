import pandas as pd

def load_data():
    return pd.read_csv("data.csv")

def split_data(df):
    X = df.drop("fraud", axis=1)
    y = df["fraud"]
    return X, y