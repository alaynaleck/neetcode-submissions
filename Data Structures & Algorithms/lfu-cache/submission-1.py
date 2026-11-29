class ListNode:
    def __init__(self, key: int = -1, value: int = -1):
        self.key = key
        self.value = value
        self.uses = 1
        self.prev = None
        self.next = None

class LRUCache:
    def __init__(self):
        self.cache = {}
        self.head = ListNode()
        self.tail = ListNode()
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0

    def length(self):
        return self.size
    
    def remove(self, key: int):
        if key not in self.cache:
            return

        node = self.cache[key]
        prev, nxt = node.prev, node.next
        prev.next, nxt.prev = nxt, prev
        del self.cache[key]
        self.size -= 1

    def add(self, node: ListNode):
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node
        self.cache[node.key] = node
        self.size += 1

class LFUCache:

    def __init__(self, capacity: int):
        self.cache = {} # key : node
        self.freq = {} # frequency : node (doubly linked list)
        self.minFreq = 0
        self.capacity = capacity

    def incrementUseCount(self, node):
        self.freq[node.uses].remove(node.key)
        
        # if the length of the bin we're removing frome is zero, minFrequency + 1
        if node.uses == self.minFreq and self.freq[node.uses].length() == 0:
            self.minFreq += 1

        # increment its usage
        node.uses += 1
        
        if node.uses not in self.freq:
            self.freq[node.uses] = LRUCache()

        self.freq[node.uses].add(node)
            
        
    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self.incrementUseCount(node)
        return node.value
        

    def put(self, key: int, value: int) -> None:

        if key in self.cache:
            node = self.cache[key]
            node.value = value
            self.incrementUseCount(node)
            return

        if len(self.cache) >= self.capacity:
            bucket = self.freq[self.minFreq]
            lfu = bucket.tail.prev              
            bucket.remove(lfu.key)
            del self.cache[lfu.key]

        node = ListNode(key, value)
        self.cache[key] = node
        if 1 not in self.freq:
            self.freq[1] = LRUCache()
        self.freq[1].add(node)
        self.minFreq = 1

# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)