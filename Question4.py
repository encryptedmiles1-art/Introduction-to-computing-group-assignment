"""
Question 4 - Animated Village
Introduction to Computing group assignment

Uses cs1graphics for the scene and time.sleep() for animation.
"""

from cs1graphics import *
from time import sleep
from math import sin, pi


# --------------------------------------------------
# 1. CANVAS AND BACKGROUND
# --------------------------------------------------

WIDTH = 900
HEIGHT = 600

village = Canvas(WIDTH, HEIGHT, 'lightSkyBlue', 'Animated Village')
village.setAutoRefresh(False)

# Distant hills
hill_back = Polygon(
    Point(0, 300), Point(150, 155), Point(310, 300),
    Point(0, 300)
)
hill_back.setFillColor('darkSeaGreen')
hill_back.setBorderColor('darkSeaGreen')
hill_back.setDepth(90)
village.add(hill_back)

hill_front = Polygon(
    Point(220, 300), Point(430, 125), Point(650, 300),
    Point(220, 300)
)
hill_front.setFillColor('forestGreen')
hill_front.setBorderColor('forestGreen')
hill_front.setDepth(89)
village.add(hill_front)

# Lawn and road
lawn = Rectangle(WIDTH, 300, Point(WIDTH / 2, 450))
lawn.setFillColor('limeGreen')
lawn.setBorderColor('limeGreen')
lawn.setDepth(80)
village.add(lawn)

road = Rectangle(WIDTH, 90, Point(WIDTH / 2, 490))
road.setFillColor('dimGray')
road.setBorderColor('dimGray')
road.setDepth(70)
village.add(road)

for x in range(25, WIDTH, 110):
    dash = Rectangle(48, 5, Point(x, 490))
    dash.setFillColor('white')
    dash.setBorderColor('white')
    dash.setDepth(69)
    village.add(dash)


# --------------------------------------------------
# 2. REUSABLE HOUSE FUNCTION
# --------------------------------------------------

def add_house(x, y, size):
    """Create a house and place it at (x, y)."""
    house = Layer()

    body = Rectangle(130 * size, 105 * size, Point(0, 0))
    body.setFillColor('wheat')
    body.setBorderColor('saddleBrown')
    house.add(body)

    roof = Polygon(
        Point(-78 * size, -50 * size),
        Point(0, -112 * size),
        Point(78 * size, -50 * size)
    )
    roof.setFillColor('firebrick')
    roof.setBorderColor('darkRed')
    house.add(roof)

    door = Rectangle(30 * size, 62 * size, Point(0, 21 * size))
    door.setFillColor('saddlebrown')
    door.setBorderColor('black')
    house.add(door)

    left_window = Rectangle(28 * size, 27 * size,
                            Point(-42 * size, -18 * size))
    left_window.setFillColor('lightCyan')
    left_window.setBorderColor('white')
    house.add(left_window)

    right_window = Rectangle(28 * size, 27 * size,
                             Point(42 * size, -18 * size))
    right_window.setFillColor('lightCyan')
    right_window.setBorderColor('white')
    house.add(right_window)

    house.move(x, y)
    house.setDepth(45)
    village.add(house)
    return house


add_house(220, 345, 1.0)
add_house(665, 350, 0.82)


# --------------------------------------------------
# 3. REUSABLE TREE FUNCTION
# --------------------------------------------------

def add_tree(x, y, size):
    """Create a tree from a trunk and three leafy circles."""
    tree = Layer()

    trunk = Rectangle(22 * size, 75 * size, Point(0, 0))
    trunk.setFillColor('saddlebrown')
    trunk.setBorderColor('saddlebrown')
    tree.add(trunk)

    crown1 = Circle(39 * size, Point(0, -55 * size))
    crown1.setFillColor('forestGreen')
    crown1.setBorderColor('forestGreen')
    tree.add(crown1)

    crown2 = Circle(28 * size, Point(-24 * size, -73 * size))
    crown2.setFillColor('green')
    crown2.setBorderColor('green')
    tree.add(crown2)

    crown3 = Circle(28 * size, Point(24 * size, -73 * size))
    crown3.setFillColor('green')
    crown3.setBorderColor('green')
    tree.add(crown3)

    tree.move(x, y)
    tree.setDepth(35)
    village.add(tree)
    return tree


