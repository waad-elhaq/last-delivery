import random

class Route:
    __id=1
    def __init__(self, ra1, ra2, distance):
        self.__id = Route.__id
        Route.__id+=1
        self.ra1 = ra1
        self.ra2 = ra2
        self.distance = distance

    @property
    def id(self):
        return self.__id

    def __str__(self):
        return f"Id : {self.id}, {self.ra1.name} -> {self.ra2.name}, Distance : {self.distance}"
    
    @classmethod
    def generate_routes(cls, roundabouts, n):
        max_routes = len(roundabouts) * (len(roundabouts) - 1) // 2

        if n < len(roundabouts) - 1 or n > max_routes:
            raise ValueError(
                f"Number of routes must be between "
                f"{len(roundabouts) - 1} and {max_routes} "
                f"to guarantee connectivity."
            )

        routes = []
        selected_pairs = set()

        for i in range(1, len(roundabouts)):
            j = random.randrange(i)

            a, b = roundabouts[i], roundabouts[j]
            distance = ((a.x - b.x)**2 + (a.y - b.y)**2)**0.5

            routes.append(cls(a, b, round(distance, 2)))
            selected_pairs.add((min(i, j), max(i, j)))

        all_pairs = [
            (i, j)
            for i in range(len(roundabouts))
            for j in range(i + 1, len(roundabouts))
            if (i, j) not in selected_pairs
        ]

        extra_pairs = random.sample(all_pairs, n - len(routes))

        for i, j in extra_pairs:
            a, b = roundabouts[i], roundabouts[j]
            distance = ((a.x - b.x)**2 + (a.y - b.y)**2)**0.5

            routes.append(cls(a, b, round(distance, 2)))

        return routes