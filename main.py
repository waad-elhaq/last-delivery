from classes.vehicule.vehicule import Vehicule
from classes.commande.commande import Commande
from classes.roundabout.roundabout import Roundabout
from classes.route.route import Route
from datastructures.graph.graph import Graph

from algorithms.knapsack.knapsack import knapsack
from algorithms.dijkstra.dijkstra import dijkstra
from algorithms.greedy.greedy import greedy_route
from algorithms.sliding_window.sliding_window import select_commandes

# ============================================================
# DATA GENERATIONpy --version

# ============================================================

vehicules = Vehicule.generate_vehicules(5)
roundabouts = Roundabout.generate_roundabouts(10)
routes = Route.generate_routes(roundabouts, 15)
commands = Commande.generate_commandes(20, roundabouts)

city = Graph(routes)

# ============================================================
# VEHICLES
# ============================================================

print("=" * 60)
print("VEHICLES")
print("=" * 60)

for vehicule in vehicules:
    print(vehicule)


# ============================================================
# ROUNDABOUTS
# ============================================================

print("\n" + "=" * 60)
print("ROUNDABOUTS")
print("=" * 60)

for roundabout in roundabouts:
    print(roundabout)


# ============================================================
# ORDERS
# ============================================================

print("\n" + "=" * 60)
print("ORDERS")
print("=" * 60)

for commande in commands:
    print(commande)


# ============================================================
# GRAPH
# ============================================================

print("\n" + "=" * 60)
print("ROAD NETWORK")
print("=" * 60)

for node_id, routes in city.adjacency_list.items():
    neighbors = [route.ra2.id for route in routes]
    print(f"Roundabout {node_id} -> {neighbors}")

# --------------------------------------------------
# Sliding window
# --------------------------------------------------

selected, total_priority, total_volume = select_commandes(commands, vehicules[0].capacity)
print("\n" + "=" * 50)
print("SELECTED COMMANDES WITH SLIDING WINDOW")
print("=" * 50)

for commande in selected:
    print(commande)


print("\nTotal volume   :", total_volume)
print("Vehicle capacity:", vehicules[0].capacity)
print("Total priority :", total_priority)
# ============================================================
# KNAPSACK
# ============================================================

print("\n" + "=" * 60)
print("KNAPSACK")
print("=" * 60)

vehicle = vehicules[0]

selected, total_volume, total_priority = knapsack(
    commands,
    vehicle.capacity
)

print(f"Vehicle capacity : {vehicle.capacity}")
print(f"Total volume     : {total_volume}")
print(f"Total priority   : {total_priority}")

print("\nSelected commands:")

for commande in selected:
    print(
        f"  Command {commande.id}"
        f" | Volume: {commande.volume}"
        f" | Priority: {commande.priority}"
        f" | Destination: {commande.destination.name}"
    )


# ============================================================
# DIJKSTRA
# ============================================================

print("\n" + "=" * 60)
print("DIJKSTRA")
print("=" * 60)

start = roundabouts[0]
destination = roundabouts[3]

distance, path = dijkstra(
    city,
    start.id,
    destination.id
)

print(f"From     : {start.name}")
print(f"To       : {destination.name}")
print(f"Distance : {distance}")

print("Path     :", " -> ".join(
    f"R{id}" for id in path
))


# ============================================================
# GREEDY ROUTE
# ============================================================

print("\n" + "=" * 60)
print("GREEDY DELIVERY ROUTE")
print("=" * 60)

route, total_distance = greedy_route(
    city,
    selected,
    roundabouts[0]
)

print(f"Starting point : {roundabouts[0].name}")
print(f"Distance       : {total_distance}")

print("\nRoute:")

for roundabout_id in route:
    roundabout = roundabouts[roundabout_id - 1]
    print(f"  -> {roundabout.name}")


# ============================================================
# END
# ============================================================

print("\n" + "=" * 60)
print("ALL TESTS COMPLETED")
print("=" * 60)