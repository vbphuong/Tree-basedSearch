import heapq

class PriorityQueue:
    def __init__(self):
        self.elements = []
        self.counter = 0 

    def append(self, item, priority):
        # priority -> state -> counter , cnay là cho note 2 trong mục search algorithm
        heapq.heappush(
            self.elements,
            (priority, item.state, self.counter, item)
        )
        self.counter += 1

    def pop(self):
        return heapq.heappop(self.elements)[3]

    def __len__(self):
        return len(self.elements)