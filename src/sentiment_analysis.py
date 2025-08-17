import pandas as pd
import os
from nltk.sentiment.vader import SentimentIntensityAnalyzer
import nltk

# Ensure VADER lexicon is downloaded
nltk.download("vader_lexicon")

# Load headlines
df = pd.read_csv("data/news.csv")

# Initialize sentiment analyzer
sia = SentimentIntensityAnalyzer()

# Apply sentiment analysis
df["sentiment_score"] = df["headline"].apply(lambda x: sia.polarity_scores(str(x))["compound"])
df["sentiment"] = df["sentiment_score"].apply(lambda x: "positive" if x > 0.05 else "negative" if x < -0.05 else "neutral")

# Save results
output_path = "data/news_with_sentiment.csv"
df.to_csv(output_path, index=False)

print(f"[+] Sentiment analysis complete. Results saved to {output_path}")
