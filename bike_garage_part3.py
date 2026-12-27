# === Stage 3: Хранилище в памяти ===
# Project: BikeGarage
import uuid


class Bicycle:
    def __init__(self, name, bike_type):
        self.id = str(uuid.uuid4())
        self.name = name
        self.type = bike_type
        self.mileage = 0
        self.last_service = None

    def add_mileage(self, kilometers):
        self.mileage += kilometers

    def service(self, date):
        self.last_service = date


class BicycleStorage:
    def __init__(self):
        self._bicycles = {}

    def add(self, bicycle):
        self._bicycles[bicycle.id] = bicycle

    def get(self, bicycle_id):
        return self._bicycles.get(bicycle_id)

    def list_all(self):
        return list(self._bicycles.values())

    def __len__(self):
        return len(self._bicycles)


if __name__ == "__main__":
    storage = BicycleStorage()

    road = Bicycle("Road Racer", "Road")
    mountain = Bicycle("Trail Master", "Mountain")

    storage.add(road)
    storage.add(mountain)

    found = storage.get(road.id)
    if found:
        print("Found:", found.name, found.type)

    print("Total bikes:", len(storage))

    for bike in storage.list_all():
        bike.add_mileage(15)
        bike.service("2024-05-01")

    for bike in storage.list_all():
        print(bike.name, bike.type, bike.mileage, bike.last_service)
