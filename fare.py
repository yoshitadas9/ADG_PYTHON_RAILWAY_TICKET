"""All fare calculations and pricing rules."""

TRAIN_TYPES = {
    "1": {"name": "Superfast", "speed": 120, "premium": 1.50, "surcharge": 100},
    "2": {"name": "Express", "speed": 110, "premium": 1.25, "surcharge": 50},
    "3": {"name": "Fast Passenger", "speed": 90, "premium": 1.00, "surcharge": 0},
}

TRAVEL_CLASSES = {
    "1": {"name": "Sleeper", "multiplier": 1.0, "free_baggage": 20},
    "2": {"name": "AC 3-Tier", "multiplier": 1.5, "free_baggage": 30},
    "3": {"name": "AC 2-Tier", "multiplier": 2.0, "free_baggage": 40},
}


def calculate_slab_fare(distance):
    """Base fare plus the three distance slabs."""
    first = min(distance, 100) * 1.00
    second = min(max(distance - 100, 0), 200) * 0.80
    remaining = max(distance - 300, 0) * 0.60
    return 100 + first + second + remaining


def calculate_passenger_fare(age, baggage_weight, distance, train_key, class_key):
    """Apply the six fare steps in the exact order specified in the task."""
    train = TRAIN_TYPES[train_key]
    travel_class = TRAVEL_CLASSES[class_key]

    # Step 1: slab fare
    step1 = calculate_slab_fare(distance)

    # Step 2: senior citizen discount (strictly above 60)
    step2 = step1 * 0.60 if age > 60 else step1

    # Step 3: train premium
    step3 = step2 * train["premium"]

    # Step 4: class premium
    step4 = step3 * travel_class["multiplier"]

    # Step 5: excess baggage fee. Any fraction of an excess kg is charged
    # as a full extra kilogram.
    excess_kg = max(0, baggage_weight - travel_class["free_baggage"])
    baggage_fee = int(excess_kg * 15 + 0.999999)  # ceiling without extra imports

    # Step 6: flat train surcharge
    total = step4 + baggage_fee + train["surcharge"]

    return {
        "slab_fare": step1,
        "after_senior_discount": step2,
        "after_train_premium": step3,
        "after_class_premium": step4,
        "free_baggage": travel_class["free_baggage"],
        "excess_baggage_fee": baggage_fee,
        "surcharge": train["surcharge"],
        "total": total,
        "travel_time": distance / train["speed"],
    }


def apply_promo(subtotal, code):
    """Apply at most one recognized promo code."""
    normalized = code.strip().upper()
    if normalized == "ADG20":
        discount = subtotal * 0.20
        return max(0, subtotal - discount), discount, "ADG20"
    if normalized == "WINTER500":
        discount = min(500, subtotal)
        return max(0, subtotal - discount), discount, "WINTER500"
    if normalized == "":
        return subtotal, 0, "No promo code"
    return subtotal, 0, "Invalid promo code"
