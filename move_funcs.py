from game_libs.libs import (
    East,
    North,
    South,
    West,
    get_pos_x,
    get_pos_y,
    move,
)


def move_to(x, y):
    cur_x = get_pos_x()
    cur_y = get_pos_y()

    if cur_x == x and cur_y == y:
        return

    diff_x = x - cur_x
    diff_y = y - cur_y

    v_direction = East
    v_step = 1
    if diff_x <= 0:
        v_direction = West
        v_step = -1
    h_direction = North
    h_step = 1
    if diff_y <= 0:
        h_direction = South
        h_step = -1

    for _ in range(0, diff_x, v_step):
        move(v_direction)
    for _ in range(0, diff_y, h_step):
        move(h_direction)

def move_to_row_head():
    cur_x = get_pos_x()

    if cur_x == 0:
        return

    for _ in range(cur_x):
        move(West)