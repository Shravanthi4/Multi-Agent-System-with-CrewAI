"""Reusable preprocessing pipeline for the sample market demand dataset."""
from pathlib import Path
import pandas as pd
from sklearn.preprocessing import StandardScaler


def preprocess(df):
    """
    Clean the market dataset, engineer features, scale numerics,
    and return features X and the meaningful market_demand target y.
    """
    df = df.copy()
    df = df.drop(columns=["synthetic"], errors="ignore")
    df = df.loc[:, df.isnull().mean() <= 0.40]
    for col in df.select_dtypes(include="number").columns:
        df[col] = df[col].fillna(df[col].median())
    for col in df.select_dtypes(include=["object", "category"]).columns:
        if col != "market_demand":
            df[col] = df[col].fillna("Unknown")
    df["competitive_pressure"] = df["competitor_strength"] * df["company_count"]
    df["value_index"] = df["adoption_score"] + df["customer_satisfaction"] - df["price_index"]
    y = df.pop("market_demand")
    X = pd.get_dummies(df, columns=df.select_dtypes(include=["object", "category"]).columns, drop_first=True)
    numeric = X.select_dtypes(include="number").columns
    X[numeric] = StandardScaler().fit_transform(X[numeric])
    return X, y


if __name__ == "__main__":
    source = Path(__file__).parents[1] / "data" / "cleaned_dataset.csv"
    df = pd.read_csv(source)
    X, y = preprocess(df)
    print(f"Processed shape: X={X.shape}, y={y.shape}")
