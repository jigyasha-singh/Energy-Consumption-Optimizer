import numpy as np
import pandas as pd

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)


def evaluate_model(y_actual, y_predicted):
    mae = mean_absolute_error(y_actual, y_predicted)
    rmse = np.sqrt(mean_squared_error(y_actual, y_predicted))
    r2 = r2_score(y_actual, y_predicted)

    results = {
        "MAE": float(mae),
        "RMSE": float(rmse),
        "R2_Score": float(r2)
    }

    return results


def display_evaluation(results):
    print("\nModel Evaluation Results")
    print("-" * 35)

    for metric, value in results.items():
        print(f"{metric}: {value:.4f}")