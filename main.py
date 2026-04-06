import os
import requests
from twilio.rest import Client
from dotenv import load_dotenv
load_dotenv()
import random



STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"
THRESHOLD = 5

API_KEY_STOCK_PARAMETER = os.getenv("STOCK_API_KEY")
API_KEY_NEWS_PARAMETER = os.getenv("NEWS_API_KEY")
account_sid = os.getenv("TWILIO_SID")
auth_token = os.getenv("TWILIO_AUTH")

# Using https://newsapi.org/docs/endpoints/everything
stocks = [{"TSLA": "Tesla Inc"}, {"AAPL": "Apple Inc",}, {"AMZN": "Amazon Inc"}]

particular_stock_number = random.randrange(1, len(stocks), 1)
particular_stock = stocks[particular_stock_number]

for STOCK, COMPANY_NAME in particular_stock.items():
    stock_parameters = {
        "function" : "TIME_SERIES_DAILY",
        "symbol" : STOCK,
        "interval" : "60min",
        "apikey" : API_KEY_STOCK_PARAMETER,
    }

    response = requests.get(url=STOCK_ENDPOINT, params=stock_parameters)
    response.raise_for_status()

    stock_data = response.json()
    print(stock_data)
    time_series = stock_data["Time Series (Daily)"]
    dates = list(time_series.keys())

    yesterday = dates[0]
    day_before_yesterday = dates[1]

    yesterday_closing_price = float(time_series[yesterday]["4. close"])
    day_before_yesterday_closing_price = float(time_series[day_before_yesterday]["4. close"])

    difference_percent = abs((day_before_yesterday_closing_price - yesterday_closing_price) / yesterday_closing_price * 100)

    if difference_percent > 0:
        symbol = "🔺"
    else:
        symbol = "🔻"

    # Using https://newsapi.org/docs/endpoints/everything

    if difference_percent > THRESHOLD:
        news_parameters = {
            "qInTitle" : COMPANY_NAME,
            "apiKey" : API_KEY_NEWS_PARAMETER
        }
        try:
            response = requests.get(url=NEWS_ENDPOINT, params=news_parameters)
            response.raise_for_status()
            news_data = response.json()
            articles = news_data["articles"]
            three_articles = articles[:3]
        except requests.exceptions.RequestException as e:
            print(f"Stock API error: {e}")
            exit()


    # Using twilio.com/docs/sms/quickstart/python

        formatted_articles = [
            f"{STOCK}: {symbol}{round(difference_percent, 2)}%\n"
            f"Headline: {article['title']}\n"
            f"Brief: {article['description']}"
            for article in three_articles
        ]

        client = Client(account_sid, auth_token)
        for key in formatted_articles:
            message = client.messages \
                .create(
                body=key,
                from_="+16624384978",
                to="+234_your_number"
        )