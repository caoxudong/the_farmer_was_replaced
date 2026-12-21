from game_libs.libs import (
    Entities,
    Grounds,
    Items,
    get_ground_type,
    plant,
    till,
    use_item,
)


def plant_sth(plant_type):
    if plant_type in [Entities.Bush, Entities.Grass]:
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
