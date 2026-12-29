import streamlit as st
import pandas as pd
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(PROJECT_ROOT))

from src.models.predictor import predict_next_hour
from src.optimisation.recommendation_engine import generate_recommendations

st.set_page_config(
    page_title="Energy Consumption Optimiser",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ Energy Consumption Optimiser")
st.write("Predict household electricity consumption and explore energy-saving insights.")

DATA_PATH = PROJECT_ROOT / "data" / "processed" / "feature_engineered_data.csv"

@st.cache_data
def load_data():
    return pd.read_csv(
        DATA_PATH,
        index_col="DateTime",
        parse_dates=True
    )

try:
    df = load_data()

    latest_row = df.iloc[-1]
    input_data = df.drop(columns=["Next_Hour_Consumption"]).iloc[-1].to_dict()

    prediction = predict_next_hour(input_data)

    average_consumption = df["Global_active_power"].mean()
    prediction_hour = (df.index[-1].hour + 1) % 24

    st.success("Trained Extra Trees model loaded successfully!")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Predicted Next-Hour Consumption", f"{prediction:.4f} kW")

    with col2:
        st.metric("Historical Average Consumption", f"{average_consumption:.4f} kW")

    with col3:
        st.metric("Prediction Hour", f"{prediction_hour:02d}:00")

    st.subheader("Energy Consumption Insight")

    if prediction > average_consumption * 1.5:
        st.warning("Predicted consumption is unusually high compared with the historical average.")
    else:
        st.info("Predicted consumption is within the comparison range.")

    st.subheader("Energy Saving Recommendations")

    recommendations = generate_recommendations(
        hour=prediction_hour,
        predicted_consumption=prediction,
        average_consumption=average_consumption
    )

    for recommendation in recommendations:
        st.write("💡", recommendation)

    st.subheader("Historical Consumption")

    st.line_chart(df["Global_active_power"].tail(48))
    # Anomaly Detection Dashboard
    st.subheader("🔍 Anomaly Detection")

    ANOMALY_PATH = (
        PROJECT_ROOT / "reports" / "anomaly_results.csv"
    )

    anomaly_df = pd.read_csv(
        ANOMALY_PATH,
        index_col="DateTime",
        parse_dates=True
    )

    anomaly_count = (
        anomaly_df["Anomaly_Status"] == "Anomaly"
    ).sum()

    normal_count = (
        anomaly_df["Anomaly_Status"] == "Normal"
    ).sum()

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Normal Readings", int(normal_count))

    with col2:
        st.metric("Detected Anomalies", int(anomaly_count))

    st.write("**Unusual Consumption Records**")

    unusual_records = anomaly_df[
        anomaly_df["Anomaly_Status"] == "Anomaly"
    ]

    st.dataframe(unusual_records.tail(10))
    st.subheader("📥 Download Anomaly Report")

    csv_data = unusual_records.to_csv().encode("utf-8")

    st.download_button(
        label="Download Anomaly Report",
        data=csv_data,
        file_name="energy_anomaly_report.csv",
        mime="text/csv"
    )
    st.subheader("Anomaly Distribution")

    anomaly_summary = pd.DataFrame({
        "Status": ["Normal", "Anomaly"],
        "Count": [normal_count, anomaly_count]
    })

    st.bar_chart(
        anomaly_summary.set_index("Status")
    )
# Peak Hour Analysis
    st.subheader("⚡ Peak-Hour Analysis")

    hourly_consumption = (
        df.groupby(df.index.hour)["Global_active_power"]
        .mean()
    )

    peak_hour = hourly_consumption.idxmax()
    peak_consumption = hourly_consumption.max()

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Peak Consumption Hour", f"{peak_hour:02d}:00")

    with col2:
        st.metric("Highest Average Consumption", f"{peak_consumption:.4f} kW")

    st.write("Average Consumption by Hour")
    st.bar_chart(hourly_consumption)

    st.write("Peak Hours Identified")

    peak_hours = hourly_consumption[
        hourly_consumption > hourly_consumption.mean()
    ]

    st.dataframe(
        peak_hours.rename("Average Consumption (kW)").to_frame()
    )
    # Savings Estimation
    st.subheader("💰 Estimated Energy Saving Potential")

    reduction_percentage = 10

    average_peak_consumption = peak_hours.mean()

    estimated_reduction = (
        average_peak_consumption * reduction_percentage / 100
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Assumed Reduction",
            f"{reduction_percentage}%"
        )

    with col2:
        st.metric(
            "Estimated Demand Reduction",
            f"{estimated_reduction:.4f} kW"
        )

    st.info(
        "This is an illustrative estimate assuming a 10% "
        "reduction in average peak-hour demand. "
        "Actual energy savings depend on household usage."
    )
    # Model Performance
    st.subheader("📊 Model Performance Metrics")

    metric_col1, metric_col2, metric_col3 = st.columns(3)

    with metric_col1:
        st.metric("MAE", "0.3195")

    with metric_col2:
        st.metric("RMSE", "0.4626")

    with metric_col3:
        st.metric("R² Score", "0.6134")

    st.caption(
        "Metrics are based on the chronological test-set evaluation "
        "of the Extra Trees model."
    )
    if not unusual_records.empty:
        st.line_chart(
            unusual_records["Global_active_power"]
        )

    st.caption(
        "Prediction is based on the final historical dataset record. "
        "It is not a live household reading."
    )

except Exception as error:
    st.error(f"Unable to load the prediction: {error}")
   