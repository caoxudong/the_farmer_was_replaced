from game_libs.libs import (
    Entities,
    Grounds,
    Items,
    get_ground_type,
    plant,
    till,
    use_item,
)

plant_plan = {
    Entities.Sunflower: [0],
    Entities.Grass: [1],
    Entities.Bush: [2, 3, 4],
    Entities.Pumpkin: [5, 6, 7, 8],
    Entities.Carrot: [9, 10, 11, 12, 13, 14, 15],
    Entities.Tree: [],
}

plant_plan_rows = {}


def prepare_plant_plan(world_size: int):
    for plant_type in plant_plan:
        for row in plant_plan[plant_type]:
            plant_plan_rows[row] = plant_type


def determine_plant_type(world_size: int, x: int, y: int) -> Entities:
    if x <= 4:
        return Entities.Sunflower
    else:
        return Entities.Grass


def plant_sth(plant_type):
    if plant_type in [Entities.Bush, Entities.Grass]:
        use_item(Items.Water, 1)
        plant(plant_type)
        return

    elif plant_type in [Entities.Tree]:
        plant(plant_type)
        return

    elif plant_type in [Entities.Sunflower]:
        if get_ground_type() != Grounds.Soil:
            till()
        plant(plant_type)
        return

    elif plant_type in [Entities.Pumpkin, Entities.Carrot]:
        if get_ground_type() != Grounds.Soil:
            till()
        use_item(Items.Water, 1)
        use_item(Items.Fertilizer)
        plant(plant_type)
        return
