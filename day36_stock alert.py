import requests
from twilio.rest import Client

# ------------------------- CONFIG -------------------------
STOCK = "TSLA"  # Tesla as an example
COMPANY_NAME = "Tesla Inc"

ALPHA_VANTAGE_API_KEY = "YOUR_ALPHA_VANTAGE_API_KEY"
NEWS_API_KEY = "YOUR_NEWS_API_KEY"
TWILIO_SID = "YOUR_TWILIO_ACCOUNT_SID"
TWILIO_AUTH_TOKEN = "YOUR_TWILIO_AUTH_TOKEN"
TWILIO_PHONE_NUMBER = "YOUR_TWILIO_PHONE_NUMBER"
MY_PHONE_NUMBER = "YOUR_PHONE_NUMBER"

# ------------------------- STEP 1: STOCK PRICE -------------------------
STOCK_ENDPOINT = "https://www.alphavantage.co/query"

stock_params = {
    "function": "TIME_SERIES_DAILY",
    "symbol": STOCK,
    "apikey": ALPHA_VANTAGE_API_KEY,
}

response = requests.get(STOCK_ENDPOINT, params=stock_params)
response.raise_for_status()
data = response.json()["Time Series (Daily)"]

# Convert dictionary to list
data_list = [value for (key, value) in data.items()]
yesterday_data = data_list[0]
day_before_yesterday_data = data_list[1]

yesterday_close = float(yesterday_data["4. close"])
day_before_close = float(day_before_yesterday_data["4. close"])

# Calculate percentage difference
diff = yesterday_close - day_before_close
up_down = "🔺" if diff > 0 else "🔻"
percent_diff = round((diff / day_before_close) * 100, 2)

print(f"{STOCK}: {up_down}{percent_diff}%")

# ------------------------- STEP 2: GET NEWS -------------------------
if abs(percent_diff) > 5:  # Only fetch news if movement > 5%
    NEWS_ENDPOINT = "https://newsapi.org/v2/everything"
    news_params = {
        "qInTitle": COMPANY_NAME,
        "apiKey": NEWS_API_KEY,
        "sortBy": "publishedAt",
        "language": "en",
    }

    news_response = requests.get(NEWS_ENDPOINT, params=news_params)
    news_response.raise_for_status()
    articles = news_response.json()["articles"]

    top_3_articles = articles[:3]

    formatted_articles = [
        f"{STOCK}: {up_down}{percent_diff}%\nHeadline: {article['title']}\nBrief: {article['description']}"
        for article in top_3_articles
    ]

    # ------------------------- STEP 3: SEND SMS -------------------------
    client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)

    for article in formatted_articles:
        message = client.messages.create(
            body=article,
            from_=TWILIO_PHONE_NUMBER,
            to=MY_PHONE_NUMBER
        )
        print(message.sid)

