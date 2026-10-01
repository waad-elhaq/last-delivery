class Commande:
    __id = 1
    def __init__(self, volume, destination):
        self.__id = Commande.__id
        Commande.__id+=1
        self.volume = volume
        self.destination = destination

    def __str__(self):
        return f"Id : {self.__id}, Volume : {volume}, Destination : {self.destination}")
