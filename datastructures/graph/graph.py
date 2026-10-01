class Graph:

    def __init__(self, routes):
        self.adjacency_list = {}
        for route in routes:
            self.adjacency_list.setdefault(route.ra1.id, []).append(route.ra2.id)
            self.adjacency_list.setdefault(route.ra2.id, []).append(route.ra1.id)

        

    def add_ways(self, routes):
        for route in routes:
            if route.ra1.id not in self.adjacency_list or route.ra2.id not in self.adjacency_list[route.ra1.id] :
                self.adjacency_list[route.ra1.id].append(route.ra2.id)
                self.adjacency_list[route.ra2.id].append(route.ra1.id)


    def remove_ways(self, routes):
        for route in routes:
            if route.ra1.id in self.adjacency_list and route.ra2.id in self.adjacency_list[route.ra1.id]:
                self.adjacency_list[route.ra1.id].remove(route.ra2.id)
                self.adjacency_list[route.ra2.id].remove(route.ra1.id)