def clarke_wright(distances, demands, capacity, num_vehicles):

    n = len(demands)

    # Each customer initially has an individual route.
    # Customer indices start at 1 because index 0 is the depot.

    routes = {
        i: [i]
        for i in range(1, n)
    }

    # Calculate the demand of each route
    route_demands = {
        i: demands[i]
        for i in range(1, n)
    }

    # Calculate directed savings
    savings = []

    for i in range(1, n):

        for j in range(1, n):

            if i == j:
                continue

            saving = (
                distances[i][0]
                + distances[0][j]
                - distances[i][j]
            )

            savings.append((saving, i, j))

    # Sort in descending order
    savings.sort(reverse=True)

    # Process savings
    for saving, i, j in savings:

        if len(routes) <= num_vehicles:
            break

        # Find route ending at i
        route_i = next(
            (
                key for key, route in routes.items()
                if route[-1] == i
            ),
            None
        )

        # Find route starting at j
        route_j = next(
            (
                key for key, route in routes.items()
                if route[0] == j
            ),
            None
        )

        # Both customers must belong to different routes
        if route_i is None or route_j is None:
            continue

        if route_i == route_j:
            continue

        # Check vehicle capacity
        combined_demand = (
            route_demands[route_i]
            + route_demands[route_j]
        )

        if combined_demand > capacity:
            continue

        # Merge routes
        routes[route_i] = (
            routes[route_i] + routes[route_j]
        )

        route_demands[route_i] = combined_demand

        # Remove the second route
        del routes[route_j]
        del route_demands[route_j]

    # Verify that the vehicle limit was respected
    if len(routes) > num_vehicles:

        raise ValueError(
            "No feasible solution found within the "
            "available number of vehicles."
        )

    return list(routes.values())