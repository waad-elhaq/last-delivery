from datastructures.min_heap.minheap import MinHeap

heap = MinHeap()

heap.push((10, 1))
heap.push((3, 2))
heap.push((7, 3))
heap.push((1, 4))
heap.push((5, 5))

while not heap.is_empty():
    print(heap.pop())