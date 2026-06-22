import joblib
from pathlib import Path

from data_preprocessing import (
    load_vendor_invoice_data,
    prepare_features,
    split_data
)

from model_evalution import (
    train_linear_regression,
    train_decision_tree,
    train_random_forest,
    evaluate_model
)


def main():

    # Base directory of the current file
    base_dir = Path(__file__).resolve().parent

    # Path to inventory.db
    db_path = base_dir.parent / "data" / "inventory.db"

    # Create models directory if it doesn't exist
    model_dir = base_dir / "models"
    model_dir.mkdir(exist_ok=True)

    # Load data
    df = load_vendor_invoice_data(db_path)

    # Prepare features and target
    x, y = prepare_features(df)

    # Split data
    x_train, x_test, y_train, y_test = split_data(
        x,
        y,
        test_size=0.2,
        random_state=42
    )

    # Train models
    lr_model = train_linear_regression(x_train, y_train)

    dt_model = train_decision_tree(
        x_train,
        y_train,
        max_depth=5
    )

    rf_model = train_random_forest(
        x_train,
        y_train,
        max_depth=6
    )

    # Evaluate models
    results = []

    results.append(
        evaluate_model(
            lr_model,
            x_test,
            y_test,
            "Linear Regression"
        )
    )

    results.append(
        evaluate_model(
            dt_model,
            x_test,
            y_test,
            "Decision Tree Regression"
        )
    )

    results.append(
        evaluate_model(
            rf_model,
            x_test,
            y_test,
            "Random Forest Regression"
        )
    )

    # Select best model (lowest MAE)
    best_model_info = min(results, key=lambda x: x["mae"])

    best_model_name = best_model_info["model_name"]

    best_model = {
        "Linear Regression": lr_model,
        "Decision Tree Regression": dt_model,
        "Random Forest Regression": rf_model
    }[best_model_name]

    # Save best model
    model_path = model_dir / "predict_freight_model.pkl"

    joblib.dump(best_model, model_path)

    print("\nBest model saved successfully!")
    print(f"Best model : {best_model_name}")
    print(f"Model path : {model_path}")


if __name__ == "__main__":
    main()