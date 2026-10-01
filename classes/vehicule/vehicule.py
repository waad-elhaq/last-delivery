import random

class Vehicule:
    __id=1
    def __init__(self, capacity):
        self.__id=Vehicule.__id
        Vehicule.__id+=1
        self.capacity = capacity 

    @property
    def id(self):
        return self.__id
        
    def __str__(self):
        return f"Id : {self.id}, Capacity : {self.capacity}"

    @classmethod
    def generate_vehicules(cls, n, min_capacity=50, max_capacity=200):
        return [cls(random.randint(min_capacity, max_capacity)) for _ in range(n)]
