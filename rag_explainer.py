import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def retrieve_context(data):
    return f"""
    Current Price: {data['current']['price_usd']}
    Trend: {data['insights']['trend']}
    Average Price: {data['insights']['average_price']}
    Signal: {data['signal']}
    Alerts: {', '.join(data.get('alerts', []))}
    """


def generate_explanation(data, language="English"):
    context = retrieve_context(data)

    if language == "Tamil":
        prompt = f"""
        கீழே உள்ள crypto market data-ஐ மிகவும் தெளிவாகவும் சுருக்கமாகவும் explain செய்யவும்.

        STRICT RULES:
        - தமிழ் + technical English terms மட்டும் (Price, Trend, Signal)
        - ஒவ்வொரு point அதிகபட்சம் 2 lines மட்டும்
        - நீளமான paragraph எழுதக்கூடாது
        - repeat செய்யக்கூடாது
        - clear meaning இருக்க வேண்டும்

        FORMAT:
        1. Current Price:
        2. Trend:
        3. Average Price:
        4. Signal:
        5. Alerts:

        Data:
        {context}
        """

    else:
        prompt = f"""
        Explain this crypto data in a simple way.

        Rules:
        - Keep it short
        - No long paragraphs
        - Clear explanation

        Format:
        1. Current Price
        2. Trend
        3. Average Price
        4. Signal
        5. Alerts

        Data:
        {context}
        """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


def get_explanation(language="English"):
    response = requests.get("http://127.0.0.1:8000/market")
    data = response.json()

    if "error" in data:
        return f"API Error: {data['error']}"

    return generate_explanation(data, language)