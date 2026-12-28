# Group Members:
# 1. Milion Demeke - UID: UGR/42788/19
# 2. Alferid A/rahim - UID: UGR/41929/19
# 3. Tena Gashaw - UID: UGR/42279/19
# 4. Wengelawit Mulugeta - UID: UGR/43494/19
# 5. Naol Worku - UID: UGR/43227/19
# 6. Yohannes Mulugeta - UID: UGR/43311/19

from cs1robots import *

create_world(avenues=10, streets=10)

hubo = Robot(beepers=152)
hubo.set_trace("blue")
hubo.set_pause(0.5)

def drop_stack(amount):
    for _ in range(amount):
        hubo.drop_beeper()

drop_stack(9)
for amount in range(8, 0, -1):
    hubo.move()
    drop_stack(amount)

hubo.turn_left()
for amount in range(8, 0, -1):
    hubo.move()
    drop_stack(amount)

hubo.turn_left()
for amount in range(8, 0, -1):
    hubo.move()
    drop_stack(amount)

hubo.turn_left()
for amount in range(8, 1, -1):
    hubo.move()
    drop_stack(amount)

hubo.move()
