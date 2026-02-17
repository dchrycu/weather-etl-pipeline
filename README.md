# Weather Data ETL Pipeline
## Project overview
This project is a simple ETL pipeline that collects historical weather data from an external API, processes it, and loads it into a PostgreSQL database. The final data is used to build dashboards in Power BI.

This project was created as part of my university studies. I built it to practice working with data pipelines, APIs, and basic data analysis.
The pipeline can be run with a single command using the main.py file.
## Technologies
- Python
- PostgreSQL
- Pandas
- REST API (Open-Meteo)
- SQLAlchemy
- Power BI
- SQL

## How it works

### Extract
Data is downloaded from the Open-Meteo API for selected cities and saved as JSON files.

### Transform
The raw JSON data is cleaned and converted into a structured format using pandas. The result is saved as a CSV file.

### Load
The cleaned data is loaded into a PostgreSQL database. The table is created automatically if it does not exist.

---

## Project structure

src/
  extract.py
  transform.py
  load.py
  config.py
  main.py

dashboards/
  dashboard_overview.png
  dashboard_city_filter.png
  temperature_trend.png

## How to run

1. Install dependencies:
   pip install -r requirements.txt
2. Create `.env` file:
   DB_URL=your_database_connection_string
3. Run:
   python src/main.py

## Dashboard

![Overview](dashboards/dashboard_overview.png)

![City filter](dashboards/dashboard_city_filter.png)


## What I learned
- how to work with APIs
- basic ETL process (extract, transform, load)
- working with pandas
- loading data into a database
- building simple dashboards in Power BI


## About me
I am a junior data analyst based in Germany and currently looking for my first role in IT.
