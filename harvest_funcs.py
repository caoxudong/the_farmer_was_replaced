from game_libs.libs import can_harvest, harvest, get_pos_y, measure, Entities
from move_funcs import move_to
import algorithms
from plant_funcs import plant_sth


def harvest_plant():
    if can_harvest():
        harvest()


def harvest_sunflower_row_plant(rows_count: int):
    y = get_pos_y()

    sunflowers_info = []
    for i in range(rows_count):
        move_to(i, y)
        pieces = measure()
        sunflowers_info.append(((i, y), pieces))

    sorted_info = algorithms.bubble_sort(sunflowers_info, lambda x: x[1])

    for i in sorted_info:
        x, y = i[0]
        move_to(x, y)
        harvest_plant()
        plant_sth(Entities.Sunflower)
