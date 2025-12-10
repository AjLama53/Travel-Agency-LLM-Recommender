import ollama


def build_prompt(context):
    client = context["client"]
    trip = context["trip"]
    examples = context["top_k_examples"]


    client_section = (
        "### Client Profile\n"
        f"- Name: {client.get('name')}\n"
        f"- Age: {client.get('age')}\n"
        f"- Traveler Type: {client.get('traveler_type')}\n"
        f"- Budget Range: ${client.get('budget_min')}–${client.get('budget_max')}\n"
        f"- Preferred Regions: {client.get('preferred_regions')}\n"
        f"- Travel Style: {client.get('travel_style')}\n"
        f"- Pain Points: {client.get('pain_points')}\n"
        f"- Profile Bio: {client.get('profile_bio')}\n"
    )

    trip_section = (
        "### Trip Request\n"
        f"- Destination: {trip.get('destination')}\n"
        f"- Duration: {trip.get('total_days')} days\n"
        f"- Budget: ${trip.get('budget')}\n"
        f"- Travel Style: {trip.get('travel_style')}\n"
        f"- Special Requests: {trip.get('special_requests')}\n"
    )

    if examples:
        example_lines = []

        for i, ex in enumerate(examples, start=1):
            example_lines.append(
                f"**Example {i}: {ex['title']}**\n"
                f"- Destination: {ex['destination']}\n"
                f"- Duration: {ex['total_days']} days\n"
                f"- Budget Range: ${ex['budget_min']}–${ex['budget_max']}\n"
                f"- Travel Style: {ex['travel_style']}\n"
                f"- Summary: {ex['summary']}\n"
                f"- Tags: {ex['tags']}\n"
            )
        
        examples_section = "### Relevant Example Trips\n" + "\n".join(example_lines)

    else:
        examples_section = "### Relevant Example Trips\n(No examples found.)"


    instructions = (
        "### Task\n"
        "Using the client's profile, their trip request, and inspiration from the example trips:\n"
        "- Create a personalized travel itinerary.\n"
        "- Keep the itinerary within the client's budget.\n"
        "- Match their travel style and special requests.\n"
        "- Use a day-by-day structure.\n"
        "- Justify your decisions briefly.\n"
        "- Do not copy example trips; use them only as inspiration.\n"
    )

    prompt = (
        "You are a professional travel planner AI.\n\n"
        f"{client_section}\n"
        f"{trip_section}\n"
        f"{examples_section}\n\n"
        f"{instructions}"
    )

    return prompt


def generate_itinerary(prompt: str) -> str:
    response = ollama.chat(
        model="llama3.1:8b",
        messages=[{"role": "user", "content": prompt}]
    )
    return response["message"]["content"]
