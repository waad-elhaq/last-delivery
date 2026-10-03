from classes.route.route import Route
class Graph:

    def __init__(self, routes):
        self.adjacency_list = {}
        for route in routes:
            self.adjacency_list.setdefault(route.ra1.id, []).append(route)
            self.adjacency_list.setdefault(route.ra2.id, []).append(Route(route.ra2, route.ra1, route.distance))

        

    def add_ways(self, routes):
        for route in routes:
            if route.ra1.id not in self.adjacency_list or route not in self.adjacency_list[route.ra1.id] :
                self.adjacency_list[route.ra1.id].append(route)
                self.adjacency_list[route.ra2.id].append(Route(route.ra2, route.ra1, route.distance))


    def remove_ways(self, routes):
        for route in routes:
            a = route.ra1.id
            b = route.ra2.id

            if a in self.adjacency_list:
                self.adjacency_list[a] = [r for r in self.adjacency_list[a] if r.ra2.id != b]

            if b in self.adjacency_list:
                self.adjacency_list[b] = [r for r in self.adjacency_list[b] if r.ra2.id != a]