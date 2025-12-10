from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')

def format_trip_request(trip_request):
    return f"The traveler is planning a {trip_request.travel_style} trip to {trip_request.destination} lasting {trip_request.total_days} days with a budget of ${trip_request.budget}. Special requests include: {trip_request.special_requests}."

def format_trip_example(trip_example):
    return f"{trip_example.title}: A {trip_example.travel_style} trip to {trip_example.destination} lasting {trip_example.total_days} days with a budget range of ${trip_example.budget_min}–${trip_example.budget_max}. Summary: {trip_example.summary}. Tags: {trip_example.tags}."

def get_embedding(text):
    embedding = model.encode(text)

    return embedding.tolist()

import math

def cosine_similarity(vec1, vec2):
    # Dot product
    dot = sum(a * b for a, b in zip(vec1, vec2))

    # Norms
    norm1 = math.sqrt(sum(a * a for a in vec1))
    norm2 = math.sqrt(sum(b * b for b in vec2))

    # Avoid division by zero
    if norm1 == 0.0 or norm2 == 0.0:
        return 0.0

    return dot / (norm1 * norm2)


def rank_trips_by_similarity(trip_request, candidates, top_k=5):
    all_trips = []
    sentence = format_trip_request(trip_request)
    query_vec = get_embedding(sentence)

    for trip in candidates:
        trip_text = format_trip_example(trip)
        trip_vec = get_embedding(trip_text)

        score = cosine_similarity(query_vec, trip_vec)

        all_trips.append((score, trip))

    
    all_trips.sort(key=lambda x: x[0], reverse=True)

    top = all_trips[:top_k]

    top_trips = [trip for score, trip in top]

    return top_trips







    


