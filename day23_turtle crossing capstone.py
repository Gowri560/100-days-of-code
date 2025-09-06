from turtle import Screen, Turtle
import time
import random

# ---------------- Player ---------------- #
class Player(Turtle):
    STARTING_POSITION = (0, -280)
    MOVE_DISTANCE = 10
    FINISH_LINE_Y = 280

    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.penup()
        self.goto(Player.STARTING_POSITION)
        self.setheading(90)

    def move_up(self):
        self.forward(Player.MOVE_DISTANCE)

    def reset_position(self):
        self.goto(Player.STARTING_POSITION)

    def is_at_finish_line(self):
        return self.ycor() > Player.FINISH_LINE_Y


# ---------------- Car ---------------- #
class Car(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("square")
        self.shapesize(stretch_wid=1, stretch_len=2)
        self.penup()
        self.color(random.choice(["red", "orange", "yellow", "green", "blue", "purple"]))
        random_y = random.randint(-250, 250)
        self.goto(300, random_y)
        self.move_speed = 5

    def move(self):
        self.backward(self.move_speed)


# ---------------- Car Manager ---------------- #
class CarManager:
    def __init__(self):
        self.all_cars = []
        self.speed = 5

    def create_car(self):
        if random.randint(1, 6) == 1:
            new_car = Car()
            new_car.move_speed = self.speed
            self.all_cars.append(new_car)

    def move_cars(self):
        for car in self.all_cars:
            car.move()

    def level_up(self):
        self.speed += 2


# ---------------- Scoreboard ---------------- #
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.level = 1
        self.penup()
        self.hideturtle()
        self.goto(-280, 260)
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(f"Level: {self.level}", align="left", font=("Courier", 18, "normal"))

    def increase_level(self):
        self.level += 1
        self.update_scoreboard()

    def game_over(self):
        self.goto(0, 0)
        self.write("GAME OVER", align="center", font=("Courier", 24, "bold"))


# ---------------- Main Game ---------------- #
screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
screen.title("Turtle Crossing Game")

player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(player.move_up, "Up")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()

    car_manager.create_car()
    car_manager.move_cars()

    # Detect collision with car
    for car in car_manager.all_cars:
        if car.distance(player) < 20:
            game_is_on = False
            scoreboard.game_over()

    # Detect successful crossing
    if player.is_at_finish_line():
        player.reset_position()
        car_manager.level_up()
        scoreboard.increase_level()

screen.exitonclick()
