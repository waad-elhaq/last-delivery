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
    routes = clarke_wright(
        distances,
        demands,
        VEHICLE_CAPACITY,
        NUM_VEHICLES
    )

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