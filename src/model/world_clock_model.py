from datetime import datetime, timezone, timedelta


CITIES_DEFAULT = [
    {"name": "Beijing", "country": "CN", "flag": "\U0001F1E8\U0001F1F3", "offset": 8},
    {"name": "Tokyo", "country": "JP", "flag": "\U0001F1EF\U0001F1F5", "offset": 9},
    {"name": "New York", "country": "US", "flag": "\U0001F1FA\U0001F1F8", "offset": -4},
    {"name": "London", "country": "GB", "flag": "\U0001F1EC\U0001F1E7", "offset": 1},
    {"name": "Sydney", "country": "AU", "flag": "\U0001F1E6\U0001F1FA", "offset": 10},
    {"name": "Paris", "country": "FR", "flag": "\U0001F1EB\U0001F1F7", "offset": 2},
    {"name": "Dubai", "country": "AE", "flag": "\U0001F1E6\U0001F1EA", "offset": 4},
    {"name": "Mumbai", "country": "IN", "flag": "\U0001F1EE\U0001F1F3", "offset": 5.5},
    {"name": "Singapore", "country": "SG", "flag": "\U0001F1F8\U0001F1EC", "offset": 8},
    {"name": "Berlin", "country": "DE", "flag": "\U0001F1E9\U0001F1EA", "offset": 2},
]

CITIES_AVAILABLE = [
    {"name": "Los Angeles", "country": "US", "flag": "\U0001F1FA\U0001F1F8", "offset": -7},
    {"name": "Chicago", "country": "US", "flag": "\U0001F1FA\U0001F1F8", "offset": -5},
    {"name": "Vancouver", "country": "CA", "flag": "\U0001F1E8\U0001F1E6", "offset": -7},
    {"name": "Toronto", "country": "CA", "flag": "\U0001F1E8\U0001F1E6", "offset": -4},
    {"name": "Mexico City", "country": "MX", "flag": "\U0001F1F2\U0001F1FD", "offset": -5},
    {"name": "São Paulo", "country": "BR", "flag": "\U0001F1E7\U0001F1F7", "offset": -3},
    {"name": "Buenos Aires", "country": "AR", "flag": "\U0001F1E6\U0001F1F7", "offset": -3},
    {"name": "Cairo", "country": "EG", "flag": "\U0001F1EA\U0001F1EC", "offset": 2},
    {"name": "Johannesburg", "country": "ZA", "flag": "\U0001F1FF\U0001F1E6", "offset": 2},
    {"name": "Lagos", "country": "NG", "flag": "\U0001F1F3\U0001F1EC", "offset": 1},
    {"name": "Nairobi", "country": "KE", "flag": "\U0001F1F0\U0001F1EA", "offset": 3},
    {"name": "Moscow", "country": "RU", "flag": "\U0001F1F7\U0001F1FA", "offset": 3},
    {"name": "Istanbul", "country": "TR", "flag": "\U0001F1F9\U0001F1F7", "offset": 3},
    {"name": "Tehran", "country": "IR", "flag": "\U0001F1EE\U0001F1F7", "offset": 3.5},
    {"name": "Rome", "country": "IT", "flag": "\U0001F1EE\U0001F1F9", "offset": 1},
    {"name": "Madrid", "country": "ES", "flag": "\U0001F1EA\U0001F1F8", "offset": 1},
    {"name": "Amsterdam", "country": "NL", "flag": "\U0001F1F3\U0001F1F1", "offset": 1},
    {"name": "Zurich", "country": "CH", "flag": "\U0001F1E8\U0001F1ED", "offset": 1},
    {"name": "Stockholm", "country": "SE", "flag": "\U0001F1F8\U0001F1EA", "offset": 1},
    {"name": "Dublin", "country": "IE", "flag": "\U0001F1EE\U0001F1EA", "offset": 0},
    {"name": "Seoul", "country": "KR", "flag": "\U0001F1F0\U0001F1F7", "offset": 9},
    {"name": "Hong Kong", "country": "HK", "flag": "\U0001F1ED\U0001F1F0", "offset": 8},
    {"name": "Bangkok", "country": "TH", "flag": "\U0001F1F9\U0001F1ED", "offset": 7},
    {"name": "Jakarta", "country": "ID", "flag": "\U0001F1EE\U0001F1E9", "offset": 7},
    {"name": "Manila", "country": "PH", "flag": "\U0001F1F5\U0001F1ED", "offset": 8},
    {"name": "Auckland", "country": "NZ", "flag": "\U0001F1F3\U0001F1FF", "offset": 12},
]

ALL_CITIES = CITIES_DEFAULT + CITIES_AVAILABLE


class WorldClockModel:
    def __init__(self):
        self.cities = list(CITIES_DEFAULT)
        self.times = {}

    def update(self):
        now_utc = datetime.now(timezone.utc)
        for city in self.cities:
            tz = timezone(timedelta(hours=city["offset"]))
            local_time = now_utc.astimezone(tz)
            self.times[city["name"]] = local_time.strftime("%H:%M:%S")

    def add_city(self, city: dict):
        if city not in self.cities:
            self.cities.append(city)

    def remove_city(self, name: str):
        self.cities = [c for c in self.cities if c["name"] != name]
        self.times.pop(name, None)

    def get_available_cities(self):
        current_names = {c["name"] for c in self.cities}
        return [c for c in ALL_CITIES if c["name"] not in current_names]
