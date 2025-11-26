from Residential_houses.class_houses import Room
from Soldiers.class_soldiers import Soldier
from Residential_houses.class_houses import House
list_soldiers = []
def upload(rows):
    for r in rows:
        a = Soldier(r[0], r[1], r[2], r[3], r[4], r[5])
        list_soldiers.append(a)

    def myFunc(k: Soldier):
        a = int(k.km)
        return a

    list_soldiers.sort(reverse=True, key=myFunc)
    return list_soldiers

def add_soldier(soldier):
    room = Room()
    for i in soldier:
        i.status_in_room = True
        room.add_soldier(i)
    return room.soldiers


def add_room(room):
    house = House()
    for i in room:
        house.add_rooms(i)
    return house.rooms