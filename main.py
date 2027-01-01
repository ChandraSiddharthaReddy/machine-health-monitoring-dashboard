"""Local Streamlit dashboard for machine sensor health monitoring."""
from pathlib import Path
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Machine Health Monitor", layout="wide")
st.title("Industrial Machine Health Monitoring")
st.caption("Educational monitoring demo — not a certified safety system.")
path = Path(__file__).with_name("machine_sensor_data.csv")
if path.exists():
    df = pd.read_csv(path)
    st.success("Loaded machine_sensor_data.csv")
else:
    rng = np.random.default_rng(31)
    n = 500
    df = pd.DataFrame({
        "timestamp": pd.date_range("2026-01-01", periods=n, freq="h"),
        "temperature_c": 65 + np.sin(np.arange(n)/24)*5 + rng.normal(0, 2, n),
        "vibration_mm_s": 2.2 + rng.normal(0, .35, n),
        "pressure_bar": 6.0 + rng.normal(0, .25, n),
        "rotational_speed_rpm": 1450 + rng.normal(0, 35, n),
    })
    df.loc[420:435, "vibration_mm_s"] += 2.0
    st.info("Showing generated demo readings. Add machine_sensor_data.csv to use your data.")

numeric = df.select_dtypes(include="number").columns.tolist()
if not numeric:
    st.error("No numeric sensor columns found.")
    st.stop()
chosen = st.selectbox("Sensor to inspect", numeric)
a, b, c = st.columns(3)
a.metric("Readings", len(df))
b.metric("Latest value", f"{df[chosen].iloc[-1]:.2f}")
c.metric("Average", f"{df[chosen].mean():.2f}")
st.subheader(f"{chosen} trend")
st.line_chart(df[chosen])
st.subheader("Sensor summary")
st.dataframe(df[numeric].describe().round(2), use_container_width=True)
st.subheader("Recent readings")
st.dataframe(df.tail(20), use_container_width=True)
