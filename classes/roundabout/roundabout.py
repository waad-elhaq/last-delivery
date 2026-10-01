class Roundabout:
    __id=1
    def __init__(self, name, x, y):
        self.__id=Roundabout.__id
        Roundabout.__id+=1
        self.name=name
        self.x=x
        self.y=y
    def __str__(self):
        return f"Id : {self;__id}, Name : {self.name}, Coordonates : ({self.x},{self.y})"
    