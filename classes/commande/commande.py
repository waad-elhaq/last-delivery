import random

class Commande:
    __id = 1
    def __init__(self, volume, priority, destination):
        self.__id = Commande.__id
        Commande.__id+=1
        self.volume = volume
        self.priority=priority
        self.destination = destination

    @property
    def id(self):
        return self.__id

    def __str__(self):
        return f"Id : {self.id}, Volume : {self.volume}, Priority : {self.priority}, Destination : {self.destination}"
    
    @classmethod
    def generate_commandes(cls, n, roundabouts, max_volume=50, max_priority=10):
        if not roundabouts and n > 0:
            raise ValueError("At least one roundabout is required.")

        return [cls(volume=random.randint(1, max_volume),priority=random.randint(1, max_priority), destination=random.choice(roundabouts)) for _ in range(n)]