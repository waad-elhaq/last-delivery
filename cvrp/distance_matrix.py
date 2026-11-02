import networkx as nx
import numpy as np

def calculate_distance_matrix(G, nodes):

    n = len(nodes)

    distances = np.zeros((n, n))

    for i, source in enumerate(nodes):

        shortest_paths = nx.single_source_dijkstra_path_length(
            G,
            source,
            weight="length"
        )

        for j, destination in enumerate(nodes):

            if destination not in shortest_paths:

                raise ValueError(
                    f"No road path between locations {i} and {j}"
                )

            distances[i][j] = shortest_paths[destination]

    return distances