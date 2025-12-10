from travel_recommender.repositories.clients import list_clients, get_client_by_id
from travel_recommender.application.planning import start_planning_session
from travel_recommender.models import Client

def plan_trip_command():
    client_id = int(input("Enter client ID to plan a trip for: "))
    start_planning_session(client_id)


def print_client(client):
    print(client.pretty())


def list_clients_command():
    clients = list_clients()

    for client in clients:
        print(client.summarize())


def view_client_command():
    client_id = int(input("Enter client ID: "))

    client = get_client_by_id(client_id)

    if client is None:
        print("No client with that ID")

    else:
        print_client(client)


def main():
    while True:
        print("\n=== Travel Recommender CLI ===")
        print("[l] List clients")
        print("[v] View client")
        print("[p] Plan a trip for a client")  # NEW
        print("[q] Quit")

        choice = input("Choose an option: ").strip().lower()

        if choice == "l":
            list_clients_command()
        elif choice == "v":
            view_client_command()
        elif choice == "p":
            plan_trip_command()  # NEW
        elif choice == "q":
            print("Goodbye!")
            break
        else:
            print("Unknown option, please try again.")



if __name__ == "__main__":
    main()




