# === Stage 12: Массовое обновление ===
# Project: BikeGarage
from datetime import date


class ServicePreview:
    def __init__(self, bike_id, bike_name, field, old_value, new_value, condition):
        self.bike_id = bike_id
        self.bike_name = bike_name
        self.field = field
        self.old_value = old_value
        self.new_value = new_value
        self.condition = condition

    def describe(self):
        return (
            f"Bike #{self.bike_id} '{self.bike_name}': "
            f"{self.field} will change from {self.old_value!r} to {self.new_value!r} "
            f"(condition: {self.condition})"
        )


def collect_matching_bikes(bikes, field, new_value, condition):
    previews = []
    for bike in bikes:
        if not condition(bike):
            continue
        current = getattr(bike, field)
        previews.append(
            ServicePreview(
                bike_id=bike.bike_id,
                bike_name=bike.name,
                field=field,
                old_value=current,
                new_value=new_value,
                condition=condition.__name__,
            )
        )
    return previews


def preview_mass_update(bikes, field, new_value, condition):
    previews = collect_matching_bikes(bikes, field, new_value, condition)
    if not previews:
        print(f"No bikes match the condition '{condition.__name__}'.")
        return []
    print(f"Found {len(previews)} matching bike(s) for a {field} update to {new_value!r}:")
    for preview in previews:
        print("  " + preview.describe())
    print("Review the changes above. Type 'confirm' to apply, anything else to cancel.")
    choice = input("> ").strip().lower()
    if choice != "confirm":
        print("Update cancelled.")
        return []
    return previews


def apply_mass_update(bikes, previews):
    for preview in previews:
        bike = next(b for b in bikes if b.bike_id == preview.bike_id)
        setattr(bike, preview.field, preview.new_value)
        print(f"Updated bike #{preview.bike_id} '{preview.bike_name}'.{preview.field} = {preview.new_value!r}")
    return previews
