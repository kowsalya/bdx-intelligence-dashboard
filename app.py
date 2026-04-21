import streamlit as st
import requests
from rag_explainer import get_explanation

st.set_page_config(page_title="BDX Dashboard", layout="wide")

st.title("📊 BDX Intelligence Dashboard")

language = st.selectbox("🌐 Choose Language", ["English", "Tamil"])

API_URL = "http://127.0.0.1:8000/market"


@st.cache_data(ttl=60)
def get_data():
    response = requests.get(API_URL)
    return response.json()


data = get_data()

if "error" in data:
    st.error(data["error"])
    st.stop()

st.subheader("📈 Current Market")

col1, col2, col3 = st.columns(3)
col1.metric("Price (USD)", data["current"]["price_usd"])
col2.metric("Price (INR)", data["current"]["price_inr"])
col3.metric("24h Change", f"{data['current']['change_24h']} %")

st.subheader("📊 Insights")

col4, col5, col6 = st.columns(3)
col4.metric("Highest", data["insights"]["highest_price"])
col5.metric("Lowest", data["insights"]["lowest_price"])
col6.metric("Average", data["insights"]["average_price"])

st.subheader("🚦 Trading Signal")

if data["signal"] == "BUY":
    st.success("BUY 🟢")
elif data["signal"] == "SELL":
    st.error("SELL 🔴")
else:
    st.warning("HOLD ⚠️")

st.subheader("🚨 Alerts")

for alert in data.get("alerts", []):
    st.error(alert)

st.subheader("🧠 AI Explanation")

if st.button("Generate AI Explanation"):
    explanation = get_explanation(language)
    st.markdown(explanation)