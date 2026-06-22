import joblib
import pandas as pd
import os


# Get absolute path of model file (IMPORTANT FIX)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "..", "models", "predict_freight_model.pkl")


def load_model(model_path=MODEL_PATH):
    """
    Load trained freight cost prediction model.
    """
    with open(model_path, "rb") as f:
        model = joblib.load(f)

    return model


def predict_freight_cost(input_data):
    """
    Predict freight cost for new vendor invoices.

    Parameters
    ----------
    input_data : dict

    Returns
    -------
    pd.DataFrame with predicted freight cost
    """

    model = load_model()

    input_df = pd.DataFrame(input_data)

    input_df["Predicted_Freight"] = model.predict(input_df).round(2)

    return input_df


if __name__ == "__main__":

    # Example input
    sample_data = {
        "Dollars": [18500, 9000, 3000, 2000]
    }

    prediction = predict_freight_cost(sample_data)

    print(prediction)