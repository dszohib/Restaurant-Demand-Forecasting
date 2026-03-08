import pandas as pd

def load_data():

    df = pd.read_csv(
        "data/ecommerce.csv",
        encoding="ISO-8859-1"
    )

    return df