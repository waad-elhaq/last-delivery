def clarke_wright(
    distances,
    demands,
    capacity=None,
    num_vehicles=None,
    trace=None,
    vehicle_capacities=None,
    balance=False,
):
    def record(event, **payload):
        if trace is not None:
            trace.append({"event": event, **payload})

    if vehicle_capacities is None:
        if capacity is None or num_vehicles is None:
            raise ValueError("Provide capacity and num_vehicles or vehicle_capacities.")
        vehicle_capacities = [capacity] * num_vehicles
    else:
        vehicle_capacities = [int(value) for value in vehicle_capacities]
        if not vehicle_capacities or any(value <= 0 for value in vehicle_capacities):
            raise ValueError("Vehicle capacities must be positive.")

    def can_assign(route_demands_to_check):
        available = sorted(vehicle_capacities, reverse=True)
        for route_demand in sorted(route_demands_to_check, reverse=True):
            vehicle_index = next(
                (index for index, vehicle_capacity in enumerate(available)
                 if vehicle_capacity >= route_demand),
                None,
            )
            if vehicle_index is None:
                return False
            available.pop(vehicle_index)
        return True

    def assigned_capacities(current_routes):
        ordered_routes = sorted(
            enumerate(current_routes),
            key=lambda item: sum(demands[customer] for customer in item[1]),
            reverse=True,
        )
        available = sorted(vehicle_capacities, reverse=True)
        assignments = [None] * len(current_routes)
        for route_index, route in ordered_routes:
            route_demand = sum(demands[customer] for customer in route)
            vehicle_index = next(
                index for index, vehicle_capacity in enumerate(available)
                if vehicle_capacity >= route_demand
            )
            assignments[route_index] = available.pop(vehicle_index)
        return assignments

    n = len(demands)

    routes = {
        i: [i]
        for i in range(1, n)
    }

    route_demands = {
        i: demands[i]
        for i in range(1, n)
    }

    record(
        "initial_routes",
        routes=[route[:] for route in routes.values()],
        route_demands=route_demands.copy(),
    )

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

    savings.sort(reverse=True)

    for saving, i, j in savings:

        record(
            "consider_saving",
            saving=float(saving),
            from_customer=i,
            to_customer=j,
            routes=[route[:] for route in routes.values()],
        )

        if len(routes) <= len(vehicle_capacities):
            record(
                "stop_vehicle_limit",
                route_count=len(routes),
                routes=[route[:] for route in routes.values()],
            )
            break

        route_i = next(
            (
                key for key, route in routes.items()
                if route[-1] == i
            ),
            None
        )

        route_j = next(
            (
                key for key, route in routes.items()
                if route[0] == j
            ),
            None
        )

        if route_i is None or route_j is None:
            record(
                "reject_saving",
                reason="endpoint_not_available",
                routes=[route[:] for route in routes.values()],
            )
            continue

        if route_i == route_j:
            record(
                "reject_saving",
                reason="same_route",
                routes=[route[:] for route in routes.values()],
            )
            continue

        combined_demand = (
            route_demands[route_i]
            + route_demands[route_j]
        )

        route_demands_to_check = [
            route_demands[key]
            for key in routes
            if key not in (route_i, route_j)
        ] + [combined_demand]

        if len(route_demands_to_check) > len(vehicle_capacities):
            merge_is_feasible = all(
                route_demand <= max(vehicle_capacities)
                for route_demand in route_demands_to_check
            )
        else:
            merge_is_feasible = can_assign(route_demands_to_check)

        if not merge_is_feasible:
            record(
                "reject_saving",
                reason="capacity",
                combined_demand=combined_demand,
                capacities=vehicle_capacities[:],
                routes=[route[:] for route in routes.values()],
            )
            continue

        routes[route_i] = (
            routes[route_i] + routes[route_j]
        )

        route_demands[route_i] = combined_demand

        del routes[route_j]
        del route_demands[route_j]

        record(
            "merge_routes",
            saving=float(saving),
            from_customer=i,
            to_customer=j,
            merged_route=routes[route_i][:],
            merged_demand=combined_demand,
            routes=[route[:] for route in routes.values()],
        )

    if len(routes) > len(vehicle_capacities) or not can_assign(
        [route_demands[key] for key in routes]
    ):

        raise ValueError(
            "No feasible solution found within the "
            "available number of vehicles."
        )

    final_routes = list(routes.values())
    if balance:
        final_routes = rebalance_routes(
            final_routes,
            distances,
            demands,
            vehicle_capacities,
            trace=trace,
        )

    record(
        "complete",
        routes=[route[:] for route in final_routes],
        route_demands=[sum(demands[customer] for customer in route) for route in final_routes],
        assigned_capacities=assigned_capacities(final_routes),
    )

    return final_routes


