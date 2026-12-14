"""Interactive command-line railway ticket booking system."""

from routes import CITIES, get_distance
from fare import TRAIN_TYPES, TRAVEL_CLASSES, calculate_passenger_fare, apply_promo


def read_int(prompt, minimum=None, maximum=None):
    """Read an integer safely, enforcing optional bounds."""
    while True:
        try:
            value = int(input(prompt).strip())
            if minimum is not None and value < minimum:
                print(f"Please enter a value of at least {minimum}.")
                continue
            if maximum is not None and value > maximum:
                print(f"Please enter a value no greater than {maximum}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def read_positive_float(prompt):
    """Read a positive baggage weight safely."""
    while True:
        try:
            value = float(input(prompt).strip())
            if value <= 0:
                print("Weight must be greater than zero.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a numeric weight, such as 18 or 22.5.")


def choose_city(prompt):
    print("\nAvailable cities:")
    for index, city in enumerate(CITIES, start=1):
        print(f"{index}. {city}")
    choice = read_int(prompt, 1, len(CITIES))
    return CITIES[choice - 1]


def choose_option(title, options):
    print(f"\n{title}")
    for key, details in options.items():
        if "speed" in details:
            description = f'{details["name"]} — {details["speed"]} km/hr'
        else:
            description = (
                f'{details["name"]} — multiplier {details["multiplier"]}x, '
                f'{details["free_baggage"]} kg free baggage'
            )
        print(f"{key}. {description}")
    return str(read_int("Enter your choice: ", 1, len(options)))


def display_passenger_summary(number, passenger, fare_details):
    print(f"\nPassenger {number}: {passenger['name']}")
    print(f"  Age: {passenger['age']}")
    print(f"  Baggage: {passenger['baggage']:.2f} kg")
    print(f"  Slab fare: INR {fare_details['slab_fare']:.2f}")
    if passenger["age"] > 60:
        print("  Senior citizen discount: 40% applied")
    print(f"  After senior discount: INR {fare_details['after_senior_discount']:.2f}")
    print(f"  After train premium: INR {fare_details['after_train_premium']:.2f}")
    print(f"  After class premium: INR {fare_details['after_class_premium']:.2f}")
    print(f"  Excess baggage fee: INR {fare_details['excess_baggage_fee']:.2f}")
    print(f"  Flat surcharge: INR {fare_details['surcharge']:.2f}")
    print(f"  Passenger total: INR {fare_details['total']:.2f}")


def main():
    print("=" * 55)
    print("          RAILWAY TICKET BOOKING SYSTEM")
    print("=" * 55)

    while True:
        origin = choose_city("Choose origin city: ")
        destination = choose_city("Choose destination city: ")
        if origin == destination:
            print("Origin and destination cannot be the same. Please select again.")
            continue
        distance = get_distance(origin, destination)
        if distance is None:
            print("Sorry, this route is not available. Please choose another route.")
            continue
        break

    print(f"\nSelected route: {origin} to {destination} ({distance} km)")
    train_key = choose_option("Train types", TRAIN_TYPES)
    class_key = choose_option("Travel classes", TRAVEL_CLASSES)

    passenger_count = read_int("\nEnter number of passengers (1-20): ", 1, 20)
    passengers = []
    passenger_fares = []

    for index in range(1, passenger_count + 1):
        print(f"\n--- Enter details for passenger {index} ---")
        while True:
            name = input("Passenger name: ").strip()
            if name:
                break
            print("Name cannot be empty.")
        age = read_int("Age: ", 1, 120)
        baggage = read_positive_float("Baggage weight in kg: ")
        passenger = {"name": name, "age": age, "baggage": baggage}
        fare_details = calculate_passenger_fare(
            age, baggage, distance, train_key, class_key
        )
        passengers.append(passenger)
        passenger_fares.append(fare_details)
        display_passenger_summary(index, passenger, fare_details)

    subtotal = sum(item["total"] for item in passenger_fares)
    print("\n" + "=" * 55)
    print(f"BOOKING SUBTOTAL: INR {subtotal:.2f}")
    promo_code = input("Enter promo code (press Enter to skip): ")
    final_total, discount, promo_status = apply_promo(subtotal, promo_code)

    if promo_status == "Invalid promo code":
        print("Invalid promo code. No discount has been applied.")
    elif promo_status == "No promo code":
        print("No promo code applied.")
    else:
        print(f"Promo code applied: {promo_status}")
        print(f"Promo discount: INR {discount:.2f}")

    train = TRAIN_TYPES[train_key]
    travel_class = TRAVEL_CLASSES[class_key]
    travel_time = distance / train["speed"]

    print("\n" + "=" * 55)
    print("                 FINAL BOOKING SUMMARY")
    print("=" * 55)
    print(f"Route          : {origin} -> {destination}")
    print(f"Distance       : {distance} km")
    print(f"Train          : {train['name']}")
    print(f"Travel class   : {travel_class['name']}")
    print(f"Passengers     : {passenger_count}")
    print(f"Estimated time : {travel_time:.2f} hours")
    print("-" * 55)
    for index, (passenger, fare_details) in enumerate(zip(passengers, passenger_fares), 1):
        print(
            f"{index}. {passenger['name']:<20} "
            f"INR {fare_details['total']:.2f}"
        )
    print("-" * 55)
    print(f"Subtotal       : INR {subtotal:.2f}")
    print(f"Discount       : INR {discount:.2f}")
    print(f"FINAL TOTAL    : INR {final_total:.2f}")
    print("=" * 55)
    print("Thank you for using the Railway Ticket Booking System!")


if __name__ == "__main__":
    main()
