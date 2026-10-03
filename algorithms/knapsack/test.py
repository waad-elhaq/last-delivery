
from knapsack import knapsack

from classes.commande.commande import Commande
from classes.roundabout.roundabout import Roundabout


# Create destinations
r1 = Roundabout("R1", 10, 10)
r2 = Roundabout("R2", 20, 20)
r3 = Roundabout("R3", 30, 30)
r4 = Roundabout("R4", 40, 40)


# Create commands
commandes = [
    Commande(40, 10, r1),
    Commande(20, 6, r2),
    Commande(25, 7, r3),
    Commande(10, 3, r4),
]


# Vehicle capacity
capacity = 50


# Solve
selected, total_volume, total_priority = knapsack(
    commandes,
    capacity
)


# Display result
print("Selected commands:")

for commande in selected:
    print(commande)

print()
print("Total volume:", total_volume)
print("Total priority:", total_priority)

