# === Stage 10: Быстрые фильтры ===
# Project: BikeGarage
from datetime import date, timedelta, datetime


def _parse_service_date(value):
    if not value:
        return None
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError:
        return None


def filter_bikes_by_service(bikes, today=None):
    if today is None:
        today = date.today()

    today_str = today.isoformat()
    week_start = today - timedelta(days=today.weekday())
    week_end = week_start + timedelta(days=6)

    due_today = []
    due_this_week = []
    overdue = []

    for bike in bikes:
        service_date = _parse_service_date(bike.get("service_date"))
        if service_date is None:
            continue

        if service_date == today:
            due_today.append(bike)
            due_this_week.append(bike)

        if week_start <= service_date <= week_end:
            due_this_week.append(bike)

        if service_date < today:
            overdue.append(bike)

    return due_today, due_this_week, overdue
