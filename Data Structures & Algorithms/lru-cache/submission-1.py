class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity    
        self.num = 0    
        self.LRU = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self.LRU.keys(): return -1
        self.LRU.move_to_end(key)
        return self.LRU.get(key)

    def put(self, key: int, value: int) -> None:
        if key in self.LRU.keys():
            self.LRU.move_to_end(key)
            self.LRU[key] = value
            return 
        elif self.num == self.capacity:
            self.LRU.popitem(last=False)
            self.num -= 1
        
        self.LRU[key] = value
        self.num += 1
