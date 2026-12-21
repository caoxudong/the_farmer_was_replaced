#### constants
East = 0
West = 1
North = 2
South = 3

#### enumerations
from enum import Enum

class Entities(Enum):
    Bush = 1
    Grass = 2
    Tree = 3
    Sunflower = 4
    Pumpkin = 5
    Carrot = 6

class Grounds(Enum):
    Soil = 1
    Grass = 2
    Water = 3

class Items(Enum):
    Water = 1
    Fertilizer = 2

#### functions
def move(direction: int) -> bool: ...
def till() -> bool: ...
def can_harvest() -> bool: ...
def harvest() -> bool: ...
def plant(entity: Entities) -> bool: ...
def get_ground_type() -> Grounds: ...
def use_item(item: Items, quantity: int = 1) -> bool: ...
def get_pos_x() -> int: ...
def get_pos_y() -> int: ...
def plant(plant_type) -> bool: ...
def get_companion() -> tuple[Entities, tuple[int, int]] | None: ...
