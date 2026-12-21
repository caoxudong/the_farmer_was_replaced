from game_libs.libs import East, Entities, North, can_harvest, get_companion, harvest, move
import move_funcs
import plant_funcs


def harvest_plant():
    if can_harvest():
        harvest()


square_count = 12
while True:
    for x in range(square_count):
        move(North)
        for y in range(square_count):
            print(x, y)
            move(East)
            harvest_plant()

            plant_x, plant_y = (x, y)
            plant_type = Entities.Pumpkin
            while True:
                move_funcs.move_to(plant_x, plant_y)
                harvest_plant()
                plant_funcs.plant_sth(plant_type)

                companion = get_companion()
                print(companion)
                if companion == None:
                    break

                next_plant_type, (companion_x, companion_y) = companion
                plant_type = next_plant_type
                plant_x, plant_y = (companion_x, companion_y)
