class SessionMemory:
    def __init__(self):
        self.data = {}

    def store(self, key, value):
        self.data[key] = value

    def recall(self, key):
        return self.data.get(key)

    def delete(self, key):
        if key in self.data:
            del self.data[key]
            return True
        return False

    def clear(self):
        self.data.clear()

    def all(self):
        return self.data
