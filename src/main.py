from extract import *
from transform import *
from load import load


def run_pipeline():
    print("Starting ETL pipeline...")

    print("Step 1: Extract")
    # extract.py runs automatically on import

    print("Step 2: Transform")
    # transform.py runs automatically on import

    print("Step 3: Load")
    load()

    print("ETL pipeline finished successfully!")


if __name__ == "__main__":
    run_pipeline()
