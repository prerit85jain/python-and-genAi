from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.cache = OrderedDict()
        self.capacity = capacity

    def access(self, key):
        if key in self.cache:
            self.cache.move_to_end(key)
        else:
            if len(self.cache) >= self.capacity:
                self.cache.popitem(last=False)
            self.cache[key] = True

    def get_cache(self):
        return list(self.cache.keys())

cache = LRUCache(3)
operations = ["A", "B", "C", "A", "D"]
for op in operations:
    cache.access(op)

print("Cache:", cache.get_cache())