add_tree(75, 385, 1.0)
add_tree(470, 385, 0.85)
add_tree(835, 385, 1.05)


# --------------------------------------------------
# 4. CLOUDS AND BIRDS
# --------------------------------------------------

def add_cloud(x, y, size):
    """Create a cloud from overlapping white circles."""
    cloud = Layer()

    for radius, cx, cy in [
        (23, 0, 5), (30, 27, -8), (25, 57, 4), (20, 30, 10)
    ]:
        puff = Circle(radius * size, Point(cx * size, cy * size))
        puff.setFillColor('white')
        puff.setBorderColor('white')
        cloud.add(puff)

    cloud.move(x, y)
    cloud.setDepth(10)
    village.add(cloud)
    return cloud


def add_bird(x, y, size):
    """Create a recognizable flying bird with a body, head, beak, tail and wings."""
    bird = Layer()

    # Main body
    body = Polygon(
        Point(-13 * size, 1 * size),
        Point(-5 * size, -5 * size),
        Point(7 * size, -4 * size),
        Point(15 * size, 1 * size),
        Point(6 * size, 6 * size),
        Point(-7 * size, 6 * size)
    )
    body.setFillColor('black')
    body.setBorderColor('black')
    bird.add(body)

    # Head and beak
    head = Circle(5 * size, Point(10 * size, -5 * size))
    head.setFillColor('black')
    head.setBorderColor('black')
    bird.add(head)

    beak = Polygon(
        Point(14 * size, -6 * size),
        Point(22 * size, -3 * size),
        Point(14 * size, -1 * size)
    )
    beak.setFillColor('orange')
    beak.setBorderColor('orange')
    bird.add(beak)

    # Two broad wings, shaped like feathers rather than simple strokes
    wing_left = Polygon(
        Point(-3 * size, -1 * size),
        Point(-11 * size, -15 * size),
        Point(-5 * size, -11 * size),
        Point(2 * size, -5 * size),
        Point(6 * size, -1 * size)
    )
    wing_left.setFillColor('black')
    wing_left.setBorderColor('black')
    bird.add(wing_left)

    wing_right = Polygon(
        Point(-1 * size, 1 * size),
        Point(-8 * size, 13 * size),
        Point(-1 * size, 10 * size),
        Point(7 * size, 4 * size),
        Point(7 * size, 1 * size)
    )
    wing_right.setFillColor('black')
    wing_right.setBorderColor('black')
    bird.add(wing_right)

    # Small forked tail
    tail = Polygon(
        Point(-12 * size, 1 * size),
        Point(-23 * size, -4 * size),
        Point(-19 * size, 2 * size),
        Point(-23 * size, 7 * size)
    )
    tail.setFillColor('black')
    tail.setBorderColor('black')
    bird.add(tail)

    bird.move(x, y)
    bird.setDepth(5)
    village.add(bird)
    return bird


cloud1 = add_cloud(90, 85, 1.0)
cloud2 = add_cloud(390, 125, 0.8)
cloud3 = add_cloud(690, 75, 1.1)

bird1 = add_bird(170, 170, 1.0)
bird2 = add_bird(360, 205, 0.8)
bird3 = add_bird(560, 145, 1.1)


# --------------------------------------------------
# 5. SUN
# --------------------------------------------------

sun = Circle(38, Point(650, 260))
sun.setFillColor('yellow')
sun.setBorderColor('orange')
sun.setDepth(20)
village.add(sun)


# --------------------------------------------------
# 6. PEOPLE
# --------------------------------------------------

def add_walking_person(x, y):
    """Create a simple person who can be moved as one layer."""
    person = Layer()

    head = Circle(12, Point(0, -38))
    head.setFillColor('peachpuff')
    head.setBorderColor('black')
    person.add(head)

    body = Rectangle(22, 34, Point(0, -12))
    body.setFillColor('royalBlue')
    person.add(body)

    left_leg = Path(Point(-4, 5), Point(-12, 23))
    left_leg.setBorderColor('black')
    left_leg.setBorderWidth(4)
    person.add(left_leg)

    right_leg = Path(Point(4, 5), Point(12, 23))
    right_leg.setBorderColor('black')
    right_leg.setBorderWidth(4)
    person.add(right_leg)

    left_arm = Path(Point(-10, -22), Point(-21, -5))
    left_arm.setBorderColor('black')
    left_arm.setBorderWidth(3)
    person.add(left_arm)

    right_arm = Path(Point(10, -22), Point(21, -5))
    right_arm.setBorderColor('black')
    right_arm.setBorderWidth(3)
    person.add(right_arm)

    person.move(x, y)
    person.setDepth(25)
    village.add(person)
    return person


