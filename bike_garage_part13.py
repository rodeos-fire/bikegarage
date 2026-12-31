# === Stage 13: Смена статуса ===
# Project: BikeGarage
from datetime import date

ALLOWED_TRANSITIONS = {
    "new": {"service": "ready for service"},
    "service": {"new": "returned to fleet", "retired": "needs retirement"},
    "retired": {"service": "back in service"},
}

REASON_LIMIT = 255


class InvalidTransitionError(Exception):
    """Raised when a requested status change is not allowed."""


class Bike:
    """A bicycle tracked by name, type, mileage, and last service date."""

    def __init__(self, name, bike_type, mileage, last_service=None):
        self.name = name
        self.type = bike_type
        self.mileage = mileage
        self.last_service = last_service or date.today()
        self.status = "new"
        self.history = []

    def change_status(self, new_status, reason):
        """Change the bike status if the transition is allowed.

        The new status must be one of the permitted targets for the
        current status. A reason explaining the change is recorded.
        """
        if new_status not in ALLOWED_TRANSITIONS.get(self.status, ()):
            raise InvalidTransitionError(
                f"Cannot move '{self.status}' bike to '{new_status}'"
            )
        if reason is None:
            reason = "no reason given"
        if len(reason) > REASON_LIMIT:
            raise ValueError("reason is too long")
        self.status = new_status
        self.history.append({
            "from": self.status,
            "to": new_status,
            "reason": reason,
            "date": date.today().isoformat(),
        })
        return self.status

    def status_log(self):
        """Return the full list of status changes for this bike."""
        return list(self.history)

    def summary(self):
        """Return a short text description of the bike."""
        return (
            f"Bike '{self.name}' ({self.type}), mileage "
            f"{self.mileage} km, status '{self.status}'"
        )
