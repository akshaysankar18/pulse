import requests
from datetime import date

def get_weather(city="Thiruvananthapuram"):
    try:
        url = f"https://wttr.in/{city}?format=3"
        response = requests.get(url, timeout=10)
        return response.text.strip()
    except:
        return "Weather unavailable"

def get_quote():
    try:
        response = requests.get("https://zenquotes.io/api/random", timeout=10)
        data = response.json()
        return f'"{data[0]["q"]}" - {data[0]["a"]}'
    except:
        return "Quote unavailable"

def build_summary():
    today = date.today()

    return f"""
PULSE DAILY SUMMARY
===================

Date: {today}

Weather:
{get_weather()}

Quote:
{get_quote()}
"""

def run():
    summary = build_summary()

    print(summary)

    with open("daily_summary.txt", "w", encoding="utf-8") as f:
        f.write(summary)

if __name__ == "__main__":
    run()