from pathlib import Path
import requests
import pandas as pd
import matplotlib.pyplot as plt
import psycopg2
import os

url = "https://api.energy-charts.info/price"
params = {
    "bzn": os.getenv("BIDDING_ZONE", "DE-LU"),
    "start": os.getenv("START_DATE", "2026-12-01"),
    "end": os.getenv("END_DATE", "2026-12-01")
}

response = requests.get(url, params=params, timeout=30)

print("Status code:", response.status_code)

response.raise_for_status()

data = response.json()

df = pd.DataFrame({
    "timestamp": data["unix_seconds"],
    "price": data["price"]
})

df["timestamp"] = pd.to_datetime(
    df["timestamp"], unit="s", utc=True
).dt.tz_convert("Europe/Berlin")

print(df)

print("Number of records:", len(df))
print("\nElectricity Price Statistics:")

print("Minimum price:", round(df["price"].min(), 2), "EUR/MWh")

print("Maximum price:", round(df["price"].max(), 2), "EUR/MWh")

print("Average price:", round(df["price"].mean(), 2), "EUR/MWh")

print("Negative price intervals:", (df["price"] < 0).sum())
output_dir = Path("output")
output_dir.mkdir(exist_ok=True)
df.to_csv(output_dir / "electricity_prices.csv", index=False)

print("CSV file saved successfully!")
plt.figure(figsize=(12, 6))

plt.plot(df["timestamp"], df["price"])

plt.title(f"Electricity Prices - {params['bzn']}")

plt.xlabel("Time")
plt.ylabel("Price (EUR/MWh)")

plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(output_dir / "electricity_prices.png", dpi=150)

print("Graph saved successfully!")
plt.close()
conn = psycopg2.connect(
    host="energy-db",
    port=5432,
    database="energy_market",
    user="energy_user",
    password=os.environ["DB_PASSWORD"]
)

cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS electricity_prices (
        timestamp TIMESTAMPTZ NOT NULL,
        bidding_zone TEXT NOT NULL,
        price DOUBLE PRECISION NOT NULL,
        PRIMARY KEY (timestamp, bidding_zone)
    );
""")
for _, row in df.iterrows():
    cursor.execute(
        """
        INSERT INTO electricity_prices
        (timestamp, bidding_zone, price)
        VALUES (%s, %s, %s)
        ON CONFLICT (timestamp, bidding_zone)
        DO NOTHING
        """,
        (
            row["timestamp"].to_pydatetime(),
            params["bzn"],
            float(row["price"])
        )
    )

conn.commit()

cursor.close()
conn.close()

print("Electricity prices saved to PostgreSQL!")