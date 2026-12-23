from cs1robots import *

load_world("worlds/harvest3.wld")


def turn_right(robot):
    for i in range(3):
        robot.turn_left()


def harvest_row(robot):
    while True:
        if robot.on_beeper():
            robot.pick_beeper()
        if robot.front_is_clear():
            robot.move()
        else:
            break


def move_to_next_row(robot, facing_east):
    if facing_east:
        robot.turn_left()
        if not robot.front_is_clear():
            return
        robot.move()
        robot.turn_left()
    else:
        turn_right(robot)
        if not robot.front_is_clear():
            return
        robot.move()
        turn_right(robot)


def harvest_half(robot, row_count):
    facing_east = True

    for row in range(row_count):
        harvest_row(robot)

        if row < row_count - 1:
            move_to_next_row(robot, facing_east)
            facing_east = not facing_east


hubo = Robot(avenue=1, street=1, orientation="E")
ami = Robot(avenue=1, street=6, orientation="E")

hubo.set_trace("blue")
ami.set_trace("red")
hubo.set_pause(0.1)
ami.set_pause(0.1)

harvest_half(hubo, 5)
harvest_half(ami, 5)
