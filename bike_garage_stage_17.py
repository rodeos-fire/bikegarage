# === Stage 17: Прогноз сроков ===
# Project: BikeGarage
from dataclasses import dataclass, field
from typing import List, Optional
from datetime import date


@dataclass
class ServiceInterval:
    """A single observed interval between two consecutive services."""
    from_service: date
    to_service: date


@dataclass
class Bike:
    """A bicycle with identity, type, mileage and service history."""
    name: str
    bike_type: str
    mileage: float = 0.0
    service_history: List[date] = field(default_factory=list)


def _parse_date(value: str) -> Optional[date]:
    """Parse an ISO date string, returning None when not a valid date."""
    try:
        return date.fromisoformat(value)
    except (ValueError, TypeError):
        return None


def _extract_intervals(service_history: List[date]) -> List[ServiceInterval]:
    """Build ordered intervals from a chronological service list."""
    intervals: List[ServiceInterval] = []
    for index in range(1, len(service_history)):
        previous = service_history[index - 1]
        current = service_history[index]
        if previous is not None and current is not None:
            intervals.append(ServiceInterval(previous, current))
    return intervals


def _days_between(interval: ServiceInterval) -> int:
    """Return the number of days elapsed within a service interval."""
    delta = interval.to_service - interval.from_service
    return delta.days


def _project_next_interval(intervals: List[ServiceInterval]) -> Optional[date]:
    """Estimate the next service date using an average of past intervals."""
    if not intervals:
        return None

    valid_intervals = [i for i in intervals if _days_between(i) >= 0]
    if not valid_intervals:
        return None

    total_days = sum(_days_between(i) for i in valid_intervals)
    average_days = total_days / len(valid_intervals)
    return date.today() + timedelta(days=int(average_days))


def predict_next_service(bike: Bike) -> Optional[date]:
    """Predict the next service date for a bike from its history.

    When there is not enough history to estimate an interval, the most
    recent service date is returned instead.
    """
    intervals = _extract_intervals(bike.service_history)
    if not intervals:
        return None

    projected = _project_next_interval(intervals)
    if projected is None:
        last_service = bike.service_history[-1]
        if last_service is not None:
            return last_service
        return None
    return projected
