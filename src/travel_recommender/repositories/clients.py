from travel_recommender.models import Client
from travel_recommender.db import get_connection

def row_to_client(row):
    return Client(
        client_id=row["client_id"],
        name=row["name"],
        age=row["age"],
        traveler_type=row["traveler_type"],
        budget_min=row["budget_min"],
        budget_max=row["budget_max"],
        preferred_regions=row["preferred_regions"],
        trip_duration_min=row["trip_duration_min"],
        trip_duration_max=row["trip_duration_max"],
        travel_style=row["travel_style"],
        past_trips=row["past_trips"],
        profile_bio=row["profile_bio"],
        preferences_text=row["preferences_text"],
        pain_points=row["pain_points"]
    )

def get_client_by_id(client_id: int):
    con = get_connection()
    cur = con.cursor()

    cur.execute("SELECT * FROM clients WHERE client_id = ?", (client_id,))
    row = cur.fetchone()

    if row is None:
        return None


    return row_to_client(row)


def list_clients(limit=50, offset=0):
    clients = []
    con = get_connection()
    cur = con.cursor()

    cur.execute("SELECT * FROM clients ORDER BY client_id LIMIT ? OFFSET ?", (limit, offset,))

    rows = cur.fetchall()

    for row in rows:
        clients.append(row_to_client(row))

    return clients
