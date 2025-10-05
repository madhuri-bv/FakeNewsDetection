# ingestion/stream_ingestion.py

import sys
import os
import time
from dotenv import load_dotenv

# Add project root to Python path so 'processing' can be imported
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from processing.stream_transform import process_articles_batch
from processing.aggregate import recompute_aggregates

# Load API key from .env
load_dotenv()
API_KEY = os.getenv("NEWSAPI_KEY")
if not API_KEY:
    raise RuntimeError("Please set NEWSAPI_KEY environment variable before running")

# ---------------------------
# CONFIGURATION
# ---------------------------
TEST_MODE = True       # True = run once; False = normal streaming
POLL_INTERVAL = 300    # Interval in seconds (5 minutes)

# ---------------------------
# HELPER FUNCTION
# ---------------------------
def run_streaming():
    """Fetch and process news articles once"""
    # Replace this with your actual fetch function
    articles = fetch_articles(API_KEY)  # Make sure fetch_articles exists in your code
    process_articles_batch(articles)
    recompute_aggregates()
    print("Streaming ingestion run completed.")

# ---------------------------
# MAIN
# ---------------------------
if __name__ == "__main__":
    if TEST_MODE:
        run_streaming()
    else:
        while True:
            run_streaming()
            print(f"Waiting for {POLL_INTERVAL} seconds before next poll...")
            time.sleep(POLL_INTERVAL)