class Graph:

    def __init__(self, routes):
        self.adjacency_list = {}
        for route in routes:
            self.adjacency_list[route.ra1__id].append(route.ra2.__id)
            self.adjacency_list[route.ra2.__id].append(route.ra1.__id)

        

    def add_ways(self, routes):
        for route in routes:
            if route.ra1__id not in self.adjacency_list:
                self.adjacency_list[route.ra1__id].append(route.ra2.__id)
                self.adjacency_list[route.ra2.__id].append(route.ra1.__id)


    def remove_ways(self, routes):
        for route in routes:
            if route.ra1__id in self.adjacency_list and route.ra2.__id in self.adjacency_list[route.ra1__id]:
                self.adjacency_list[route.ra1__id].remove(route.ra2.__id)
                self.adjacency_list[route.ra2.__id].remove(route.ra1.__id)