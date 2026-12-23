from cs1robots import *

create_world(avenues=10, streets=10)

potato_stacks = [
    (1, 1, 2),
    (1, 3, 4),
    (1, 5, 2),
    (3, 1, 4),
    (3, 5, 4),
    (5, 1, 2),
    (5, 3, 4),
    (5, 5, 2)
]

total_potatoes = sum(amount for avenue, street, amount in potato_stacks)
hubo = Robot(beepers=total_potatoes)
hubo.set_trace("blue")
hubo.set_pause(0.1)

directions = ["east", "north", "west", "south"]
direction = 0
avenue, street = 1, 1


def turn_to(new_direction):
    global direction
    target = directions.index(new_direction)
    while direction != target:
        hubo.turn_left()
        direction = (direction + 1) % 4


def move_to(target_avenue, target_street):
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


for target_avenue, target_street, amount in potato_stacks:
    move_to(target_avenue, target_street)
    for i in range(amount):
        hubo.drop_beeper()

move_to(1, 1)
