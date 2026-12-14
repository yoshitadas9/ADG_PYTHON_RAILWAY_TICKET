"""Route data and route lookup helpers for the railway booking system."""

ROUTES = {
    ("New Delhi", "Mumbai"): 1460,
    ("New Delhi", "Kolkata"): 1525,
    ("New Delhi", "Chennai"): 2200,
    ("New Delhi", "Hyderabad"): 1670,
    ("Mumbai", "Kolkata"): 1970,
    ("Mumbai", "Chennai"): 1300,
    ("Mumbai", "Hyderabad"): 711,
    ("Kolkata", "Chennai"): 1200,
    ("Kolkata", "Hyderabad"): 1600,
    ("Chennai", "Hyderabad"): 633,
}

CITIES = sorted({city for route in ROUTES for city in route})


def get_distance(origin, destination):
    """Return distance for either direction; return None for an unavailable route."""
    return ROUTES.get((origin, destination), ROUTES.get((destination, origin)))
