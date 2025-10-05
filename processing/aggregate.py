# processing/aggregate.py
import os
import pandas as pd

TRANS = "data/transformed/news_clean.parquet"
OUT = "data/transformed/news_daily_counts.csv"

def recompute_aggregates():
    if not os.path.exists(TRANS):
        print("No transformed parquet found:", TRANS)
        return
    df = pd.read_parquet(TRANS)
    df['publishedAt'] = pd.to_datetime(df['publishedAt'], errors='coerce')
    df['date'] = df['publishedAt'].dt.date
    daily = df.groupby(['date','label']).size().unstack(fill_value=0).reset_index()

    # ensure columns exist
    for col in ['fake','real','unknown']:
        if col not in daily.columns:
            daily[col] = 0

    daily = daily.sort_values('date')
    daily.to_csv(OUT, index=False)
    print("Aggregates recomputed ->", OUT)

if __name__ == "__main__":
    recompute_aggregates()