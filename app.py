import random

def get_user_input():
    city = input("Enter destination: ")
    
    while True:
        try:
            days = int(input("Enter number of days: "))
            if days <= 0:
                print("Please enter a positive number.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    activities_input = input("Enter activities (comma separated): ")
    activities = [act.strip() for act in activities_input.split(",") if act.strip()]

    return city, days, activities


def generate_itinerary(city, days, activities):
    itinerary = {}

    for day in range(1, days + 1):
        daily_activities = random.sample(activities, min(len(activities), 3))
        itinerary[day] = daily_activities

    return itinerary


def print_itinerary(city, itinerary):
    print("\n--- Your Trip Plan ---\n")
    
    for day, activities in itinerary.items():
        print(f"Day {day}: Explore {city}")
        for act in activities:
            print(f"- {act}")
        print()


def save_to_file(city, itinerary):
    filename = f"{city.replace(' ', '_')}_trip.txt"

    with open(filename, "w") as file:
        file.write(f"Trip Plan for {city}\n\n")

        for day, activities in itinerary.items():
            file.write(f"Day {day}: Explore {city}\n")
            for act in activities:
                file.write(f"- {act}\n")
            file.write("\n")

    print(f"Trip saved to {filename}")


def main():
    city, days, activities = get_user_input()

    if not activities:
        print("You must enter at least one activity.")
        return

    itinerary = generate_itinerary(city, days, activities)
    print_itinerary(city, itinerary)
    save_to_file(city, itinerary)


if __name__ == "__main__":
    main()