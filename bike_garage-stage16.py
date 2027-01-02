# === Stage 16: Текстовая гистограмма ===
# Project: BikeGarage
from collections import Counter


def histogram_miles(miles_values):
    """Return a text histogram of miles values using block characters."""
    if not miles_values:
        return "No data to display."
    counts = Counter(miles_values)
    max_count = max(counts.values())
    block = "#"
    lines = []
    for value in sorted(counts.keys()):
        frequency = counts[value]
        bars = block * (frequency // max_count + 1)
        lines.append(f"{value:>10} | {bars}")
    return "\n".join(lines)


def plot_miles_distribution(miles_values):
    """Print a text histogram of the miles field distribution."""
    print(histogram_miles(miles_values))
