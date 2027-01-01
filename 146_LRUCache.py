class Node:
    def __init__(self, key):
        self.key = key
        self.val = None
        self.older = None
        self.newer = None


# linked list is pure magic
# I will forget how this work after 10 minutes
class LRUCache:
    def __init__(self, capacity: int):
        # we have a bi-direction linked list that keep track of the latest and oldest node
        # and a hash map to access the node fast
        self.capacity = capacity
        self.oldest = Node(None)
        self.newest = Node(None)
        self.oldest.newer = self.newest
        self.newest.older = self.oldest
        self.items = {}

    # drop the oldest node
    def _drop_oldest(self):
        drop = self.oldest.newer
        self.items.pop(drop.key)
        drop.newer.older = self.oldest
        self.oldest.newer = drop.newer

    # move one node to latest by
    def _move_latest(self, item):
        # connect the older/newer of target node
        if item.older is not None:
            item.older.newer = item.newer
            item.newer.older = item.older

        # move target to latest
        item.newer = self.newest
        item.older = self.newest.older
        self.newest.older.newer = item
        self.newest.older = item

    def get(self, key: int) -> int:
        if key in self.items:
            self._move_latest(self.items[key])
            return self.items[key].val
        return -1

    def put(self, key: int, value: int) -> None:
        item = self.items[key] if key in self.items else Node(key)
        item.val = value

        self.items[key] = item
        self._move_latest(item)

        if len(self.items) > self.capacity:
            self._drop_oldest()


def test(actions, values, excepted):
    cache = None
    result = []
    for i in range(len(actions)):
        action = actions[i]
        value = values[i]
        if action == "LRUCache":
            cache = LRUCache(value[0])
            result.append(None)
        elif action == "put":
            cache.put(value[0], value[1])
            result.append(None)
        elif action == "get":
            result.append(cache.get(value[0]))

    print(result, result == excepted)


test(
    ["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"],
    [[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]],
    [None, None, None, 1, None, -1, None, -1, 3, 4],
)
