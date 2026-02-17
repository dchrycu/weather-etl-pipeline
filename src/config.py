import os
CITIES = {
    "Krakow": {"lat": 50.0647, "lon": 19.9450},
    "Warszawa": {"lat": 52.2297, "lon": 21.0122},
    "Gdansk": {"lat": 54.3520, "lon": 18.6466},
    "Wroclaw": {"lat": 51.1079, "lon": 17.0385},
    "Lublin": {"lat": 51.2465, "lon": 22.5684},
    "Poznan": {"lat": 52.4064, "lon": 16.9252},
    "Torun": {"lat": 53.0138, "lon": 18.5984},
    "Zakopane": {"lat": 49.2992, "lon": 19.9496},
    "Kielce": {"lat": 50.8661, "lon": 20.6286},
    "Szczecin": {"lat": 53.4285, "lon": 14.5528}
}

START_DATE = "2014-01-01"
END_DATE = "2024-12-31"

WEATHER_PARAMETERS = {
    "temperature_mean": "temperature_2m_mean",
    "precipitation_sum": "precipitation_sum"
}

API_BASE_URL = "https://archive-api.open-meteo.com/v1/archive"
RAW_DATA_FOLDER = "data_raw"
DB_URL = os.getenv("DB_URL")