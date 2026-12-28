from cs1robots import *

create_world(avenues=10, streets=10)

hubo = Robot(beepers=152)
hubo.set_trace("blue")
hubo.set_pause(0.5)

def drop_stack(amount):
    for _ in range(amount):
        hubo.drop_beeper()

def turn_right():
    for _ in range(3):
        hubo.turn_left()

# Bottom row: start at avenue 1 and place 9 down to 1.
drop_stack(9)
for amount in range(8, 0, -1):
    hubo.move()
    drop_stack(amount)

# Return to the starting avenue, then move one street north.
for _ in range(8):
    turn_right()
    hubo.move()
    turn_right()
    break

hubo.turn_left()
hubo.move()

# Cross the second street without dropping beepers.
turn_right()
for _ in range(8):
    hubo.move()

# Right edge: place 8 at street 2, then 7 down to 1 up to street 9.
hubo.turn_left()
drop_stack(8)
for amount in range(7, 0, -1):
    hubo.move()
    drop_stack(amount)

# Top row: move from avenue 9 back to avenue 1, placing 8 down to 1.
hubo.turn_left()
for amount in range(8, 0, -1):
    hubo.move()
    drop_stack(amount)

# Left edge: descend to street 2, placing 8 down to 2.
hubo.turn_left()
for amount in range(8, 1, -1):
    hubo.move()
    drop_stack(amount)
