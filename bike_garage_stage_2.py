# === Stage 2: Проверка полей ===
# Project: BikeGarage
import datetime

VALID_TYPES = ("road", "mountain", "hybrid", "electric", "city")
DATE_FORMAT = "%Y-%m-%d"


def normalize_input(value):
    if value is None:
        return ""
    return value.strip()


def normalize_type(value):
    normalized = normalize_input(value).lower()
    if normalized in VALID_TYPES:
        return normalized
    raise ValueError(
        "Invalid bike type '%s'. Choose from: %s"
        % (normalize_input(value), ", ".join(VALID_TYPES))
    )


def normalize_date(value):
    normalized = normalize_input(value)
    if not normalized:
        raise ValueError("Service date must not be empty.")
    try:
        datetime.datetime.strptime(normalized, DATE_FORMAT)
    except ValueError:
        raise ValueError(
            "Invalid service date '%s'. Use format YYYY-MM-DD." % normalized
        )
    return normalized


def validate_name(value):
    normalized = normalize_input(value)
    if not normalized:
        raise ValueError("Bike name must not be empty.")
    if len(normalized) > 100:
        raise ValueError("Bike name is too long (max 100 characters).")
    return normalized


def validate_mileage(value):
    normalized = normalize_input(value)
    if not normalized:
        raise ValueError("Mileage must not be empty.")
    try:
        mileage = float(normalized)
    except ValueError:
        raise ValueError("Mileage must be a number, e.g. 1234.5")
    if mileage < 0:
        raise ValueError("Mileage cannot be negative.")
    return mileage


def validate_bike(name, bike_type, mileage, service_date):
    return {
        "name": validate_name(name),
        "type": normalize_type(bike_type),
        "mileage": validate_mileage(mileage),
        "service_date": normalize_date(service_date),
    }
