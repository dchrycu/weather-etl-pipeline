import os
import json
import requests

from config import CITIES, START_DATE, END_DATE, WEATHER_PARAMETERS, API_BASE_URL, RAW_DATA_FOLDER

os.makedirs(RAW_DATA_FOLDER, exist_ok=True)

for city, coords in CITIES.items():
    params = {
        "latitude": coords["lat"],
        "longitude": coords["lon"],
        "start_date": START_DATE,
        "end_date": END_DATE,
        "daily": ",".join(WEATHER_PARAMETERS.values()),
        "timezone": "Europe/Warsaw"
    }

    r = requests.get(API_BASE_URL, params=params)
    r.raise_for_status()
    data = r.json()

    file_path = os.path.join(RAW_DATA_FOLDER, f"{city}_{START_DATE}_{END_DATE}.json")
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"Zapisano: {file_path}")