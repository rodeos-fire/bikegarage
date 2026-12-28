# === Stage 5: Фильтрация записей ===
# Project: BikeGarage
from datetime import date


def filter_by_type(bikes, bike_type):
    return [bike for bike in bikes if bike["type"] == bike_type]


def filter_by_date_range(bikes, start_date, end_date):
    return [
        bike for bike in bikes
        if start_date <= bike["service_date"] <= end_date
    ]


def filter_bikes(bikes, bike_type=None, start_date=None, end_date=None):
    result = bikes
    if bike_type is not None:
        result = filter_by_type(result, bike_type)
    if start_date is not None:
        result = filter_by_date_range(result, start_date, end_date)
    return result


if __name__ == "__main__":
    sample_bikes = [
        {"name": "City Racer", "type": "road", "mileage": 1500, "service_date": date(2024, 1, 10)},
        {"name": "Trail Blazer", "type": "mtb", "mileage": 3200, "service_date": date(2024, 2, 20)},
        {"name": "Commuter", "type": "city", "mileage": 800, "service_date": date(2024, 3, 15)},
        {"name": "Downhill", "type": "mtb", "mileage": 5100, "service_date": date(2024, 4, 5)},
    ]

    print("All bikes:")
    for bike in sample_bikes:
        print(f"  {bike['name']} ({bike['type']})")

    print("\nRoad bikes:")
    for bike in filter_bikes(sample_bikes, bike_type="road"):
        print(f"  {bike['name']}")

    print("\nMTB bikes serviced between March and April 2024:")
    for bike in filter_bikes(sample_bikes, bike_type="mtb", start_date=date(2024, 3, 1), end_date=date(2024, 4, 30)):
        print(f"  {bike['name']} ({bike['service_date']})")
