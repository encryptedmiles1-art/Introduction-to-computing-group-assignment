# Question 1(b) - Create the potato arrangement shown in the assignment.
# Group members' names and IDs: add all five members here before submission.

from cs1robots import *

create_world(avenues=10, streets=10)

# Each tuple contains: avenue, street, number of potatoes.
# The robot begins at avenue 1, street 1, facing east.
potato_stacks = [
    (1, 5, 2),
    (3, 5, 4),
    (5, 5, 2),
    (1, 3, 4),
    (5, 3, 4),
    (3, 1, 4),
    (5, 1, 2)
]

total_potatoes = sum(amount for avenue, street, amount in potato_stacks)
hubo = Robot(beepers=total_potatoes)
hubo.set_trace("blue")
hubo.set_pause(0.1)

directions = ["east", "north", "west", "south"]
direction = 0
avenue, street = 1, 1


def turn_to(new_direction):
    """Turn Hubo to face the requested direction."""
    global direction
    target = directions.index(new_direction)
    while direction != target:
        hubo.turn_left()
        direction = (direction + 1) % 4


def move_to(target_avenue, target_street):
    """Move Hubo to a given avenue and street."""
    global avenue, street

    if avenue < target_avenue:
        turn_to("east")
        while avenue < target_avenue:
            hubo.move()
            avenue += 1
    elif avenue > target_avenue:
        turn_to("west")
        while avenue > target_avenue:
            hubo.move()
            avenue -= 1

    if street < target_street:
        turn_to("north")
        while street < target_street:
            hubo.move()
            street += 1
    elif street > target_street:
        turn_to("south")
        while street > target_street:
            hubo.move()
            street -= 1


# Place the potatoes at the seven intersections in the diagram.
for target_avenue, target_street, amount in potato_stacks:
    move_to(target_avenue, target_street)
    for i in range(amount):
        hubo.drop_beeper()

# Finish at the starting intersection, as shown in the assignment.
move_to(1, 1)
