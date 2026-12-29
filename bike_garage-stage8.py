# === Stage 8: Теги ===
# Project: BikeGarage
class Tag:
    def __init__(self, name, value):
        self.name = name
        self.value = value

    def __eq__(self, other):
        return isinstance(other, Tag) and self.name == other.name and self.value == other.value

    def __hash__(self):
        return hash((self.name, self.value))

    def __repr__(self):
        return f"Tag({self.name!r}, {self.value!r})"


class Bikes:
    def __init__(self):
        self._by_id = {}
        self._by_tag = {}

    def add_bike(self, bike):
        self._by_id[bike.id] = bike
        for tag in bike.tags:
            self._by_tag.setdefault(tag, set()).add(bike)

    def remove_bike(self, bike_id):
        bike = self._by_id.pop(bike_id, None)
        if bike is None:
            return False
        for tag in bike.tags:
            bucket = self._by_tag.get(tag)
            if bucket is not None:
                bucket.discard(bike)
                if not bucket:
                    del self._by_tag[tag]
        return True

    def find_by_tag(self, tag_name, tag_value=None):
        bucket = self._by_tag.get(tag_name)
        if bucket is None:
            return []
        if tag_value is None:
            return list(bucket)
        return [bike for bike in bucket if any(t.name == tag_name and t.value == tag_value for t in bike.tags)]

    def __len__(self):
        return len(self._by_id)
