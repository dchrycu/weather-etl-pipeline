import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
load_dotenv()

from config import DB_URL

CSV_PATH = "data_processed/pomiary_dzienne.csv"


def load():
    engine = create_engine(DB_URL)

    create_tables_sql = """
    CREATE TABLE IF NOT EXISTS pomiary_dzienne (
        date DATE NOT NULL,
        city VARCHAR(50) NOT NULL,
        temperature_mean DOUBLE PRECISION NOT NULL,
        precipitation_sum DOUBLE PRECISION NOT NULL,
        PRIMARY KEY (date, city)
    );
    """
    with engine.begin() as conn:
        conn.execute(text(create_tables_sql))


    df = pd.read_csv(CSV_PATH)
    df["date"] = pd.to_datetime(df["date"]).dt.date

    with engine.begin() as conn:
        conn.execute(text("TRUNCATE TABLE pomiary_dzienne;"))

    df.to_sql("pomiary_dzienne", engine, if_exists="append", index=False)

    print(f"Załadowano do PostgreSQL: {len(df)} rekordów (tabela: pomiary_dzienne)")


if __name__ == "__main__":
    load()