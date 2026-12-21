import move_funcs
import plant_funcs
import harvest_funcs
from game_libs.libs import (
    East,
    North,
    move,
    Entities,
    get_world_size,
)


def harvest_and_plant(plant_type):
    harvest_funcs.harvest_plant()
    plant_funcs.plant_sth(plant_type)


world_size = get_world_size()
plant_funcs.prepare_plant_plan(world_size)
move_funcs.move_to(0, 0)
while True:
    for i in range(world_size):
        plant_type = plant_funcs.determine_plant_type(world_size, i, 0)

        if plant_type == Entities.Sunflower:
            harvest_funcs.harvest_sunflower_row(world_size)
            move_funcs.move_to_row_head()
        else:
            for j in range(world_size):
                harvest_and_plant(plant_type)
                move(East)

        move(North)
