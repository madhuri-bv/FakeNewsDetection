# processing/stream_transform.py
import os
import hashlib
import pandas as pd
from datetime import datetime

TRANSFORMED = "data/transformed/news_clean.parquet"
TMP = "data/transformed/_tmp_news_clean.parquet"

def _make_id(title, publishedAt, url):
    key = (str(title or "") + "|" + str(publishedAt or "") + "|" + str(url or "")).encode('utf-8')
    return hashlib.sha1(key).hexdigest()

def _normalize_article(a):
    # a: dict from NewsAPI or similar
    source = a.get("source") or {}
    source_name = source.get("name") if isinstance(source, dict) else (source or "")
    title = (a.get("title") or "").strip()
    content = (a.get("content") or a.get("description") or "").replace("\n", " ").strip()
    publishedAt = a.get("publishedAt") or a.get("published_at") or ""
    return {
        "id": _make_id(title, publishedAt, a.get("url")),
        "title": title,
        "content": content,
        "author": a.get("author") or "",
        "source_name": source_name,
        "url": a.get("url") or "",
        "publishedAt": publishedAt,
        "label": a.get("label", "unknown")
    }

def process_articles_batch(articles_list):
    """
    articles_list: list of dicts
    Appends only new unique records to TRANSFORMED parquet.
    Returns number of added records.
    """
    os.makedirs("data/transformed", exist_ok=True)
    normalized = [_normalize_article(a) for a in articles_list]
    if not normalized:
        return 0

    new_df = pd.DataFrame(normalized)
    # parse dates
    new_df['publishedAt'] = pd.to_datetime(new_df['publishedAt'], errors='coerce')

    # If parquet exists, read only id column to check duplicates
    if os.path.exists(TRANSFORMED):
        try:
            existing_ids = pd.read_parquet(TRANSFORMED, columns=['id'])['id'].astype(str).tolist()
            existing_ids = set(existing_ids)
        except Exception:
            # fallback: read full table
            existing_ids = set(pd.read_parquet(TRANSFORMED)['id'].astype(str).tolist())
    else:
        existing_ids = set()

    new_df['id'] = new_df['id'].astype(str)
    new_unique = new_df[~new_df['id'].isin(existing_ids)].copy()

    if new_unique.empty:
        return 0

    # Append strategy for small demos: read full existing (if any), concat, write atomic temp file then replace
    if os.path.exists(TRANSFORMED):
        full = pd.concat([pd.read_parquet(TRANSFORMED), new_unique], ignore_index=True)
    else:
        full = new_unique

    # Ensure column order
    cols = ['id','title','content','author','source_name','url','publishedAt','label']
    full = full[cols]

    # atomic write
    full.to_parquet(TMP, index=False)
    os.replace(TMP, TRANSFORMED)
    return len(new_unique)