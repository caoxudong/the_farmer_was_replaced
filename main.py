import move_funcs
import plant_funcs
from game_libs.libs import (
    East,
    Entities,
    Items,
    North,
    move,
    use_item,
    can_harvest,
    harvest,
)


def harvest_plant():
    if can_harvest():
        harvest()


def harvest_and_plant(plant_type):
    harvest_plant()
    plant_funcs.plant_sth(plant_type)


move_funcs.move_to(0, 0)
square_count = 16
while True:
    for i in range(square_count):
        if i % square_count in [0]:
            for _ in range(square_count):
                harvest_and_plant(Entities.Sunflower)
                move(East)

        elif i % square_count in [1]:
            # plant grass
            for _ in range(square_count):
                harvest_and_plant(Entities.Grass)
                move(East)

        elif i % square_count in [2, 3, 4]:
            # plant bush
            for _ in range(square_count):
                harvest_and_plant(Entities.Bush)
                use_item(Items.Water, 1)
                use_item(Items.Fertilizer)
                move(East)

        elif i % square_count in [5, 6, 7, 8]:
            # plant pumpkin
            for _ in range(square_count):
                harvest_and_plant(Entities.Pumpkin)
                use_item(Items.Water, 1)
                # use_item(Items.Fertilizer)
                move(East)

        elif i % square_count in [9, 10, 11]:
            # plant carrot
            for _ in range(square_count):
                harvest_and_plant(Entities.Carrot)
                use_item(Items.Water, 1)
                # use_item(Items.Fertilizer)
                move(East)

        move(North)
