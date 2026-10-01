from classes.vehicule.vehicule import Vehicule
from classes.commande.commande import Commande
from classes.roundabout.roundabout import Roundabout
from classes.route.route import Route
from datastructures.graph.graph import Graph

vehicules = Vehicule.generate_vehicules(5)
roundabouts = Roundabout.generate_roundabouts(10)
routes = Route.generate_routes(roundabouts, 15)
commandes = Commande.generate_commandes(20, roundabouts)

# Build the road network
city = Graph(routes)

# Display results
print("=== VEHICLES ===")
for v in vehicules:
    print(v)

#print("\n=== ROAD NETWORK ===")
#city.display()

print("\n=== ORDERS ===")
for c in commandes:
    print(c)