def rebalance_routes(routes, distances, demands, vehicle_capacities, trace=None):
    current_routes = [route[:] for route in routes]
    capacities = sorted(int(value) for value in vehicle_capacities)

    def assignable(route_list):
        available = capacities[:]
        assignments = [None] * len(route_list)
        ordered = sorted(
            enumerate(route_list),
            key=lambda item: sum(demands[customer] for customer in item[1]),
            reverse=True,
        )
        for route_index, route in ordered:
            load = sum(demands[customer] for customer in route)
            candidates = [
                (index, capacity)
                for index, capacity in enumerate(available)
                if capacity >= load
            ]
            if not candidates:
                return None
            vehicle_index, vehicle_capacity = min(candidates, key=lambda item: item[1])
            assignments[route_index] = vehicle_capacity
            available.pop(vehicle_index)
        return assignments

    def loads(route_list):
        return [sum(demands[customer] for customer in route) for route in route_list]

    def route_distance(route):
        sequence = [0] + route + [0]
        return sum(
            distances[sequence[index]][sequence[index + 1]]
            for index in range(len(sequence) - 1)
        )

    def route_turn_penalty(route):
        sequence = [0] + route + [0]
        penalty = 0.0
        for index in range(1, len(sequence) - 1):
            previous_point = sequence[index - 1]
            current_point = sequence[index]
            next_point = sequence[index + 1]
            incoming = (
                distances[previous_point][current_point],
                distances[current_point][previous_point],
            )
            outgoing = (
                distances[current_point][next_point],
                distances[next_point][current_point],
            )
            incoming_length = incoming[0]
            outgoing_length = outgoing[0]
            if incoming_length <= 1e-9 or outgoing_length <= 1e-9:
                continue

            direct = distances[previous_point][next_point]
            penalty += max(
                0.0,
                1.0 - (direct * direct - incoming_length * incoming_length - outgoing_length * outgoing_length)
                / (2.0 * incoming_length * outgoing_length),
            )
        return penalty

    def metrics(route_list):
        route_loads = loads(route_list)
        route_lengths = [route_distance(route) for route in route_list]
        return (
            max(route_lengths) - min(route_lengths),
            max(route_loads) - min(route_loads),
            sum(route_lengths),
            sum(route_turn_penalty(route) for route in route_list),
        )

    def record(event, **payload):
        if trace is not None:
            trace.append({"event": event, **payload})

    while True:
        current_metrics = metrics(current_routes)
        best = None

        for source_index, source_route in enumerate(current_routes):
            if len(source_route) <= 1:
                continue
            for customer_position, customer in enumerate(source_route):
                for target_index in range(len(current_routes)):
                    if target_index == source_index:
                        continue
                    shortened = source_route[:customer_position] + source_route[customer_position + 1:]
                    for insert_position in range(len(current_routes[target_index]) + 1):
                        candidate_routes = [route[:] for route in current_routes]
                        candidate_routes[source_index] = shortened
                        candidate_routes[target_index] = (
                            current_routes[target_index][:insert_position]
                            + [customer]
                            + current_routes[target_index][insert_position:]
                        )
                        if assignable(candidate_routes) is None:
                            continue
                        candidate_metrics = metrics(candidate_routes)
                        current_total_distance = current_metrics[2]
                        current_turn_penalty = current_metrics[3]
                        if candidate_metrics[2] > current_total_distance * 1.10:
                            continue
                        if candidate_metrics[3] > current_turn_penalty + 0.35:
                            continue
                        if candidate_metrics[0] < current_metrics[0] or (
                            candidate_metrics[0] == current_metrics[0]
                            and candidate_metrics[1] < current_metrics[1] - 1e-9
                        ):
                            if best is None or candidate_metrics < best[0]:
                                best = (candidate_metrics, candidate_routes, customer)

        if best is None:
            break

        previous_routes = current_routes
        _, current_routes, moved_customer = best
        record(
            "rebalance_move",
            customer=moved_customer,
            routes=[route[:] for route in current_routes],
            loads=loads(current_routes),
            lengths=[round(route_distance(route), 2) for route in current_routes],
            assigned_capacities=assignable(current_routes),
            affected_routes=[
                index for index, route in enumerate(current_routes)
                if route != previous_routes[index]
            ],
        )

    return current_routes
