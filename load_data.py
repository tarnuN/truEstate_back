import pandas as pd
import sqlite3

csv = "dataset.csv"
db = "sales.db"

df = pd.read_csv(csv)

# Normalize column names
df.columns = [c.lower().replace(" ", "_") for c in df.columns]

conn = sqlite3.connect(db)
df.to_sql("sales", conn, if_exists="replace", index=False)

print("Imported:", len(df), "records")
conn.close()
