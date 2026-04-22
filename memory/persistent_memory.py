import json, os

class PersistentMemory:
    def __init__(self, filename="memory_store.json"):
        self.filename = filename
        if not os.path.exists(self.filename):
            with open(self.filename, "w") as f:
                json.dump({}, f)

    def _load(self):
        with open(self.filename, "r") as f:
            return json.load(f)

    def _save(self, data):
        with open(self.filename, "w") as f:
            json.dump(data, f, indent=2)

    def store(self, key, value):
        data = self._load()
        data[key] = value
        self._save(data)

    def recall(self, key):
        return self._load().get(key)

    def delete(self, key):
        data = self._load()
        if key in data:
            del data[key]
            self._save(data)
            return True
        return False
