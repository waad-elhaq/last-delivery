class MinHeap:

    def __init__(self):
        self.heap = []

    def is_empty(self):
        return len(self.heap) == 0

    def push(self, item):
        self.heap.append(item)
        self._heapify_up(len(self.heap) - 1)

    def pop(self):
        if self.is_empty():
            raise IndexError("Cannot pop from an empty heap")

        if len(self.heap) == 1:
            return self.heap.pop()

        root = self.heap[0]

        self.heap[0] = self.heap.pop()

        self._heapify_down(0)

        return root

    def _heapify_up(self, index):

        while index > 0:

            parent = (index - 1) // 2

            if self.heap[index] >= self.heap[parent]:
                break

            self.heap[index], self.heap[parent] = \
                self.heap[parent], self.heap[index]

            index = parent

    def _heapify_down(self, index):

        size = len(self.heap)

        while True:

            left = 2 * index + 1
            right = 2 * index + 2

            smallest = index

            if left < size and self.heap[left] < self.heap[smallest]:
                smallest = left

            if right < size and self.heap[right] < self.heap[smallest]:
                smallest = right

            if smallest == index:
                break

            self.heap[index], self.heap[smallest] = \
                self.heap[smallest], self.heap[index]

            index = smallest