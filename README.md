📈 Stock Price Alert System

A Python-based automation tool that monitors stock price movements and sends real-time SMS alerts with relevant news when significant changes occur.

🚀 Overview

This project tracks daily stock price changes using the Alpha Vantage API. When a stock's closing price changes beyond a defined threshold (e.g., 5%), the system automatically fetches the latest news articles related to the company and sends summarized updates via SMS using Twilio.

✨ Features

📊 **Real-time Stock Monitoring**
  Tracks daily closing prices for selected stocks

🚨 **Smart Alerts**
  Detects significant percentage changes (configurable threshold)

📰 **News Integration**
  Fetches top 3 relevant news articles using NewsAPI

📩 **SMS Notifications**
  Sends formatted alerts directly to your phone via Twilio

🔁 **Multi-Stock Support**
  Monitor multiple companies simultaneously

🔐 **Secure API Handling**
  Uses `.env` to protect sensitive credentials

🛠️ Tech Stack
**Python**
**Requests** (API calls)
**Twilio API** (SMS notifications)
**Alpha Vantage API** (stock data)
**NewsAPI** (news data)
**python-dotenv** (environment variable management)

## 📂 Project Structure
stock-price-alert/
│
├── main.py
├── .env
├── .gitignore
└── README.md

⚙️ Setup & Installation

# 1. Clone the repository

bash
git clone https://github.com/FegorJahcares/stock-price-alert.git
cd stock-price-alert

# 2. Install dependencies

bash
pip install -r requirements.txt

Or manually:

bash
pip install requests twilio python-dotenv

# 3. Create a `.env` file
env
STOCK_API_KEY=your_alpha_vantage_key
NEWS_API_KEY=your_newsapi_key
TWILIO_SID=your_twilio_sid
TWILIO_AUTH=your_twilio_auth_token
HTTPS_PROXY=your_proxy_if_needed

**Dont forget to place your number in the field "to: +234your_number"**

# 4. Run the project
bash
python main.py

📊 How It Works
1. Fetch daily stock price data
2. Compare the last two available trading days
3. Calculate percentage change
4. If change exceeds threshold:
    Fetch latest news articles
    Format messages
    Send SMS alerts

📩 Example Output
TSLA: 🔺6.24%
Headline: Tesla Stock Surges After Earnings Beat
Brief: Tesla exceeded analyst expectations, driving strong investor confidence.

# ⚠️ Important Notes
Stock market data may not be available on weekends or holidays
API rate limits may apply (especially for free tiers)
Ensure your Twilio account is properly configured to send SMS

# 🔮 Future Improvements
📧 Email notifications
📉 Historical trend visualization
⏱️ Scheduled execution (cron jobs)
📲 Telegram/WhatsApp alerts
☁️ Deployment (AWS / Render / Railway)

# 🧠 What I Learned
Working with REST APIs and handling real-world data
Automating workflows with Python
Managing secrets securely using environment variables
Building scalable and maintainable code structures

# 🤝 Contributing
Contributions are welcome! Feel free to fork the repo and submit a pull request.

# 📜 License
This project is open-source and available under the MIT License.

# 👨‍💻 Author
**Otor Oghenefegor**

Mechanical Engineer | Python Developer | Automation Enthusiast
