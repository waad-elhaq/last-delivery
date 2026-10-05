from datastructures.min_heap.minheap import MinHeap


def dijkstra(graph, start_id, end_id):

    if start_id not in graph.adjacency_list:
        return float("inf"), []

    if end_id not in graph.adjacency_list:
        return float("inf"), []

    distances = {
        roundabout_id: float("inf")
        for roundabout_id in graph.adjacency_list
    }

    previous = {
        roundabout_id: None
        for roundabout_id in graph.adjacency_list
    }

    distances[start_id] = 0

    priority_queue = MinHeap()
    priority_queue.push((0, start_id))

    while not priority_queue.is_empty():

        current_distance, current_id = priority_queue.pop()

        # Ignore an outdated entry
        if current_distance > distances[current_id]:
            continue

        # Destination reached
        if current_id == end_id:
            break

        for route in graph.adjacency_list[current_id]:

            neighbor_id = route.ra2.id

            new_distance = current_distance + route.distance

            if new_distance < distances[neighbor_id]:

                distances[neighbor_id] = new_distance
                previous[neighbor_id] = current_id

                priority_queue.push(
                    (new_distance, neighbor_id)
                )

    if distances[end_id] == float("inf"):
        return float("inf"), []

    # Reconstruct path
    path = []

    current = end_id

    while current is not None:

        path.append(current)

        current = previous[current]

    path.reverse()

    return distances[end_id], path