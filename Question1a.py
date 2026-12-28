from cs1robots import *

create_world(avenues=10, streets=10)

hubo = Robot(beepers=152)
hubo.set_trace("blue")
hubo.set_pause(0.5)

def drop_stack(amount):
    for _ in range(amount):
        hubo.drop_beeper()

# 1. Bottom edge: avenue 1 to avenue 9 (left to right).
drop_stack(9)
for amount in range(8, 0, -1):
    hubo.move()
    drop_stack(amount)

# 2. Right edge: street 1 to street 9 (bottom to top).
hubo.turn_left()
for amount in range(8, 0, -1):
    hubo.move()
    drop_stack(amount)

# 3. Top edge: avenue 9 to avenue 1 (right to left).
hubo.turn_left()
for amount in range(8, 0, -1):
    hubo.move()
    drop_stack(amount)

# 4. Left edge: street 9 back down to street 1.
# Place stacks 8 through 2, then return to the starting cell.
hubo.turn_left()
for amount in range(8, 1, -1):
    hubo.move()
    drop_stack(amount)

hubo.move()
