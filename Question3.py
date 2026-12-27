from random import randint
from cs1robots import *

# Create an empty world with random dimensions.
streets = randint(2, 20)
avenues = randint(2, 20)
create_world(avenues=avenues, streets=streets)

# Hubo starts at the bottom-left corner, facing North.
hubo = Robot(orientation="N")
hubo.set_trace("blue")
hubo.set_pause(0.1)


def turn_right():
    for i in range(3):
        hubo.turn_left()


def move_to_next_column(direction):
    # Move one avenue to the right and face the opposite direction.
    if direction == "N":
        turn_right()
        hubo.move()
        turn_right()
        return "S"
    else:
        hubo.turn_left()
        hubo.move()
        hubo.turn_left()
        return "N"


direction = "N"

# Move up and down each avenue, shifting right between columns.
for avenue in range(avenues):
    while hubo.front_is_clear():
        hubo.move()

    if avenue < avenues - 1:
        direction = move_to_next_column(direction)
