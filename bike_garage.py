# === Stage 1: Каркас модуля ===
# Project: BikeGarage
from dataclasses import dataclass, field
from datetime import date


@dataclass
class Bicycle:
    name: str
    type: str
    mileage: int
    last_service: date


def make_sample_bicycles() -> list[Bicycle]:
    return [
        Bicycle(name="Trail Racer", type="mountain", mileage=1500, last_service=date(2024, 3, 12)),
        Bicycle(name="City Cruiser", type="city", mileage=800, last_service=date(2024, 5, 20)),
        Bicycle(name="Speed Demon", type="road", mileage=3200, last_service=date(2024, 1, 30)),
    ]


def main() -> None:
    bikes = make_sample_bicycles()
    print("BikeGarage - Sample Fleet")
    print("-" * 30)
    for bike in bikes:
        print(f"{bike.name} ({bike.type})")
        print(f"  Mileage: {bike.mileage}")
        print(f"  Last service: {bike.last_service}")
        print()


if __name__ == "__main__":
    main()
