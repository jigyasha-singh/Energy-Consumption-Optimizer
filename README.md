⚡ Energy Consumption Optimiser
🚀 Live Dashboard

Explore the deployed application here:

👉 "Energy Consumption Optimizer – Live Dashboard" (https://energy-consumption-optimizer.streamlit.app/)

Machine Learning Based Household Electricity Consumption Prediction and Optimisation

An end-to-end Machine Learning project that analyses household electricity consumption, predicts next-hour energy usage, detects unusual consumption patterns, and generates energy optimisation recommendations through an interactive Streamlit dashboard.

---

📌 Project Overview

Energy Consumption Optimiser is designed to understand household electricity consumption patterns using historical energy data and Machine Learning techniques.

The project combines Exploratory Data Analysis (EDA), Feature Engineering, Predictive Modelling, Anomaly Detection, and an interactive dashboard to support better energy monitoring and consumption management.

🎯 Project Objectives

- Analyse historical household electricity consumption.
- Identify hourly, daily, weekly, and monthly consumption patterns.
- Predict next-hour electricity consumption.
- Detect unusual electricity consumption patterns.
- Identify high-consumption hours.
- Generate practical energy optimisation recommendations.
- Visualise insights through an interactive dashboard.

📂 Project Structure

Energy-Consumption-Optimiser/
│
├── data/
│   ├── raw/
│   │   └── household_power_consumption.txt
│   └── processed/
│       └── feature_engineered_data.csv
│
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_eda.ipynb
│   ├── 03_feature_engineering.ipynb
│   └── 04_model_building.ipynb
│
├── src/
│   ├── preprocessing/
│   │   └── feature_builder.py
│   ├── models/
│   │   └── predictor.py
│   ├── optimisation/
│   │   └── recommendation_engine.py
│   └── evaluation/
│       └── model_evaluator.py
│
├── models/
│   ├── extra_trees_model.pkl
│   └── model_features.pkl
│
├── reports/
│
├── app/
│   └── streamlit_app.py
│
├── README.md
└── requirements.txt

📊 Dataset

Dataset Name: Individual Household Electric Power Consumption

Source: UCI Machine Learning Repository

The dataset contains household electricity consumption measurements collected over several years.

Important Features

- "Global_active_power"
- "Global_reactive_power"
- "Voltage"
- "Global_intensity"
- "Sub_metering_1"
- "Sub_metering_2"
- "Sub_metering_3"

Data Processing

- Handled missing values.
- Checked duplicate records.
- Converted date and time into datetime format.
- Sorted observations chronologically.
- Aggregated consumption data into hourly intervals.

Final cleaned dataset contained approximately 2.05 million records.

🔍 Exploratory Data Analysis (EDA)

Performed detailed analysis to understand household electricity consumption patterns.

Analysis Performed

- Missing value analysis.
- Consumption distribution analysis.
- Hourly and daily consumption trends.
- Monthly and yearly consumption patterns.
- Weekday vs weekend comparison.
- Correlation analysis.
- Sub-metering analysis.
- Rolling average analysis.
- Peak consumption identification.

Key Insights

- Average active power consumption was approximately 1.09 kW.
- Weekend consumption was higher than weekday consumption in the analysed dataset.
- 8 PM showed the highest average hourly consumption.
- Sub-metering 3 had the highest average reading among the three sub-metering channels.

⚙️ Feature Engineering

Created meaningful features to improve predictive performance.

Features Created

Time-based Features

- Hour
- DayOfWeek
- Month
- IsWeekend

Cyclic Features

- Hour_sin
- Hour_cos
- Month_sin
- Month_cos

Lag Features

- Consumption_Lag_1
- Consumption_Lag_2
- Consumption_Lag_3

Rolling Features

- Rolling_Mean_3H
- Rolling_Mean_6H

The final modelling dataset contained 34,114 rows and 21 columns, including the target variable.

Target Variable: "Next_Hour_Consumption"

🤖 Machine Learning Models

Multiple regression algorithms were implemented and evaluated.

Algorithms Used

1. Persistence Baseline
2. Linear Regression
3. Ridge Regression
4. Random Forest Regressor
5. Gradient Boosting Regressor
6. Extra Trees Regressor

Model Performance Comparison

Model| MAE| RMSE| R² Score
Extra Trees| 0.3195| 0.4626| 0.6134
Random Forest| 0.3201| 0.4671| 0.6058
Gradient Boosting| 0.3409| 0.4792| 0.5851
Ridge Regression| 0.3820| 0.5287| 0.4949
Linear Regression| 0.3821| 0.5288| 0.4949
Persistence Baseline| 0.3970| 0.6028| 0.3435

Best Performing Model: Extra Trees Regressor

<escape>R² Score: 0.6134</escape>

- MAE: 0.3195
- RMSE: 0.4626
- R² Score: 0.6134

The Extra Trees model achieved the best overall performance among the evaluated models on the chronological test set.

Time Series Cross-Validation was also performed to examine model consistency across different time periods.

🚨 Anomaly Detection

Isolation Forest was implemented to identify unusual electricity consumption patterns.

Implementation

- Used Isolation Forest algorithm.
- Set contamination parameter to 0.02.
- Analysed consumption and electrical measurement features.
- Identified unusual records.
- Generated anomaly reports and review recommendations.

Detected anomalies are saved in the reports directory.

💡 Energy Optimisation and Recommendations

The recommendation engine generates suggestions based on predicted consumption and historical usage patterns.

Examples:

- Review unusually high predicted consumption.
- Monitor simultaneous appliance usage during morning peak hours.
- Consider shifting flexible electricity usage away from evening peak periods.
- Continue monitoring consumption patterns.

Savings estimates are illustrative and are not measured or guaranteed electricity savings.

🖥️ Interactive Streamlit Dashboard

The project includes an interactive dashboard developed using Streamlit.

Dashboard Features

- Next-hour electricity consumption prediction.
- Historical consumption visualisation.
- Anomaly detection results.
- Anomaly distribution chart.
- Peak-hour consumption analysis.
- Energy savings estimation.
- Model performance metrics.
- Downloadable anomaly report.

🛠️ Technologies and Libraries

Technology| Purpose
Python| Core programming language
Pandas| Data manipulation
NumPy| Numerical operations
Matplotlib| Data visualisation
Seaborn| Statistical visualisation
Scikit-learn| Machine Learning
Joblib| Model persistence
Streamlit| Interactive dashboard
Jupyter Notebook| Experimentation and analysis

▶️ Installation and Usage

1. Clone the Repository

git clone https://github.com/jigyasha-singh/Energy-Consumption-Optimiser.git

2. Navigate to the Project Directory

cd Energy-Consumption-Optimiser

3. Install Dependencies

pip install -r requirements.txt

4. Run the Application

python -m streamlit run app/streamlit_app.py

The Streamlit dashboard will open in your browser.

⚠️ Limitations

- Predictions are based on historical household electricity consumption data.
- The current application does not use a live smart-meter data stream.
- Anomaly detection depends on the selected contamination parameter.
- Actual energy savings depend on household usage behaviour and cannot be guaranteed by illustrative estimates.

🚀 Future Enhancements

- Real-time smart-meter integration.
- Advanced time-series forecasting.
- Appliance-level consumption analysis.
- Improved anomaly detection techniques.
- Personalised energy optimisation recommendations.
- Integration with IoT-based energy monitoring systems.

👩‍💻 Author

Jigyasha Singh

GitHub: "jigyasha-singh" (https://github.com/jigyasha-singh)

---

⭐ If you find this project interesting, feel free to explore the repository!

Built with Python and Machine Learning to make household energy consumption analysis smarter.