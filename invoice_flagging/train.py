from data_preprocessing import (
    load_invoice_data,
    apply_labels,
    split_data,
    scale_features
)

from modeling_evalution import (
    train_random_forest,
    evaluate_classifier
)

import os
import joblib


FEATURES = [
    "invoice_quantity",
    "invoice_dollars",
    "Freight",
    "total_item_quantity",
    "total_item_dollars"
]

TARGET = "flag_invoice"


def main():

    # Load data
    df = load_invoice_data()

    # Apply labels
    df = apply_labels(df)

    # Split data
    x_train, x_test, y_train, y_test = split_data(
        df,
        FEATURES,
        TARGET
    )

    # Scale features (not needed for Random Forest, but kept for consistency)
    x_train_scaled, x_test_scaled = scale_features(
        x_train,
        x_test
    )

    # Train model
    grid_search = train_random_forest(
        x_train,
        y_train
    )

    # Evaluate model
    evaluate_classifier(
        grid_search.best_estimator_,
        x_test,
        y_test,
        "Random Forest Classifier"
    )

    # Create models folder
    os.makedirs("../models", exist_ok=True)

    # Save best model
    joblib.dump(
        grid_search.best_estimator_,
        "../models/predict_flag_invoice.pkl"
    )


if __name__ == "__main__":
    main()