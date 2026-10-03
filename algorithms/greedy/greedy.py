from algorithms.dijkstra.dijkstra import dijkstra


def greedy_route(graph, commandes, start):

    if not commandes:
        return [start.id], 0

    # Keep only unique destinations
    destinations = {}

    for commande in commandes:
        destinations[commande.destination.id] = commande.destination

    remaining = set(destinations.keys())

    current = start
    route = [start.id]
    total_distance = 0

    while remaining:

        nearest_destination = None
        nearest_distance = float("inf")
        nearest_path = []

        # Find the closest unvisited destination
        for destination_id in remaining:

            distance, path = dijkstra(
                graph,
                current.id,
                destination_id
            )

            # Ignore unreachable destinations
            if distance == float("inf"):
                continue

            if distance < nearest_distance:
                nearest_distance = distance
                nearest_destination = destination_id
                nearest_path = path

        # No reachable destination
        if nearest_destination is None:
            raise ValueError(
                "Some command destinations are unreachable "
                "from the current roundabout."
            )

        # Add the shortest path to the complete route
        # Avoid duplicating the current roundabout.
        route.extend(nearest_path[1:])

        total_distance += nearest_distance

        # Move to the selected destination
        current = destinations[nearest_destination]

        # All commands at this destination are delivered
        remaining.remove(nearest_destination)

    return route, total_distance
