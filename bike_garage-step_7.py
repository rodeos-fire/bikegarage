# === Stage 7: Поиск по нескольким словам ===
# Project: BikeGarage
def parse_search_terms(raw):
    """Split a raw query string into a list of search terms.

    Each term is a single word. A term prefixed with '-' is treated as
    an exclusion keyword and marked with a leading underscore so the
    caller can distinguish it from a plain inclusion term.
    """
    terms = []
    for token in raw.split():
        if token.startswith("-"):
            term = token[1:]
            if term:
                terms.append(f"_{term}")
        else:
            terms.append(token)
    return terms


def tokenize_terms(terms):
    """Normalize each term into a lower-cased list of words.

    Underscore-prefixed exclusions are converted into sets that
    contain a single negative marker token so the search loop can
    skip matching records against those words.
    """
    include = []
    exclude = []
    for term in terms:
        if term.startswith("_"):
            exclude.append({"_" + term[1:]})
        else:
            include.extend(term.lower().split())
    return include, exclude


def matches_any(bike, include_words, exclude_words):
    """Return True if the bike matches at least one include word and
    contains none of the exclude words in its searchable text."""
    haystack = " ".join(
        [bike.get("name", ""), bike.get("type", ""), bike.get("notes", "")]
    ).lower()
    for word in include_words:
        if word not in haystack:
            return False
    for group in exclude_words:
        for word in group:
            if word in haystack:
                return False
    return True


def search_bikes(bikes, query):
    """Search a list of bike dictionaries for records matching the
    supplied query.

    The query is a space separated string. Words that start with '-'
    are treated as exclusion keywords. Matching is case insensitive and
    considers the bike name, type and notes fields.
    """
    include_words, exclude_words = tokenize_terms(parse_search_terms(query))
    results = []
    for bike in bikes:
        if matches_any(bike, include_words, exclude_words):
            results.append(bike)
    return results


if __name__ == "__main__":
    sample = [
        {"name": "Racer X", "type": "mountain bike", "notes": "high mileage"},
        {"name": "City Cruiser", "type": "city bike", "notes": "low mileage"},
        {"name": "Speedster", "type": "road bike", "notes": "high speed"},
    ]
    print(search_bikes(sample, "bike -high"))
