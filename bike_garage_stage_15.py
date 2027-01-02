# === Stage 15: Месячный отчёт ===
# Project: BikeGarage
from collections import defaultdict
from datetime import datetime, timedelta


class MonthlyReport:
    """Generates a monthly report with summary metrics and month-over-month comparison."""

    def __init__(self, maintenance_records):
        self.records = maintenance_records

    def _filter_for_month(self, month):
        return [
            record for record in self.records
            if record["date"].year == month.year and record["date"].month == month.month
        ]

    def summary(self, month):
        """Return aggregate statistics for a given month."""
        month_records = self._filter_for_month(month)
        total_services = len(month_records)
        total_mileage = sum(record["mileage"] for record in month_records)

        bike_mileage = defaultdict(int)
        for record in month_records:
            bike_mileage[record["bike"]] += record["mileage"]

        bike_counts = defaultdict(int)
        for record in month_records:
            bike_counts[record["bike"]] += 1

        return {
            "month": month.strftime("%B %Y"),
            "total_services": total_services,
            "total_mileage": total_mileage,
            "bikes_serviced": len(bike_counts),
            "per_bike": dict(bike_mileage),
        }

    def compare_to_previous(self, month):
        """Compare the given month against the previous month."""
        current = self.summary(month)
        previous = self.summary(month - timedelta(days=1))

        current_services = current["total_services"]
        previous_services = previous["total_services"]

        current_mileage = current["total_mileage"]
        previous_mileage = previous["total_mileage"]

        service_change = (current_services - previous_services) if previous_services else 0
        service_change_pct = (
            round((service_change / previous_services) * 100, 2) if previous_services else 0.0
        )
        mileage_change = current_mileage - previous_mileage
        mileage_change_pct = (
            round((mileage_change / previous_mileage) * 100, 2)
            if previous_mileage
            else 0.0
        )

        return {
            "current": current,
            "previous": previous,
            "service_change": service_change,
            "service_change_pct": service_change_pct,
            "mileage_change": mileage_change,
            "mileage_change_pct": mileage_change_pct,
        }

    def generate(self, month):
        """Produce a full monthly report including comparison with the previous month."""
        report = self.summary(month)
        report["comparison"] = self.compare_to_previous(month)
        return report


def build_sample_report():
    """Create a sample report to demonstrate the MonthlyReport functionality."""
    sample_records = [
        {"bike": "Road Racer", "type": "road", "mileage": 1500, "date": datetime(2024, 1, 15)},
        {"bike": "Mountain X", "type": "mountain", "mileage": 800, "date": datetime(2024, 1, 20)},
        {"bike": "City Cruiser", "type": "hybrid", "mileage": 300, "date": datetime(2024, 1, 25)},
        {"bike": "Road Racer", "type": "road", "mileage": 200, "date": datetime(2024, 2, 10)},
        {"bike": "Mountain X", "type": "mountain", "mileage": 400, "date": datetime(2024, 2, 18)},
        {"bike": "City Cruiser", "type": "hybrid", "mileage": 150, "date": datetime(2024, 2, 22)},
        {"bike": "Road Racer", "type": "road", "mileage": 250, "date": datetime(2024, 3, 5)},
        {"bike": "Mountain X", "type": "mountain", "mileage": 350, "date": datetime(2024, 3, 12)},
    ]
    report = MonthlyReport(sample_records)
    return report.generate(datetime(2024, 3, 1))


if __name__ == "__main__":
    result = build_sample_report()
    print("Monthly Report Summary:")
    print(f"  Month: {result['month']}")
    print(f"  Total Services: {result['total_services']}")
    print(f"  Total Mileage: {result['total_mileage']}")
    print(f"  Bikes Serviced: {result['bikes_serviced']}")
    print(f"  Mileage Per Bike: {result['per_bike']}")
    print()
    print("Month-over-Month Comparison:")
    print(f"  Service Change: {result['comparison']['service_change']} "
          f"({result['comparison']['service_change_pct']}%)")
    print(f"  Mileage Change: {result['comparison']['mileage_change']} "
          f"({result['comparison']['mileage_change_pct']}%)")
