import sqlite3
from pathlib import Path

# Locate project root and the SQLite database file
PROJECT_ROOT = Path(__file__).resolve().parents[1]  # scripts/ → project root
DB_PATH = PROJECT_ROOT / "data" / "db" / "clients.db"


def get_connection():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con


def create_table():
    con = get_connection()
    cur = con.cursor()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS trip_examples (
            trip_id      INTEGER PRIMARY KEY AUTOINCREMENT,
            client_id    INTEGER,
            destination  TEXT NOT NULL,
            total_days   INTEGER NOT NULL,
            budget_min   INTEGER NOT NULL,
            budget_max   INTEGER NOT NULL,
            travel_style TEXT NOT NULL,
            title        TEXT NOT NULL,
            summary      TEXT NOT NULL,
            tags         TEXT NOT NULL,
            FOREIGN KEY (client_id) REFERENCES clients(client_id)
        );
        """
    )

    con.commit()
    con.close()


def seed_example_trips():
    con = get_connection()
    cur = con.cursor()

    # check if table already has data
    cur.execute("SELECT COUNT(*) AS count FROM trip_examples;")
    count = cur.fetchone()["count"]

    if count > 0:
        print(f"trip_examples already has {count} rows. Skipping seeding.")
        con.close()
        return

    print("Seeding trip_examples with sample data...")

    # travel_style values must be from: 'relaxed', 'adventure', 'party', 'family'
    trips = [
        (
            None,
            "Italy",
            7,
            1500,
            2500,
            "relaxed",
            "7 Days in Rome & Florence",
            "A relaxed cultural itinerary exploring Rome’s ancient landmarks "
            "and Florence’s Renaissance art, ideal for travelers who prefer "
            "a slower, museum-focused pace.",
            "culture,food,museum",
        ),
        (
            None,
            "Japan",
            5,
            2000,
            3000,
            "party",
            "Tokyo Food & Nightlife Blitz",
            "A fast-paced 5-day adventure through Tokyo’s most vibrant "
            "neighborhoods, including izakayas, street food, and nightlife hotspots.",
            "nightlife,food,urban",
        ),
        (
            None,
            "Costa Rica",
            10,
            2500,
            4000,
            "adventure",
            "Costa Rica Adventure Loop",
            "A nature-forward itinerary with volcano treks, waterfall swims, "
            "ziplining, and wildlife exploration along the Pacific coast.",
            "nature,adventure,beach",
        ),
        (
            None,
            "Greece",
            8,
            1800,
            3000,
            "relaxed",
            "Greek Island Hopping",
            "A scenic and relaxing trip through Santorini, Naxos, and Athens "
            "with beaches, wine tasting, and light cultural touring.",
            "beach,relaxation,scenic",
        ),
        (
            None,
            "Mexico",
            6,
            1200,
            2000,
            "family",
            "Yucatán Family Explorer",
            "A family-friendly trip including cenotes, Mayan ruins, and gentle "
            "beach days around Tulum and Playa del Carmen.",
            "family,beach,culture",
        ),
    ]

    cur.executemany(
        """
        INSERT INTO trip_examples (
            client_id, destination, total_days, budget_min, budget_max,
            travel_style, title, summary, tags
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?);
        """,
        trips,
    )

    con.commit()
    con.close()
    print("Seeding complete!")


if __name__ == "__main__":
    print("Initializing trip_examples table...")
    create_table()
    seed_example_trips()
