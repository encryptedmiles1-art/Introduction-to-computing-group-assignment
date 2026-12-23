# Question 3: Random-size Zigzag Robot World
# Name: ____________________    ID: ____________________
# Group members' names and IDs can be added above before submission.

from random import randint
from cs1robots import *

# Choose a random world size. Both dimensions are at least 2.
streets = randint(2, 12)
avenues = randint(2, 12)

# Create an empty world with the randomly selected dimensions.
create_world(avenues=avenues, streets=streets)

# Hubo starts at avenue 1, street 1, facing east.
hubo = Robot()
hubo.set_trace("blue")
hubo.set_pause(0.1)


def turn_right():
    """Turn Hubo 90 degrees to the right."""
    for i in range(3):
        hubo.turn_left()


def move_to_end_of_row():
    """Move forward until Hubo reaches the end of the current row."""
    while hubo.front_is_clear():
        hubo.move()


def move_up_and_reverse():
    """Move up one street, then face the opposite horizontal direction."""
    hubo.turn_left()
    hubo.move()
    hubo.turn_left()


def move_up_and_face_east():
    """Move up one street from the left edge, then face east."""
    turn_right()
    hubo.move()
    turn_right()


# Visit every intersection in a zigzag pattern.
# The first row is travelled east, the next west, and so on.
for street in range(streets):
    move_to_end_of_row()

    # No need to move up after the final street.
    if street < streets - 1:
        if street % 2 == 0:
            move_up_and_reverse()
        else:
            move_up_and_face_east()
