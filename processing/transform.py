# processing/transform.py
import os
import hashlib
import pandas as pd

RAW = "data/processed/news_raw.csv"
OUT = "data/transformed/news_clean.parquet"

def make_id(title, publishedAt, url):
    key = (str(title or "") + "|" + str(publishedAt or "") + "|" + str(url or "")).encode('utf-8')
    return hashlib.sha1(key).hexdigest()

def run():
    os.makedirs("data/transformed", exist_ok=True)
    if not os.path.exists(RAW):
        print(f"Raw CSV not found: {RAW}. Run batch_ingest.py first.")
        return

    df = pd.read_csv(RAW)

    # normalize common column names
    df = df.rename(columns={'text':'content', 'date':'publishedAt'})

    # ensure canonical columns exist
    for c in ['title','content','publishedAt','label']:
        if c not in df.columns:
            df[c] = ""

    df['title'] = df['title'].fillna('').astype(str).str.strip()
    df['content'] = df['content'].fillna('').astype(str).str.replace('\n', ' ').str.strip()
    df['publishedAt'] = pd.to_datetime(df['publishedAt'], errors='coerce')

    # optional columns
    df['author'] = df.get('author', "")
    df['source_name'] = df.get('source_name', "")
    df['url'] = df.get('url', "")

    # stable id
    df['id'] = df.apply(lambda r: make_id(r['title'], r['publishedAt'], r['url']), axis=1)

    # select canonical order
    out_cols = ['id','title','content','author','source_name','url','publishedAt','label']
    df_out = df[out_cols].drop_duplicates(subset=['id'])

    # write parquet
    df_out.to_parquet(OUT, index=False)
    print(f"Wrote {len(df_out)} records to {OUT}")

if __name__ == "__main__":
    run()