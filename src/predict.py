import joblib
import pandas as pd

model = joblib.load("models/sales_model.pkl")

def predict_sales(
    quantity,
    unit_price,
    day,
    month,
    year,
    day_of_week
):

    data = pd.DataFrame([[

        quantity,
        unit_price,
        day,
        month,
        year,
        day_of_week

    ]], columns=[

        "Quantity",
        "UnitPrice",
        "day",
        "month",
        "year",
        "day_of_week"

    ])

    prediction = model.predict(data)

    return prediction[0]