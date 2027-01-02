# === Stage 14: Просмотр истории ===
# Project: BikeGarage
from datetime import datetime


def format_service_date(value):
    if not value:
        return "unknown"
    return value.strftime("%Y-%m-%d")


def build_record_history(bike):
    name = bike.get("name", "unknown")
    bike_type = bike.get("type", "unknown")
    mileage = bike.get("mileage", 0)
    last_service = bike.get("last_service", None)
    service_date = format_service_date(last_service)
    lines = [
        f"Bike: {name}",
        f"Type: {bike_type}",
        f"Mileage: {mileage} km",
        f"Last service: {service_date}",
    ]
    return "\n".join(lines)


def print_compact_history(bike):
    history = build_record_history(bike)
    print(history)


if __name__ == "__main__":
    sample = {
        "name": "Racer X",
        "type": "Road",
        "mileage": 1250,
        "last_service": datetime(2024, 3, 15),
    }
    print_compact_history(sample)
