from pathlib import Path
import sqlite3
import pandas as pd

# PROJECT_ROOT = parent of the "scripts" folder
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Path to the input CSV file
CSV_PATH = PROJECT_ROOT / "data" / "raw" / "synthetic_clients.csv"

# Path to the SQL Db file
DB_PATH = PROJECT_ROOT / "data" / "db" / "clients.db"

def main():
    # Printing path to help with debugging
    print(f"Project root: {PROJECT_ROOT}")
    print(f"CSV path: {CSV_PATH}")
    print(f"DB path: {DB_PATH}")


    # Create folders if they dont exist
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    # Load the CSV data into a pandas dataframe
    df = pd.read_csv(CSV_PATH)
    print(f"Loaded {len(df)} rows from CSV")

    # Connect to SQLite 
    conn = sqlite3.connect(DB_PATH)
    print("Connected to SQLite database")


    # Write dataframe to SQl table named clients
    df.to_sql("clients", conn, if_exists="replace", index=False)
    print("Wrote dataframe to 'clients' table")


    # Commit changes
    conn.commit()
    conn.close()
    print("Databse saved and connection closed")


if __name__ == "__main__":
    main()