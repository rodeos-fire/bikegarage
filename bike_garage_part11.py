# === Stage 11: Слияние записей ===
# Project: BikeGarage
"""BikeGarage stage 11: field-wise record merge with winner selection.

Merges two bicycle records by choosing, for every field, the value
from whichever record "wins" according to a per-field strategy.
"""


def _make_selector(record, field):
    """Return a callable that picks the winning value for one field."""
    value_a = record.get(field)
    value_b = record.get(field)

    def selector(other):
        return value_b if value_b is not None else value_a

    return selector


def merge_records(record_a, record_b, strategy):
    """Merge two records field by field.

    Parameters
    ----------
    record_a, record_b : dict
        The two bicycle records to combine.
    strategy : dict
        Maps each field name to one of:
          'a'    -> always take the value from record_a
          'b'    -> always take the value from record_b
          'none' -> take the first non-empty value, preferring a
          'max'  -> take the larger value
          'min'  -> take the smaller value

    Returns
    -------
    dict
        A new merged record.
    """
    merged = {}
    for field in strategy:
        choice = strategy[field]

        if choice == 'a':
            merged[field] = record_a.get(field)
        elif choice == 'b':
            merged[field] = record_b.get(field)
        elif choice == 'none':
            merged[field] = record_a.get(field) or record_b.get(field)
        elif choice == 'max':
            merged[field] = max(record_a.get(field), record_b.get(field))
        elif choice == 'min':
            merged[field] = min(record_a.get(field), record_b.get(field))
        else:
            raise ValueError(f"Unknown strategy for field '{field}': {choice}")

    return merged


def merge_bicycles(bike_a, bike_b, strategy):
    """Convenience wrapper merging two bicycle records with defaults.

    Default strategy keeps the name and type from bike_a, takes the
    later service date from bike_b, and otherwise prefers non-empty
    values.
    """
    default_strategy = {
        'name': 'a',
        'type': 'a',
        'mileage': 'none',
        'last_service': 'none',
    }
    return merge_records(bike_a, bike_b, default_strategy)


if __name__ == "__main__":
    bike_a = {
        'name': 'Racer X',
        'type': 'road',
        'mileage': 1200,
        'last_service': '2024-01-15',
    }
    bike_b = {
        'name': 'City Cruiser',
        'type': 'hybrid',
        'mileage': 800,
        'last_service': '2024-06-20',
    }

    result = merge_bicycles(bike_a, bike_b, {
        'name': 'a',
        'type': 'b',
        'mileage': 'max',
        'last_service': 'none',
    })

    print("Merged bicycle:")
    for key, value in result.items():
        print(f"  {key}: {value}")
