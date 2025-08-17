import requests
import pandas as pd
import os
from datetime import datetime

# Create data folder if it doesn't exist
os.makedirs("data", exist_ok=True)

# Your API key from NewsAPI
API_KEY = "449e03fc28da48e5893890d0ded8b7a6"

# Endpoint URL (Top headlines, English language)
url = f"https://newsapi.org/v2/top-headlines?language=en&apiKey={API_KEY}"

# Fetch data
response = requests.get(url)
data = response.json()

# Check for errors
if data.get("status") != "ok":
    print("[-] Error fetching news:", data.get("message", "Unknown error"))
    exit()

# Extract headlines
articles = data.get("articles", [])
headlines = [
    {
        "date": datetime.today().strftime('%Y-%m-%d'),
        "headline": article["title"]
    }
    for article in articles if article.get("title")
]

# Save to CSV
df = pd.DataFrame(headlines)
df.to_csv("data/news.csv", index=False)

print(f"[+] Collected {len(headlines)} headlines and saved to data/news.csv")
