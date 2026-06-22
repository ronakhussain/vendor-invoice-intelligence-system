import joblib
import pandas as pd
import os

# -----------------------------
# Model path (safe)
# -----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "..", "models", "predict_flag_invoice.pkl")


def load_model(model_path=MODEL_PATH):
    """
    Load trained classifier model.
    """
    with open(model_path, "rb") as f:
        model = joblib.load(f)

    return model


def predict_invoice_flag(input_data):
    """
    Predict invoice flag for new vendor invoices.

    Parameters
    ----------
    input_data : dict

    Returns
    -------
    pd.DataFrame with predicted flag
    """

    model = load_model()

    input_df = pd.DataFrame(input_data)

    input_df["Predicted_Flag"] = model.predict(input_df)

    return input_df


if __name__ == "__main__":

    # Example input
    sample_data = {
        "invoice_quantity": [10, 20],
        "invoice_dollars": [5000, 15000],
        "Freight": [120, 300],
        "total_item_quantity": [9, 18],
        "total_item_dollars": [4900, 14800]
    }

    result = predict_invoice_flag(sample_data)

    print(result)