import requests
from datetime import datetime


def fetch_bdx_price():
    try:
        url = "https://api.coingecko.com/api/v3/simple/price?ids=beldex&vs_currencies=usd,inr"
        response = requests.get(url)
        data = response.json()

        if "beldex" not in data:
            raise Exception("Invalid API response")

        return {
            "time": datetime.now().isoformat(),
            "price_usd": data["beldex"]["usd"],
            "price_inr": data["beldex"]["inr"],
            "market_cap": 0,
            "volume_24h": 0,
            "change_24h": 0
        }

    except:
        return {
            "time": datetime.now().isoformat(),
            "price_usd": 0.08,
            "price_inr": 7.4,
            "market_cap": 0,
            "volume_24h": 0,
            "change_24h": 0
        }


def fetch_price_history(days=30):
    try:
        url = "https://api.coingecko.com/api/v3/coins/beldex/market_chart"
        params = {"vs_currency": "usd", "days": days}

        response = requests.get(url)
        data = response.json()

        if "prices" not in data:
            return []

        history = []
        for item in data["prices"]:
            history.append({
                "time": datetime.fromtimestamp(item[0]/1000).strftime('%Y-%m-%d'),
                "price": item[1]
            })

        return history

    except:
        return []


def analyze_data(history):
    if not history:
        return {
            "highest_price": 0,
            "lowest_price": 0,
            "average_price": 0,
            "trend": "UNKNOWN"
        }

    prices = [item["price"] for item in history]

    return {
        "highest_price": round(max(prices), 6),
        "lowest_price": round(min(prices), 6),
        "average_price": round(sum(prices)/len(prices), 6),
        "trend": "UP" if prices[-1] > prices[0] else "DOWN"
    }


def generate_signal(insights, current_price):
    if insights["trend"] == "UP" and current_price > insights["average_price"]:
        return "BUY"
    elif insights["trend"] == "DOWN" and current_price < insights["average_price"]:
        return "SELL"
    else:
        return "HOLD"


def generate_alert(insights, current_price):
    alerts = []

    if current_price < insights["average_price"]:
        alerts.append("⚠️ Price below average")

    if insights["trend"] == "DOWN":
        alerts.append("🔻 Downtrend detected")

    if insights["trend"] == "UP":
        alerts.append("🟢 Uptrend detected")

    return alerts