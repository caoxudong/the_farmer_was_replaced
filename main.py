import move_funcs
import plant_funcs
import harvest_funcs
from game_libs.libs import (
    East,
    North,
    move,
    Entities,
)


def harvest_and_plant(plant_type):
    harvest_funcs.harvest_plant()
    plant_funcs.plant_sth(plant_type)


rows_count = 16
plant_funcs.prepare_plant_plan(rows_count)
move_funcs.move_to(0, 0)
while True:
    for i in range(rows_count):
        plant_type = plant_funcs.determine_plant_type(rows_count, i, 0)

        if plant_type == Entities.Sunflower:
            harvest_funcs.harvest_sunflower_row(rows_count)
            move_funcs.move_to_row_head()
        else:
            for j in range(rows_count):
                harvest_and_plant(plant_type)
                move(East)

        move(North)
