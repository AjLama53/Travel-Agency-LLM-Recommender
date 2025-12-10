from travel_recommender.models import Client, TripRequest
from travel_recommender.repositories.clients import get_client_by_id
from travel_recommender.repositories.trips import find_candidate_trips, create_generated_trip_example
from travel_recommender.ml.embeddings import rank_trips_by_similarity
from travel_recommender.application.generation import build_prompt, generate_itinerary
from dataclasses import asdict


def collect_trip_request(client):
    """
    Ask the user for details about this specific trip and build a TripRequest.
    travel_style is chosen from a fixed set so it matches DB values.
    """

    dest = input("Enter destination: ")
    days = int(input("Enter total vacation time (in days): "))
    bud = int(input("Enter budget (total for the trip): "))

    print("\nChoose a travel style:")
    print("  1) relaxed")
    print("  2) adventure")
    print("  3) party")
    print("  4) family")

    style_map = {
        "1": "relaxed",
        "2": "adventure",
        "3": "party",
        "4": "family",
    }

    while True:
        style_choice = input("Enter the number for your travel style: ").strip()
        if style_choice in style_map:
            style = style_map[style_choice]
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")

    req = input("Enter any special requests that you have: ")

    return TripRequest(
        client_id=client.client_id,
        destination=dest,
        total_days=days,
        budget=bud,
        travel_style=style,  # normalized style string
        special_requests=req,
    )


def build_planning_context(client, trip):
    # Combine the profile with the trip info to make a package bundle
    context_bundle = {
        "client": asdict(client),
        "trip": asdict(trip),
        # Future keys will be added here:
        "sql_candidates": [],
        "vector_candidates": [],
        "top_k_examples": [],
        "prompt": "",
        "notes": "Base context before retrieval or LLM generation.",
    }

    return context_bundle


def start_planning_session(client_id):
    client = get_client_by_id(client_id)
    if client is None:
        print("Error: no client with that ID")
        return None

    trip = collect_trip_request(client)

    # 1) SQL filtering
    sql_candidates = find_candidate_trips(trip)

    # 2) Embedding-based re-ranking
    top_trips = rank_trips_by_similarity(trip, sql_candidates)

    # 3) Build context
    context = build_planning_context(client, trip)
    context["sql_candidates"] = [asdict(t) for t in sql_candidates]
    context["top_k_examples"] = [asdict(t) for t in top_trips]

    # 4) Build prompt + call LLM
    prompt = build_prompt(context)
    context["prompt"] = prompt

    itinerary = generate_itinerary(prompt)

    # 5) SAVE generated itinerary as a new trip_example
    saved_trip = create_generated_trip_example(client, trip, itinerary)
    context["saved_trip_example"] = asdict(saved_trip)

    # 6) Print summary + itinerary
    print("\n=== Planning Summary ===")
    print(f"Client: {client.name} ({client.age}), {client.traveler_type}")
    print(f"Trip: {trip.total_days} days in {trip.destination}, budget ${trip.budget}")
    print(f"Style: {trip.travel_style}")
    print(f"Special requests: {trip.special_requests}")
    print(f"\nSQL candidates: {len(sql_candidates)}")
    print(f"Top examples: {len(top_trips)}")
    print(f"Saved as trip_example ID: {saved_trip.trip_id}")

    print("\n=== Generated Itinerary ===\n")
    print(itinerary)

    return {"context": context, "itinerary": itinerary}

