# === Stage 6: Текстовый поиск ===
# Project: BikeGarage
def find_bikes_with_highlight(bikes, query):
    query = query.strip().lower()
    results = []
    for bike in bikes:
        matches = []
        for field in ("name", "type"):
            value = getattr(bike, field, "")
            if query in str(value).lower():
                matches.append(field)
        if matches:
            results.append((bike, matches))
    return results


def render_bike_line(bike, matches):
    line = f"{bike.name} [{bike.type}] mileage: {bike.mileage} km"
    if matches:
        tokens = line.split()
        for index, token in enumerate(tokens):
            lowered = token.lower()
            if lowered == bike.name.lower() and "name" in matches:
                tokens[index] = "*" + token + "*"
            elif lowered == bike.type.lower() and "type" in matches:
                tokens[index] = "*" + token + "*"
    return " ".join(tokens)


def search_bikes(bikes, query):
    found = find_bikes_with_highlight(bikes, query)
    if not found:
        return [f"No bikes found matching '{query}'."]
    output = [f"Search results for '{query}':"]
    for bike, matches in found:
        display = render_bike_line(bike, matches)
        output.append(display)
    return output
