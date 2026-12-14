# Railway Ticket Booking System

A modular, interactive command-line railway booking program written in Python.

## Files

- `main.py` — interactive user interface and program coordination.
- `routes.py` — available cities, route distances, and bidirectional route lookup.
- `fare.py` — train/class settings, slab fare, six-step passenger fare calculation, and promo discounts.

## Requirements

- Python 3.8 or newer
- No third-party packages are required.

## How to run

1. Extract the ZIP archive.
2. Open a terminal in the extracted `railway_ticket_booking` folder.
3. Run:

   ```bash
   python main.py
   ```

   On some systems, use `python3 main.py`.

## Fare rules implemented

1. Base fare INR 100 plus distance slabs: first 100 km at INR 1/km, next 200 km at INR 0.80/km, and remaining distance at INR 0.60/km.
2. Passenger strictly above 60 years receives a 40% discount on the Step 1 fare.
3. Train premium: Fast Passenger 1.0x, Express 1.25x, Superfast 1.50x.
4. Class premium: Sleeper 1.0x, AC 3-Tier 1.5x, AC 2-Tier 2.0x.
5. Excess baggage costs INR 15 per extra kg. A partial excess kilogram is rounded up to the next kilogram.
6. Flat surcharge: Superfast INR 100, Express INR 50, Fast Passenger INR 0.

Promo codes:
- `ADG20`: 20% off the booking subtotal.
- `WINTER500`: INR 500 off, without allowing the total to become negative.

Only one promo code is accepted. An invalid code results in no discount.

## Input validation

The program re-prompts for invalid numeric entries, out-of-range menu selections, empty passenger names, invalid ages, and zero/negative baggage weights. Passenger count is limited to 1–20 to keep the booking manageable.

## Notes

The task sheet does not specify how to treat a fractional excess kilogram. This implementation rounds any fractional excess kilogram up to a full kilogram for the baggage fee.
