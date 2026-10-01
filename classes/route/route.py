class Route:
    __id=1
    def __init__(self, ra1, ra2, distance):
        self.__id = Route.__id
        Route.__id+=1
        self.ra1 = ra1
        self.ra2 = ra2
        self.distance = distance

    def __str__(self):
        return f"Id : {self.id}, {self.ra1.name} -> {self.ra2.name}, Distance : {self.distance}"
