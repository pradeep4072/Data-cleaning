import streamlit as st # type: ignore
import pandas as pd
import plotly.express as px # type: ignore

st.set_page_config(page_title="Data Cleaning Dashboard", layout="wide")

st.title("📊 Data Cleaning & Reporting Automation Dashboard")

# =========================
# 📁 FILE PATH
# =========================
file_path = r"C:\Users\Vignesh\OneDrive\Pictures\Desktop\data project\data.csv"

# =========================
# 📥 LOAD DATASET (SAFE)
# =========================
df = pd.read_csv(file_path, encoding="latin1")

st.subheader("🔹 Raw Data")
st.dataframe(df.head())

# =========================
# 🧹 CLEANING (FIXED)
# =========================

df = df.drop_duplicates()

for col in df.columns:
    if df[col].dtype in ["int64", "float64"]:
        df[col] = df[col].fillna(df[col].mean())
    else:
        df[col] = df[col].fillna(df[col].mode()[0])

text_cols = df.select_dtypes(include="object").columns
df[text_cols] = df[text_cols].apply(lambda x: x.str.strip().str.lower())

st.subheader("✅ Cleaned Data")
st.dataframe(df.head())

# =========================
# 📌 KPIs
# =========================
st.subheader("📌 Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Rows", df.shape[0])
col2.metric("Columns", df.shape[1])
col3.metric("Missing Values", df.isnull().sum().sum())

# =========================
# 📊 VISUALIZATION
# =========================
st.subheader("📊 Visualization")

num_cols = df.select_dtypes(include=["int64", "float64"]).columns

if len(num_cols) > 0:
    selected_col = st.selectbox("Select Column", num_cols)

    fig = px.histogram(df, x=selected_col)
    st.plotly_chart(fig)
else:
    st.warning("No numeric columns found")

# =========================
# ⬇ DOWNLOAD
# =========================
csv = df.to_csv(index=False)

st.download_button(
    "⬇ Download Cleaned Data",
    csv,
    "cleaned_data.csv",
    "text/csv"
)