import pandas as pd

def preprocess_data(df):

    df = df.dropna(subset=["CustomerID"])

    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

    df["Revenue"] = df["Quantity"] * df["UnitPrice"]

    df["day"] = df["InvoiceDate"].dt.day
    df["month"] = df["InvoiceDate"].dt.month
    df["year"] = df["InvoiceDate"].dt.year
    df["day_of_week"] = df["InvoiceDate"].dt.dayofweek

    return df