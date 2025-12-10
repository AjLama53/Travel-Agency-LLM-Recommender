from typing import List

from travel_recommender.db import get_connection
from travel_recommender.models import Client, TripRequest, TripExample


def row_to_trip(row) -> TripExample:
    return TripExample(
        trip_id=row["trip_id"],
        client_id=row["client_id"],
        destination=row["destination"],
        total_days=row["total_days"],
        budget_min=row["budget_min"],
        budget_max=row["budget_max"],
        travel_style=row["travel_style"],
        title=row["title"],
        summary=row["summary"],
        tags=row["tags"],
    )


def find_candidate_trips(trip_request: TripRequest, limit: int = 10) -> List[TripExample]:
    """
    Find candidate trips using simple SQL filtering.

    Loosened rules so generated trips are more likely to be reused:
    - Days: allow a wider window around the requested duration (±4 days).
    - Budget: only require that the example's minimum budget is <= requested budget.
      (We no longer require budget_max >= requested budget.)
    - Travel style must still match exactly.
    """
    candidate_trips: List[TripExample] = []
    con = get_connection()
    cur = con.cursor()

    # Wider duration window: ±4 days, but never below 1
    window = 4
    min_days = max(1, trip_request.total_days - window)
    max_days = trip_request.total_days + window

    cur.execute(
        """
        SELECT *
        FROM trip_examples
        WHERE total_days BETWEEN ? AND ?
          AND budget_min <= ?
          AND travel_style = ?
        LIMIT ?
        """,
        (
            min_days,
            trip_request.total_days + window,
            trip_request.budget,
            trip_request.travel_style,
            limit,
        ),
    )

    rows = cur.fetchall()

    for row in rows:
        candidate_trips.append(row_to_trip(row))

    con.close()
    return candidate_trips


def create_generated_trip_example(
    client: Client,
    trip: TripRequest,
    itinerary_text: str,
) -> TripExample:
    """
    Save a newly generated itinerary as a row in trip_examples.

    For now:
    - destination, total_days, travel_style come from TripRequest
    - budget_min/max are derived from the requested budget
    - title is a simple generated label
    - summary is a short snippet from the itinerary
    - tags are basic, can be improved later
    """
    con = get_connection()
    cur = con.cursor()

    # Simple budget band around requested budget (±20%)
    budget_min = int(trip.budget * 0.8)
    budget_max = int(trip.budget * 1.2)

    # Title for the generated trip
    title = f"{trip.total_days}-Day Trip to {trip.destination} (Generated)"

    # Simple summary: first paragraph or first ~400 characters
    first_para = itinerary_text.split("\n\n", 1)[0]
    summary = first_para[:400]

    # Basic tags for now; could later be inferred with another model
    tags = f"generated,{trip.travel_style},{trip.destination}"

    cur.execute(
        """
        INSERT INTO trip_examples (
            client_id,
            destination,
            total_days,
            budget_min,
            budget_max,
            travel_style,
            title,
            summary,
            tags
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            client.client_id,
            trip.destination,
            trip.total_days,
            budget_min,
            budget_max,
            trip.travel_style,
            title,
            summary,
            tags,
        ),
    )

    trip_id = cur.lastrowid
    con.commit()

    # Load the inserted row back as a TripExample
    cur.execute("SELECT * FROM trip_examples WHERE trip_id = ?", (trip_id,))
    row = cur.fetchone()
    con.close()

    return row_to_trip(row)
