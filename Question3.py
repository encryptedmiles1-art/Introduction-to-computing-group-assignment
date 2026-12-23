from random import randint
from cs1robots import *

streets = randint(2, 20)
avenues = randint(2, 20)

create_world(avenues=avenues, streets=streets)

hubo = Robot()
hubo.set_trace("blue")
hubo.set_pause(0.1)


def turn_right():
    for i in range(3):
        hubo.turn_left()


def move_to_end_of_row():
    while hubo.front_is_clear():
        hubo.move()


def move_up_and_reverse():
    hubo.turn_left()
    hubo.move()
    hubo.turn_left()


def move_up_and_face_east():
    turn_right()
    hubo.move()
    turn_right()


for street in range(streets):
    move_to_end_of_row()

    if street < streets - 1:
        if street % 2 == 0:
            move_up_and_reverse()
        else:
            move_up_and_face_east()
