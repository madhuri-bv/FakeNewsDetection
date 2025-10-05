Fake News Detection Data Pipeline

The Fake News Detection Project is a Data Engineering tool for building both batch and streaming pipelines to analyze news articles. It fetches news from APIs, processes and aggregates the data, and provides a Streamlit dashboard for visualization. This project demonstrates real-world DE skills such as data ingestion, transformation, and dashboard creation.

Table of Contents

Installation

Usage

Project Structure

Configuration

Skills Demonstrated

Installation

Clone the repository and navigate into it: git clone https://github.com/madhuri-bv/FakeNewsDetection.git cd FakeNewsDetection

Create and activate a virtual environment: python3 -m venv venv source venv/bin/activate (macOS/Linux) OR .\venv\Scripts\activate (Windows)

Install the dependencies: pip install -r requirements.txt

Set up the API key by copying .env.example to .env and replacing the placeholder: cp .env.example .env

Add your API key inside .env as: NEWSAPI_KEY=your_actual_api_key_here

Usage

Batch Processing: python3 ingestion/batch_ingest.py — processes existing datasets of news articles.

Streaming Ingestion (Test Mode): python3 ingestion/stream_ingestion.py — TEST_MODE = True runs once for testing; TEST_MODE = False runs continuously with the polling interval.

Dashboard: streamlit run dashboard/dashboard.py — open the URL printed in the terminal to view real-time analytics.

Project Structure

FakeNewsDetection/
├── ingestion/ # Scripts for batch and streaming ingestion
├── processing/ # Data transformation and aggregation
├── dashboard/ # Streamlit dashboard
├── .gitignore
├── .env.example # Template for API key
├── requirements.txt
└── README.md

Configuration

.env contains NEWSAPI_KEY.

TEST_MODE in stream_ingestion.py determines single-run or continuous streaming.

POLL_INTERVAL sets the interval between API polls in seconds.