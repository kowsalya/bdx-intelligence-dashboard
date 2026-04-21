from fastapi import FastAPI
from collectors.price_collector import (
    fetch_bdx_price,
    fetch_price_history,
    analyze_data,
    generate_signal,
    generate_alert
)

app = FastAPI()


@app.get("/")
def home():
    return {"message": "BDX Intelligence API Running"}


@app.get("/market")
def get_market_data():
    try:
        current = fetch_bdx_price()
        history = fetch_price_history(30)

        insights = analyze_data(history)
        signal = generate_signal(insights, current["price_usd"])
        alerts = generate_alert(insights, current["price_usd"])

        return {
            "current": current,
            "insights": insights,
            "signal": signal,
            "alerts": alerts
        }

    except Exception as e:
        return {"error": str(e)}