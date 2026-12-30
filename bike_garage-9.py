# === Stage 9: Группировка ===
# Project: BikeGarage
from collections import Counter


def group_bikes_by_type(bikes):
    grouped = {}
    for bike in bikes:
        bike_type = bike["type"]
        grouped.setdefault(bike_type, []).append(bike)
    return grouped


def count_bikes_by_type(bikes):
    counts = Counter(bike["type"] for bike in bikes)
    return dict(sorted(counts.items()))


def print_bike_type_report(bikes):
    counts = count_bikes_by_type(bikes)
    for bike_type, quantity in counts.items():
        print(f"{bike_type}: {quantity}")
    return counts


def find_group_size(bikes, bike_type):
    grouped = group_bikes_by_type(bikes)
    return len(grouped.get(bike_type, []))


def get_grouped_bikes(bikes):
    grouped = group_bikes_by_type(bikes)
    return {bike_type: [bike for bike in bikes if bike["type"] == bike_type]
            for bike_type in grouped}
