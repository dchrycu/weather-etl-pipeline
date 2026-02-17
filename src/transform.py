import os, json
import pandas as pd
from config import RAW_DATA_FOLDER, WEATHER_PARAMETERS

os.makedirs("data_processed", exist_ok=True)

dfs = []
for fn in os.listdir(RAW_DATA_FOLDER):
    if not fn.endswith(".json"):
        continue

    city = fn.split("_")[0]
    with open(os.path.join(RAW_DATA_FOLDER, fn), "r", encoding="utf-8") as f:
        data = json.load(f)

    daily = data["daily"]
    df = pd.DataFrame({
        "date": daily["time"],
        "city": city,
        "temperature_mean": daily[WEATHER_PARAMETERS["temperature_mean"]],
        "precipitation_sum": daily[WEATHER_PARAMETERS["precipitation_sum"]],
    })
    dfs.append(df)

df = pd.concat(dfs, ignore_index=True)

df["date"] = pd.to_datetime(df["date"], errors="coerce")
df[["temperature_mean", "precipitation_sum"]] = df[["temperature_mean", "precipitation_sum"]].apply(
    pd.to_numeric, errors="coerce"
)

df = (df.dropna()
        .drop_duplicates(subset=["date", "city"])
        .sort_values(["city", "date"])
        .reset_index(drop=True))

out = "data_processed/pomiary_dzienne.csv"
df.to_csv(out, index=False, encoding="utf-8")
print(f"Zapisano: {out} | rekordy: {len(df)}")