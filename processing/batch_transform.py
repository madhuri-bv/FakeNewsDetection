import pandas as pd
import os

# Load batch data
df = pd.read_csv('data/processed/news_raw.csv')

# Select required columns (your dataset may have slightly different names)
df = df[['title', 'text', 'subject', 'date', 'label']]
df = df.rename(columns={'text':'content','date':'publishedAt'})

# Fill missing values
df['title'] = df['title'].fillna('').str.strip()
df['content'] = df['content'].fillna('').str.replace('\n',' ').str.strip()

# Convert date column
df['publishedAt'] = pd.to_datetime(df['publishedAt'], errors='coerce')

# Remove duplicates
df.drop_duplicates(subset=['title','publishedAt'], inplace=True)

# Save transformed data
os.makedirs('data/transformed', exist_ok=True)
df.to_csv('data/transformed/news_clean.csv', index=False)

print("✅ Transformation complete: news_clean.csv created")