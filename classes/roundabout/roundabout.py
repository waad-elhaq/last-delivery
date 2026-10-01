import random

class Roundabout:
    __id=1
    def __init__(self, name, x, y):
        self.__id=Roundabout.__id
        Roundabout.__id+=1
        self.name=name
        self.x=x
        self.y=y

    @property
    def id(self):
        return self.__id

    def __str__(self):
        return f"Id : {self.id}, Name : {self.name}, Coordonates : ({self.x},{self.y})"
    
    @classmethod
    def generate_roundabouts(cls, n, width=100, height=100):
        return [cls(name=f"R{i + 1}", x=random.randint(0, width), y=random.randint(0, height)) for i in range(n)]