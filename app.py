
import streamlit as st
import pandas as pd
import plotly.express as px
import joblib

st.set_page_config(page_title="FloodGuard AI", page_icon="🌧️", layout="wide")

st.title("🌧️ FloodGuard AI")
st.subheader("Rainfall Analysis Dashboard – KPK, Pakistan")

df = pd.read_csv("rainfall_clusters.csv")

model = joblib.load("floodguard_model.pkl")
scaler = joblib.load("scaler.pkl")

col1, col2, col3 = st.columns(3)

col1.metric("Total Locations", len(df))
col2.metric("Highest Average Rainfall", f"{df['mean_rainfall'].max():.2f} mm/day")
col3.metric("Highest Maximum Rainfall", f"{df['max_rainfall'].max():.2f} mm/day")

st.write("### Rainfall Cluster Distribution")
st.bar_chart(df["rainfall_cluster"].value_counts().sort_index())

st.write("### Interactive KPK Rainfall Map")

df["cluster_name"] = df["rainfall_cluster"].map({
    1: "Low Rainfall",
    0: "Moderate Rainfall",
    2: "High Rainfall"
})

fig = px.scatter_map(
    df,
    lat="lat",
    lon="lon",
    color="cluster_name",
    color_discrete_map={
        "Low Rainfall": "green",
        "Moderate Rainfall": "yellow",
        "High Rainfall": "red"
    },
    size="mean_rainfall",
    hover_data=["mean_rainfall", "max_rainfall", "total_rainfall"],
    zoom=5,
    height=600,
    map_style="open-street-map"
)

st.plotly_chart(fig, use_container_width=True)

st.write("### Highest Rainfall Locations")
st.dataframe(df.sort_values("max_rainfall", ascending=False).head(10))

st.divider()

st.write("## 🌧️ Rainfall Pattern Classifier")
st.write("Enter rainfall statistics for a location over the same 31-day period.")

mean_rainfall = st.number_input("Average Daily Rainfall (mm/day)", min_value=0.0, value=4.0)
max_rainfall = st.number_input("Maximum Daily Rainfall (mm/day)", min_value=0.0, value=30.0)
total_rainfall = st.number_input("Total Rainfall (sum of daily values)", min_value=0.0, value=120.0)

if st.button("Analyze Rainfall"):
    if max_rainfall < mean_rainfall or total_rainfall < max_rainfall:
        st.error("Please check your values. Maximum and total rainfall should not be less than average rainfall.")
    else:
        new_data = pd.DataFrame([[
            mean_rainfall,
            max_rainfall,
            total_rainfall
        ]], columns=["mean_rainfall", "max_rainfall", "total_rainfall"])

        scaled_data = scaler.transform(new_data)
        prediction = model.predict(scaled_data)[0]

        cluster_names = {
            1: "Low Rainfall",
            0: "Moderate Rainfall",
            2: "High Rainfall"
        }

        st.success("Rainfall Analysis Completed!")
        st.subheader(cluster_names[prediction])
        st.write("Predicted rainfall pattern cluster:", prediction)
        st.warning("This is a rainfall-pattern classification, not a verified flood prediction.")

st.caption("Data Source: NASA GPM IMERG | Study period: August 2022 | Rainfall clusters are not confirmed flood-risk zones.")

