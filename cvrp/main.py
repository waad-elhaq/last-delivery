from data import (
    DEPOT,
    CUSTOMERS,
    VEHICLE_CAPACITY,
    NUM_VEHICLES,
    PLACE
)

from road_network import (
    download_road_network,
    snap_locations,
    reconstruct_route
)

from distance_matrix import calculate_distance_matrix
from cws import clarke_wright
from visualization import visualize_routes


def main():

    # 1. Download road network
    G = download_road_network(PLACE)

    # 2. Snap depot and customers to road nodes
    location_nodes = snap_locations(
        G,
        DEPOT,
        CUSTOMERS
    )

    # 3. Build demand vector
    demands = [0] + [
        customer["demand"]
        for customer in CUSTOMERS
    ]

    # 4. Calculate road distance matrix
    distances = calculate_distance_matrix(
        G,
        location_nodes
    )

    # 5. Run Clarke & Wright
    algorithm_trace = []

    routes = clarke_wright(
        distances,
        demands,
        VEHICLE_CAPACITY,
        NUM_VEHICLES,
        trace=algorithm_trace,
    )

    print("\n========== CLARKE-WRIGHT TRACE ==========")
    for step, event in enumerate(algorithm_trace, start=1):
        event_name = event["event"]

        if event_name == "initial_routes":
            print(f"Step {step}: start with routes {event['routes']}")
        elif event_name == "consider_saving":
            print(
                f"Step {step}: consider saving between "
                f"C{event['from_customer']} and C{event['to_customer']} "
                f"({event['saving']:.2f})"
            )
        elif event_name == "merge_routes":
            print(
                f"Step {step}: merge -> {event['merged_route']} "
                f"(load {event['merged_demand']}/{VEHICLE_CAPACITY})"
            )
        elif event_name == "reject_saving":
            print(f"Step {step}: reject candidate ({event['reason']})")
        elif event_name == "stop_vehicle_limit":
            print(f"Step {step}: stop at {event['route_count']} vehicle routes")
        elif event_name == "complete":
            print(f"Step {step}: final routes {event['routes']}")

    print("\n========== CVRP RESULTS ==========")

    road_paths = []

    total_distance = 0

    for index, route in enumerate(routes):

        road_path, distance = reconstruct_route(
            G,
            location_nodes,
            route
        )

        road_paths.append(road_path)

        total_distance += distance

        route_demand = sum(
            demands[customer]
            for customer in route
        )

        print(f"\nVehicle {index + 1}")
        print(f"Customers: {route}")
        print(f"Demand: {route_demand}/{VEHICLE_CAPACITY}")
        print(f"Distance: {distance / 1000:.2f} km")

    print("\n==================================")
    print(f"Number of vehicles: {len(routes)}")
    print(f"Total distance: {total_distance / 1000:.2f} km")

    # 6. Visualize
    m = visualize_routes(
        G,
        routes,
        road_paths,
        location_nodes
    )

    m.save("cvrp_result.html")

    print("\nMap saved to cvrp_result.html")


if __name__ == "__main__":
    main()
