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
        if n < 0 or n > len(roundabouts) * (len(roundabouts) - 1) // 2:
            raise ValueError("Invalid number of routes.")

        pairs = [(i, j) for i in range(len(roundabouts)) for j in range(i + 1, len(roundabouts))]
        selected = random.sample(pairs, n)

        routes = []
        for i, j in selected:
            a, b = roundabouts[i], roundabouts[j]
            distance = ((a.x - b.x)**2 + (a.y - b.y)**2)**0.5
            routes.append(cls(a, b, round(distance, 2)))

        return routes