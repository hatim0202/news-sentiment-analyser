import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
from streamlit_autorefresh import st_autorefresh

# Page config
st.set_page_config(
    page_title="📰 News Sentiment Analyzer",
    page_icon="📰",
    layout="wide"
)

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("data/news_with_sentiment.csv")
    return df

df = load_data()

st.title("📰 News Sentiment Analyzer")
st.markdown("### An interactive dashboard to visualize sentiment of latest news headlines")

# Summary metrics
col1, col2, col3 = st.columns(3)
col1.metric("Total Headlines", len(df))
col2.metric("Positive Headlines", (df['sentiment'] == 'positive').sum())
col3.metric("Negative Headlines", (df['sentiment'] == 'negative').sum())

st.markdown("---")

# Sentiment distribution
sentiment_counts = df['sentiment'].value_counts().reset_index()
sentiment_counts.columns = ['sentiment', 'count']

fig_pie = px.pie(
    sentiment_counts,
    values='count',
    names='sentiment',
    color='sentiment',
    color_discrete_map={'positive': 'green', 'negative': 'red', 'neutral': 'gray'},
    title="Sentiment Distribution",
    hole=0.4
)
st.plotly_chart(fig_pie, use_container_width=True)

st.markdown("---")

# 🔹 Stylish Recent Headlines Section
st_autorefresh(interval=600000, key="data_refresh")

st.markdown(
    """
    <style>
        .headline-card {
            opacity: 0;
            transform: translateY(10px);
            animation: fadeInUp 0.6s ease-in-out forwards;
            padding: 12px 18px;
            border-radius: 10px;
            margin-bottom: 10px;
            box-shadow: 0 4px 10px rgba(0,0,0,0.3);
            transition: all 0.25s ease-in-out;
            color: white;
        }
        .headline-card:hover {
            transform: scale(1.02);
            box-shadow: 0 6px 14px rgba(0,0,0,0.35);
        }
        @keyframes fadeInUp {
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        .positive { background-color: rgba(0, 128, 0, 0.15); }
        .negative { background-color: rgba(139, 0, 0, 0.15); }
        .neutral { background-color: rgba(70, 70, 90, 0.15); }
        .headline-text {
            font-size: 16px;
            margin-left: 6px;
        }
    </style>
    """,
    unsafe_allow_html=True
)

def render_headline_card(text, sentiment, score):
    icon = {
        "positive": "✅",
        "negative": "❌",
        "neutral": "💬"
    }
    st.markdown(
        f"""
        <div class="headline-card {sentiment}">
            <span style="font-size: 18px;">{icon[sentiment]}</span>
            <span class="headline-text">{text} <small>({score})</small></span>
        </div>
        """,
        unsafe_allow_html=True
    )

st.subheader("🆕 Detailed Recent Headlines")
for _, row in df.head(15).iterrows():
    sentiment = row['sentiment']
    render_headline_card(row['headline'], sentiment, row['sentiment_score'])

st.markdown("---")

# Trend over time
df['date'] = pd.to_datetime(df['date'], errors='coerce')
daily_sentiment = df.groupby(['date', 'sentiment']).size().reset_index(name='count')

fig_line = px.line(
    daily_sentiment,
    x='date',
    y='count',
    color='sentiment',
    title="📈 Sentiment Trend Over Time",
    markers=True,
    color_discrete_map={'positive': 'green', 'negative': 'red', 'neutral': 'gray'}
)
st.plotly_chart(fig_line, use_container_width=True)

st.caption("Built with ❤️ using Streamlit, Pandas, and Plotly|~ Hatim Mandviwala")
