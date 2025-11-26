from typing import List
from Soldiers.class_soldiers import Soldier

class Room:
    def __init__(self):
        self.count = 0
        self.soldiers: List[Soldier] = []

    def add_soldier(self,soldier:Soldier):
        self.count += 1
        if len(self.soldiers) < 8:
            self.soldiers.append(soldier)
            return self.soldiers
        return False




class House:
    def __init__(self):
        self.room = 0
        self.rooms: List[Room] = []

    def add_rooms(self,room: Room):
        self.room += 1
        if len(self.rooms) < 10:
            self.rooms.append(room)
        return False


