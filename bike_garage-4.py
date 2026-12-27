# === Stage 4: Удаление и восстановление ===
# Project: BikeGarage
from datetime import datetime


def soft_delete_bike(bikes, bike_id):
    for bike in bikes:
        if bike["id"] == bike_id:
            bike["deleted"] = True
            bike["deleted_at"] = datetime.now()
            return True
    return False


def restore_bike(bikes, bike_id):
    for bike in bikes:
        if bike["id"] == bike_id and bike.get("deleted"):
            bike["deleted"] = False
            bike["deleted_at"] = None
            return True
    return False


def get_deleted_bikes(bikes):
    return [bike for bike in bikes if bike.get("deleted")]


def get_active_bikes(bikes):
    return [bike for bike in bikes if not bike.get("deleted")]


def remove_bike(bikes, bike_id):
    return soft_delete_bike(bikes, bike_id)
