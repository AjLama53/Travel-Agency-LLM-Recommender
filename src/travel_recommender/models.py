from dataclasses import dataclass

@dataclass
class Client: 
    client_id: int
    name: str
    age: int
    traveler_type: str
    budget_min: int
    budget_max: int
    preferred_regions: str
    trip_duration_min: int
    trip_duration_max: int
    travel_style: str
    past_trips: str
    profile_bio: str
    preferences_text: str
    pain_points: str

    def pretty(self):
        return (
            f"Client #{self.client_id}: {self.name} ({self.age})\n"
            f"  Traveler Type: {self.traveler_type}\n"
            f"  Budget: ${self.budget_min} – ${self.budget_max}\n"
            f"  Trip Duration: {self.trip_duration_min}-{self.trip_duration_max} days\n"
            f"  Preferred Regions: {self.preferred_regions}\n"
            f"  Travel Style: {self.travel_style}\n"
            f"  Pain Points: {self.pain_points}\n"
            f"  Bio: {self.profile_bio}\n"
        )
    
    def summarize(self):
        return (
            f"[{self.client_id}] {self.name} ({self.age}) "
            f"- {self.traveler_type}, "
            f"budget ${self.budget_min}-{self.budget_max}, "
            f"{self.trip_duration_min}-{self.trip_duration_max} days"
        )



@dataclass
class TripRequest: 
    client_id: int
    destination: str
    total_days: int
    budget: int
    travel_style: str
    special_requests: str


@dataclass
class TripExample:
    trip_id: int              # primary key in the DB
    client_id: int | None     # optional: which real client it came from (can be None for generic templates)
    destination: str          # e.g. "Italy", "Tokyo", "Costa Rica"
    total_days: int
    budget_min: int
    budget_max: int
    travel_style: str         # e.g. "relaxed", "party", "family", etc.
    title: str                # short label like "7 days in Rome and Florence"
    summary: str              # 2–3 sentence textual summary
    tags: str                 # comma-separated tags: "beach, food, nightlife"
