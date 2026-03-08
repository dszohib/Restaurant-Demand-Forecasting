import joblib
from sklearn.ensemble import RandomForestRegressor

from src.data_loader import load_data
from src.preprocess import preprocess_data

df = load_data()

df = preprocess_data(df)

features = [
    "Quantity",
    "UnitPrice",
    "day",
    "month",
    "year",
    "day_of_week"
]

X = df[features]

y = df["Revenue"]

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

joblib.dump(model, "models/sales_model.pkl")

print("Model trained successfully.")