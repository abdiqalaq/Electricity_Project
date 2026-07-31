import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Germany Electricity Demand Dashboard",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ Germany Electricity Demand Forecasting Dashboard")

df = pd.read_csv("owid-energy-data.csv")

# Filter Germany
df = df[df["country"] == "Germany"]

df = df[
    [
        "year",
        "electricity_demand",
        "electricity_generation",
        "primary_energy_consumption",
        "renewables_consumption",
        "coal_consumption",
        "gas_consumption"
    ]
]

df = df.dropna()

df["year"] = pd.to_datetime(df["year"], format="%Y")


st.sidebar.title("Filters")

start = st.sidebar.slider(
    "Start Year",
    int(df.year.dt.year.min()),
    int(df.year.dt.year.max()),
    int(df.year.dt.year.min())
)

end = st.sidebar.slider(
    "End Year",
    int(df.year.dt.year.min()),
    int(df.year.dt.year.max()),
    int(df.year.dt.year.max())
)

filtered = df[
    (df.year.dt.year >= start) &
    (df.year.dt.year <= end)
]


c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Average Demand",
    round(filtered["electricity_demand"].mean(), 2)
)

c2.metric(
    "Maximum Demand",
    round(filtered["electricity_demand"].max(), 2)
)

c3.metric(
    "Minimum Demand",
    round(filtered["electricity_demand"].min(), 2)
)

c4.metric(
    "Observations",
    len(filtered)
)

st.subheader("Electricity Demand Over Time")

fig = px.line(
    filtered,
    x="year",
    y="electricity_demand",
    markers=True,
    title="Germany Electricity Demand"
)

st.plotly_chart(fig, use_container_width=True)


st.subheader("Electricity Generation Over Time")

fig = px.line(
    filtered,
    x="year",
    y="electricity_generation",
    markers=True,
    title="Germany Electricity Generation"
)

st.plotly_chart(fig, use_container_width=True)


st.subheader("Correlation Heatmap")

corr = filtered.drop(columns="year").corr(numeric_only=True)

fig = px.imshow(
    corr,
    text_auto=True,
    color_continuous_scale="RdBu_r"
)

st.plotly_chart(fig, use_container_width=True)


st.subheader("Model Performance Comparison")

results = pd.DataFrame({
    "Model": ["ARIMA", "Linear Regression", "Random Forest"],
    "MAE": [20.08, 6.18, 11.23],
    "RMSE": [25.22, 7.96, 14.49],
    "R²": ["-", 0.906, 0.688]
})

results = pd.DataFrame({
    "Model": ["ARIMA", "Linear Regression", "Random Forest"],
    "MAE": [20.08, 6.18, 11.23],
    "RMSE": [25.22, 7.96, 14.49],
    "R²": ["-", 0.906, 0.688]
})

st.dataframe(results, use_container_width=True)