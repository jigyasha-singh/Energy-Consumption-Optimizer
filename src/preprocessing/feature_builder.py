
import pandas as pd
import numpy as np


def build_features(df):
    df = df.copy()

    if not isinstance(df.index, pd.DatetimeIndex):
        df.index = pd.to_datetime(df.index)

    df = df.sort_index()

    # Calendar features
    df["Hour"] = df.index.hour
    df["DayOfWeek"] = df.index.dayofweek
    df["Month"] = df.index.month
    df["IsWeekend"] = (df["DayOfWeek"] >= 5).astype(int)

    # Cyclic encoding
    df["Hour_sin"] = np.sin(2 * np.pi * df["Hour"] / 24)
    df["Hour_cos"] = np.cos(2 * np.pi * df["Hour"] / 24)
    df["Month_sin"] = np.sin(2 * np.pi * df["Month"] / 12)
    df["Month_cos"] = np.cos(2 * np.pi * df["Month"] / 12)

    # Exact hourly lag features
    for lag in [1, 2, 3]:
        previous_time = df.index - pd.Timedelta(hours=lag)
        df[f"Consumption_Lag_{lag}"] = (
            df["Global_active_power"].reindex(previous_time).to_numpy()
        )

    # Rolling features
    df["Rolling_Mean_3H"] = (
        df["Global_active_power"].rolling(3, min_periods=3).mean()
    )

    df["Rolling_Mean_6H"] = (
        df["Global_active_power"].rolling(6, min_periods=6).mean()
    )

    return df