def add_sitting_person(x, y):
    """Create a seated person beside the first house."""
    person = Layer()

    head = Circle(12, Point(0, -36))
    head.setFillColor('peachpuff')
    head.setBorderColor('black')
    person.add(head)

    body = Rectangle(22, 32, Point(0, -10))
    body.setFillColor('purple')
    person.add(body)

    # Legs extend forward to suggest a seated pose.
    leg1 = Path(Point(-5, 4), Point(18, 12))
    leg1.setBorderColor('black')
    leg1.setBorderWidth(4)
    person.add(leg1)

    leg2 = Path(Point(5, 4), Point(25, 20))
    leg2.setBorderColor('black')
    leg2.setBorderWidth(4)
    person.add(leg2)

    person.move(x, y)
    person.setDepth(24)
    village.add(person)
    return person


def add_bench(x, y):
    """Create a small wooden bench behind the seated person."""
    bench = Layer()

    back = Rectangle(8, 42, Point(-31, -21))
    back.setFillColor('saddlebrown')
    back.setBorderColor('black')
    bench.add(back)

    seat = Rectangle(76, 8, Point(0, 0))
    seat.setFillColor('peru')
    seat.setBorderColor('saddlebrown')
    bench.add(seat)

    for leg_x in [-27, 27]:
        leg = Rectangle(7, 25, Point(leg_x, 15))
        leg.setFillColor('saddlebrown')
        leg.setBorderColor('saddlebrown')
        bench.add(leg)

    bench.move(x, y)
    bench.setDepth(26)
    village.add(bench)
    return bench


# Place the bench first so the seated person appears in front of it.
bench = add_bench(300, 411)
walker = add_walking_person(340, 485)
sitter = add_sitting_person(300, 405)


# --------------------------------------------------
# 7. SMALL DECORATIVE DETAILS
# --------------------------------------------------

# Flowers along the lawn
for x in range(35, WIDTH, 75):
    flower = Circle(5, Point(x, 570))
    flower.setFillColor('hotPink')
    flower.setBorderColor('hotPink')
    flower.setDepth(30)
    village.add(flower)

# Village title
title = Text('A Beautiful Village', 22, Point(450, 25))
title.setFontColor('darkBlue')
title.setDepth(0)
village.add(title)

village.refresh()


# --------------------------------------------------
# 8. ANIMATION
# --------------------------------------------------

# Clouds and birds travel across the sky and return
# when they reach the right edge. The sun rises and
# sets repeatedly. The walking person moves along
# the road and returns to the starting point.

frame = 0
sun_x = 650
sun_y = 260

while True:
    # Move clouds
    cloud1.move(1.2, 0)
    cloud2.move(0.9, 0)
    cloud3.move(1.4, 0)

    if frame % 750 == 0 and frame != 0:
        cloud1.move(-900, 0)
    if frame % 1000 == 0 and frame != 0:
        cloud2.move(-900, 0)
    if frame % 650 == 0 and frame != 0:
        cloud3.move(-900, 0)

    # Move flying birds
    bird1.move(2.0, 0)
    bird2.move(1.6, 0)
    bird3.move(2.3, 0)

    if frame % 450 == 0 and frame != 0:
        bird1.move(-900, 0)
    if frame % 560 == 0 and frame != 0:
        bird2.move(-900, 0)
    if frame % 400 == 0 and frame != 0:
        bird3.move(-900, 0)

    # Move the person along the road, then restart
    walker.move(1, 0)
    if frame % 420 == 0 and frame != 0:
        walker.move(-420, 0)

    # Sunrise and sunset: the sun follows a smooth arc
    # from the left horizon to the right horizon.
    progress = (frame % 500) / 499.0
    target_sun_x = 650 + 200 * progress
    target_sun_y = 260 - 160 * sin(pi * progress)

    sun.move(target_sun_x - sun_x, target_sun_y - sun_y)
    sun_x = target_sun_x
    sun_y = target_sun_y

    village.refresh()
    sleep(0.04)
    frame += 1
