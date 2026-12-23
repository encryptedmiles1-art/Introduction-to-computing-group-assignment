# Question 1(a) - Create the potato arrangement shown in the assignment.
# Group members' names and IDs: add all five members here before submission.

from cs1robots import *

create_world(avenues=10, streets=10)

# The robot starts at avenue 1, street 1, facing east.
# It carries exactly enough beepers (potatoes) to build the pattern.
potato_stacks = [
    (2, 1, 8), (3, 1, 7), (4, 1, 6), (5, 1, 5),
    (6, 1, 4), (7, 1, 3), (8, 1, 2), (9, 1, 1),

    (9, 2, 8), (9, 3, 7), (9, 4, 6), (9, 5, 5),
    (9, 6, 4), (9, 7, 3), (9, 8, 2),

    (1, 9, 1), (2, 9, 2), (3, 9, 3), (4, 9, 4),
    (5, 9, 5), (6, 9, 6), (7, 9, 7), (8, 9, 8),
    (9, 9, 1),

    (1, 2, 2), (1, 3, 3), (1, 4, 4), (1, 5, 5),
    (1, 6, 6), (1, 7, 7), (1, 8, 8)
]

total_potatoes = sum(amount for avenue, street, amount in potato_stacks)
hubo = Robot(beepers=total_potatoes)
hubo.set_trace("blue")
hubo.set_pause(0.1)

# Keep track of Hubo's position and direction while placing each stack.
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


# Visit each marked intersection and place the required number of potatoes.
for target_avenue, target_street, amount in potato_stacks:
    move_to(target_avenue, target_street)
    for i in range(amount):
        hubo.drop_beeper()

# Return Hubo to the lower-left starting intersection.
move_to(1, 1)
