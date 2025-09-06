import random

def turn_left():
    print("Turn Left")

def move():
    print("Move Forward")

def front_is_clear():
    return random.choice([True, False])

def right_is_clear():
    return random.choice([True, False])

def at_goal():
    return random.choice([True, False])

def turn_right():
    turn_left()
    turn_left()
    turn_left()

while front_is_clear():
    move()
turn_left()

while not at_goal():
    if right_is_clear():
        turn_right()
        move()
    elif front_is_clear():
        move()
    else:
        turn_left()

