class Vehicule:
    __id=1
    def __init__(self, capacity):
        self.__id=Vehicule.__id
        Vehicule.__id+=1
        self.capacity = capacity 

    def __str__(self):
        return f"Id : {self.id}, Capacity : {self.capacity}"


