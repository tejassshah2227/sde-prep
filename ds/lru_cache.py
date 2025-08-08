class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}  # HashMap to store key -> Node
        
        # Dummy head and tail to make operations easier
        self.head = Node(0, 0)  # Most Recently Used (MRU)
        self.tail = Node(0, 0)  # Least Recently Used (LRU)
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node):
        """Removes a node from the linked list."""
        prev, nxt = node.prev, node.next
        prev.next, nxt.prev = nxt, prev

    
    def add_to_front(self, node_to_add):
        node_to_add.next = self.head.next
        node_to_add.prev = self.head
        self.head.next.prev = node_to_add
        self.head.next = node_to_add
        
    def get(self, key: int) -> int:
        """Returns the value of the key if present, else -1."""
        if key in self.cache:
            node = self.cache[key]
            self._remove(node)  # Remove from current position
            self.add_to_front(node)  # Move to front
            return node.value
        return -1

    def put(self, key: int, value: int) -> None:
        """Updates the value if key exists, otherwise inserts a new key-value pair."""
        if key in self.cache:
            self._remove(self.cache[key])
        
        newnode = Node(key, value)
        self.cache[key] = newnode
        
        self.add_to_front(newnode)
        
        if len(self.cache) > self.capacity:
            lru = self.tail.prev
            self._remove(lru)
            del self.cache[lru.key]
    
    def print_cache(self):
        """Prints the cache in the order from MRU to LRU."""
        current = self.head.next
        cache_state = []
        while current != self.tail:
            cache_state.append(f"{current.key}={current.value}")
            current = current.next
        print(" -> ".join(cache_state))

# Example Usage
lRUCache = LRUCache(2)
lRUCache.put(1, 1)   # Cache: {1=1}
lRUCache.put(2, 2)   # Cache: {1=1, 2=2}
print("\nPrinting cache")
lRUCache.print_cache()
print(lRUCache.get(1))  # Returns 1 (Moves 1 to front, 2 becomes LRU)
print("\nPrinting cache")
lRUCache.print_cache()
lRUCache.put(3, 3)   # LRU is 2, evicts key 2, Cache: {1=1, 3=3}
print(lRUCache.get(2))  # Returns -1 (not found)
lRUCache.put(4, 4)   # LRU is 1, evicts key 1, Cache: {4=4, 3=3}
print(lRUCache.get(1))  # Returns -1 (not found)
print(lRUCache.get(3))  # Returns 3
print(lRUCache.get(4))  # Returns 4



