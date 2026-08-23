class LRUCache:

    def __init__(self, capacity: int):
        
        self.capacity = capacity
        self.map = {}
        self.head = Node(0, 0)
        self.tail = Node(0, 0)

        self.head.prev = None
        self.head.next = self.tail

        self.tail.prev = self.head
        self.tail.next = None

    def remove(self, node):

        node.prev.next = node.next
        node.next.prev = node.prev

    def add_to_tail(self, node):

        node.prev = self.tail.prev
        node.next = self.tail
        node.prev.next = node
        self.tail.prev = node

    def get(self, key: int) -> int:

        if key in self.map:

            node = self.map[key]
            self.remove( node)
            self.add_to_tail( node)

        else:

            return -1

        return node.value


    def put(self, key: int, value: int) -> None:

        if key in self.map:

            node = self.map[key]
            node.value = value

            self.remove(node)
            self.add_to_tail(node)

        elif key not in self.map:

            if self.capacity == len(self.map):

                lru = self.head.next
                self.remove(lru)

                del self.map[lru.key]

            node = Node( key, value)

            self.map[node.key] = node
            self.add_to_tail(node)


class Node:

    def __init__(self, key, value):

        self.key = key
        self.value = value
        self.prev = None
        self.next = None

    

