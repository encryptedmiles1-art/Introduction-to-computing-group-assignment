from cs1robots import *

load_world('C:\\Python27\\worlds\\harvest3.wld')


def turn_right(robot):
    for i in range(3):
        robot.turn_left()


def pick_if_present(robot):
    if robot.on_beeper():
        robot.pick_beeper()


def harvest_row(robot):
    # Each harvesting row runs from avenue 2 to avenue 7.
    for step in range(6):
        pick_if_present(robot)
        if step < 5:
            robot.move()


def move_to_next_row(robot, facing_east):
    # Move one street north and face the opposite direction.
    if facing_east:
        robot.turn_left()
        robot.move()
        robot.turn_left()
    else:
        turn_right(robot)
        robot.move()
        turn_right(robot)


def harvest_half(robot, row_count, facing_east):
    for row in range(row_count):
        harvest_row(robot)

        if row < row_count - 1:
            move_to_next_row(robot, facing_east)
            facing_east = not facing_east


# The 6 harvesting streets are divided between the two robots.
# Hubo handles streets 1-3, while Ami handles streets 4-6.
hubo = Robot(avenue=2, street=1, orientation="E")
ami = Robot(avenue=7, street=4, orientation="W")

hubo.set_trace("blue")
ami.set_trace("red")
hubo.set_pause(0.1)
ami.set_pause(0.1)

harvest_half(hubo, 3, True)
harvest_half(ami, 3, False)
