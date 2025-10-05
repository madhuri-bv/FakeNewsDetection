# ingestion/stream_polling.py
import time
import json
import requests
from datetime import datetime
from processing.stream_transform import process_articles_batch
from processing.aggregate import recompute_aggregates
from dotenv import load_dotenv
import os
import sys, os

# Add project root to path (if needed)
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# Load .env file
load_dotenv()

# Get API key
API_KEY = os.getenv("NEWSAPI_KEY")
if not API_KEY:
    raise RuntimeError("Please set NEWSAPI_KEY environment variable before running")


URL = "https://newsapi.org/v2/top-headlines"
PARAMS = {
    "language": "en",
    "pageSize": 100,
    # optional: "q": "technology OR politics"
}
POLL_INTERVAL = 300  # seconds (5 minutes). Lower for demo but be mindful of API limits

def fetch_articles():
    params = {**PARAMS, "apiKey": API_KEY}
    resp = requests.get(URL, params=params, timeout=20)
    resp.raise_for_status()
    return resp.json().get("articles", [])

def run():
    os.makedirs("data/raw_stream", exist_ok=True)
    print("Starting polling streamer. Ctrl+C to stop.")
    while True:
        try:
            articles = fetch_articles()
            ts = datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
            raw_path = f"data/raw_stream/news_stream_{ts}.json"
            with open(raw_path, "w", encoding="utf-8") as f:
                json.dump(articles, f, ensure_ascii=False, indent=2)
            print(f"[{datetime.utcnow().isoformat()}] Fetched {len(articles)} articles -> {raw_path}")

            added = process_articles_batch(articles)
            print(f"Appended {added} new articles to data/transformed/news_clean.parquet")

            if added > 0:
                recompute_aggregates()
                print("Recomputed aggregates after streaming append")

        except Exception as e:
            print("Polling error:", e)

        time.sleep(POLL_INTERVAL)

if __name__ == "__main__":
    run()
