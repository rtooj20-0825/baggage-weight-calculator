"""Check whether luggage is within the 90 kg weight limit."""

import math

MAXIMUM_LUGGAGE_WEIGHT_KG = 90


def get_positive_weight():
    """Ask for a finite, positive luggage weight in kilograms."""
    while True:
        user_input = input("Enter the luggage weight in kilograms: ").strip()

        try:
            luggage_weight_kg = float(user_input)
        except ValueError:
            print("Invalid input. Please enter a number, such as 12 or 12.5.")
            continue

        if not math.isfinite(luggage_weight_kg):
            print("Invalid weight. Please enter a finite number of kilograms.")
            continue

        if luggage_weight_kg <= 0:
            print("Invalid weight. The luggage weight must be greater than 0 kg.")
            continue

        return luggage_weight_kg


def check_luggage_weight(luggage_weight_kg):
    """Display whether the luggage meets the maximum weight limit."""
    if luggage_weight_kg <= MAXIMUM_LUGGAGE_WEIGHT_KG:
        print(
            f"Your luggage weighs {luggage_weight_kg:g} kg and is within "
            f"the allowed limit of {MAXIMUM_LUGGAGE_WEIGHT_KG} kg."
        )
    else:
        print(
            f"Your luggage weighs {luggage_weight_kg:g} kg and exceeds "
            f"the allowed limit of {MAXIMUM_LUGGAGE_WEIGHT_KG} kg."
        )


def main():
    """Run the baggage weight calculator."""
    luggage_weight_kg = get_positive_weight()
    check_luggage_weight(luggage_weight_kg)


if __name__ == "__main__":
    main()
