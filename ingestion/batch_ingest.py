import pandas as pd
import os

# Paths
fake_path = 'data/raw/Fake.csv'
true_path = 'data/raw/True.csv'

# Load CSVs
df_fake = pd.read_csv(fake_path)
df_fake['label'] = 'fake'

df_true = pd.read_csv(true_path)
df_true['label'] = 'real'

# Combine datasets
df_all = pd.concat([df_fake, df_true], ignore_index=True)

# Save to processed
os.makedirs('data/processed', exist_ok=True)
df_all.to_csv('data/processed/news_raw.csv', index=False)

print("✅ Batch ingestion complete: news_raw.csv created")