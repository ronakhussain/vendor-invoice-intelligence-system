from sklearn.ensemble import RandomForestRegressor
import joblib
import os
import pandas as pd

# example data (replace with real dataset later)
df = pd.DataFrame({
    "Dollars": [18500, 9000, 3000, 2000],
    "Freight": [200, 120, 40, 25]
})

X = df[["Dollars"]]
y = df["Freight"]

model = RandomForestRegressor(random_state=42)
model.fit(X, y)

os.makedirs("../models", exist_ok=True)

joblib.dump(model, "../models/predict_freight_model.pkl")

print("Freight model saved!")