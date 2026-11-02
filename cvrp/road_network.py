import osmnx as ox
import networkx as nx

def reconstruct_route(G, location_nodes, customer_route):

    # Add depot at the beginning and end
    sequence = [0] + customer_route + [0]

    complete_path = []

    total_distance = 0

    for i in range(len(sequence) - 1):

        source_index = sequence[i]
        destination_index = sequence[i + 1]

        source = location_nodes[source_index]
        destination = location_nodes[destination_index]

        # Get the shortest road path
        path = nx.shortest_path(
            G,
            source,
            destination,
            weight="length"
        )

        # Calculate road distance
        distance = nx.shortest_path_length(
            G,
            source,
            destination,
            weight="length"
        )

        total_distance += distance

        # Avoid duplicating the connecting node
        if i == 0:
            complete_path.extend(path)
        else:
            complete_path.extend(path[1:])

    return complete_path, total_distance

def download_road_network(place):

    print("Downloading road network...")

    G = ox.graph_from_place(
        place,
        network_type="drive",
        simplify=True
    )

    # Ensure edge lengths are available
    G = ox.distance.add_edge_lengths(G)

    return G


def snap_locations(G, depot, customers):

    locations = [depot] + customers

    nodes = []

    for location in locations:

        node = ox.distance.nearest_nodes(
            G,
            X=location["lon"],
            Y=location["lat"]
        )

        nodes.append(node)

    return nodes