import turtle
import time
import random

# Base delay is now computed from snake length so short snakes are slower and long snakes faster
BASE_DELAY = 0.12
MIN_DELAY = 0.03
delay = BASE_DELAY
score = 0
high_score = 0

# Cửa sổ
win = turtle.Screen()
win.title("🐍 Snake Game by Python")
win.bgcolor("black")
win.setup(width=600, height=600)
win.tracer(0)
win.colormode(255)

# Đầu rắn
head = turtle.Turtle()
head.shape("square")
head.color("green")
head.penup()
head.goto(0, 0)
head.direction = "stop"
head.shapesize(stretch_wid=1.2, stretch_len=1.2)

# Mồi
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
"""
Seven-color support for the bait (food).
The food will cycle through this list each time it is placed.
"""
FOOD_COLORS = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]
food.color(FOOD_COLORS[0])
food.penup()
food.goto(0, 100)

segments = []

# Obstacles
OBSTACLE_COUNT = 8
obstacles = []
obstacle_positions = set()
# Obstacles will be created after the player selects a difficulty

# Bảng điểm
pen = turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write("Score: 0  High Score: 0", align="center", font=("Arial", 18, "normal"))
# Default difficulty (not chosen yet)
DIFFICULTY = None

def init_obstacles():
    global obstacles, obstacle_positions
    for o in obstacles:
        try:
            o.hideturtle()
        except Exception:
            pass
    obstacles = []
    obstacle_positions = set()
    for _ in range(OBSTACLE_COUNT):
        ox = random.randint(-14, 14) * 20
        oy = random.randint(-14, 14) * 20
        while (ox, oy) == (0, 0) or (ox, oy) in obstacle_positions:
            ox = random.randint(-14, 14) * 20
            oy = random.randint(-14, 14) * 20
        obstacle = turtle.Turtle()
        obstacle.speed(0)
        obstacle.shape("square")
        obstacle.color((120, 120, 120))
        obstacle.penup()
        obstacle.shapesize(stretch_wid=1.2, stretch_len=1.2)
        obstacle.goto(ox, oy)
        obstacles.append(obstacle)
        obstacle_positions.add((ox, oy))

def set_difficulty_easy():
    global OBSTACLE_COUNT, BASE_DELAY, MIN_DELAY, DIFFICULTY
    OBSTACLE_COUNT = 4
    BASE_DELAY = 0.14
    MIN_DELAY = 0.05
    DIFFICULTY = "Easy"
    init_obstacles()
    pen.clear()
    pen.goto(0, 260)
    pen.write(f"Score: {score}  High Score: {high_score}  Mode: {DIFFICULTY}", align="center", font=("Arial", 18, "normal"))

def set_difficulty_medium():
    global OBSTACLE_COUNT, BASE_DELAY, MIN_DELAY, DIFFICULTY
    OBSTACLE_COUNT = 8
    BASE_DELAY = 0.12
    MIN_DELAY = 0.03
    DIFFICULTY = "Medium"
    init_obstacles()
    pen.clear()
    pen.goto(0, 260)
    pen.write(f"Score: {score}  High Score: {high_score}  Mode: {DIFFICULTY}", align="center", font=("Arial", 18, "normal"))

def set_difficulty_hard():
    global OBSTACLE_COUNT, BASE_DELAY, MIN_DELAY, DIFFICULTY
    OBSTACLE_COUNT = 14
    BASE_DELAY = 0.10
    MIN_DELAY = 0.02
    DIFFICULTY = "Hard"
    init_obstacles()
    pen.clear()
    pen.goto(0, 260)
    pen.write(f"Score: {score}  High Score: {high_score}  Mode: {DIFFICULTY}", align="center", font=("Arial", 18, "normal"))

# The difficulty selection instructions and wait will be shown after key bindings are set

# Điều khiển
def go_up():
    if head.direction != "down":
        head.direction = "up"
def go_down():
    if head.direction != "up":
        head.direction = "down"
def go_left():
    if head.direction != "right":
        head.direction = "left"
def go_right():
    if head.direction != "left":
        head.direction = "right"

win.listen()
win.onkeypress(go_up, "Up")
win.onkeypress(go_down, "Down")
win.onkeypress(go_left, "Left")
win.onkeypress(go_right, "Right")
win.onkeypress(set_difficulty_easy, "1")
win.onkeypress(set_difficulty_medium, "2")
win.onkeypress(set_difficulty_hard, "3")

def reselect_difficulty():
    global DIFFICULTY
    DIFFICULTY = None
    # hide current obstacles
    for o in obstacles:
        try:
            o.hideturtle()
        except Exception:
            pass
    pen.clear()
    pen.goto(0, 200)
    pen.write("You can press 1/2/3 to choose difficulty. Press 1=Easy 2=Medium 3=Hard", align="center", font=("Arial", 14, "normal"))

win.onkeypress(reselect_difficulty, "r")

# Show difficulty selection instructions and wait until the player chooses
pen.goto(0, 200)
pen.write("Choose difficulty: 1 - Easy   2 - Medium   3 - Hard", align="center", font=("Arial", 14, "normal"))

# Wait for the user to select difficulty (blocking until DIFFICULTY is not None)
while DIFFICULTY is None:
    win.update()
    time.sleep(0.1)

pen.clear()
pen.goto(0, 260)
pen.write(f"Score: {score}  High Score: {high_score}  Mode: {DIFFICULTY}", align="center", font=("Arial", 18, "normal"))

# Di chuyển đầu rắn
def move():
    if head.direction == "up":
        y = head.ycor()
        head.sety(y + 20)
    if head.direction == "down":
        y = head.ycor()
        head.sety(y - 20)
    if head.direction == "left":
        x = head.xcor()
        head.setx(x - 20)
    if head.direction == "right":
        x = head.xcor()
        head.setx(x + 20)

# --- Game loop ---
while True:
    win.update()

    # Wrap-around (xuyên tường)
    if head.xcor() > 290:
        head.setx(-290)
    if head.xcor() < -290:
        head.setx(290)
    if head.ycor() > 290:
        head.sety(-290)
    if head.ycor() < -290:
        head.sety(290)

    # Ăn mồi

    if head.distance(food) < 20:
        # Capture the color that was just eaten
        eaten_color = food.fillcolor()

        # Place food on a 20-pixel grid so it lines up with the snake movement
        x = random.randint(-14, 14) * 20
        y = random.randint(-14, 14) * 20
        # avoid obstacles
        while (x, y) in obstacle_positions:
            x = random.randint(-14, 14) * 20
            y = random.randint(-14, 14) * 20
        food.goto(x, y)

        # Cycle to the next color each time the food is placed
        try:
            current = FOOD_COLORS.index(eaten_color)
            next_idx = (current + 1) % len(FOOD_COLORS)
        except ValueError:
            # If somehow the current color isn't in the list, reset to 0
            next_idx = 0
        food.color(FOOD_COLORS[next_idx])

        # Thêm đốt (new segment adopts the eaten color)
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color(eaten_color)
        new_segment.penup()
        segments.append(new_segment)

    # delay is now computed from the snake length below (do not decrement here)
        score += 10
        if score > high_score:
            high_score = score

        # Change head and existing segments to the eaten food color
        head.color(eaten_color)
        for seg in segments:
            seg.color(eaten_color)

        pen.clear()
        pen.write(f"Score: {score}  High Score: {high_score}", align="center", font=("Arial", 18, "normal"))

    # Di chuyển các đốt theo đầu
    for i in range(len(segments) - 1, 0, -1):
        x = segments[i - 1].xcor()
        y = segments[i - 1].ycor()
        segments[i].goto(x, y)
    if len(segments) > 0:
        segments[0].goto(head.xcor(), head.ycor())

    move()

    # Update delay based on snake length: more segments -> faster (smaller delay)
    # We'll map length 0 -> BASE_DELAY, and larger lengths decrease delay linearly until MIN_DELAY
    max_segments_for_speed = 300
    seg_count = len(segments)
    factor = min(seg_count, max_segments_for_speed) / max_segments_for_speed
    delay = BASE_DELAY - (BASE_DELAY - MIN_DELAY) * factor

    # Check collision with obstacles
    for obs in obstacles:
        if head.distance(obs) < 20:
            time.sleep(1)
            head.goto(0, 0)
            head.direction = "stop"
            for s in segments:
                s.goto(1000, 1000)
            segments.clear()
            score = 0
            delay = 0.1
            pen.clear()
            pen.write(f"Score: {score}  High Score: {high_score}", align="center", font=("Arial", 18, "normal"))
            pen.goto(0, 200)
            pen.write("You lost! Press R to reselect difficulty, or wait to continue.", align="center", font=("Arial", 12, "normal"))
            # wait a short while to allow pressing R
            wait_count = 0
            while DIFFICULTY is None and wait_count < 50:
                win.update()
                time.sleep(0.1)
                wait_count += 1

    # Rắn tự cắn
    for segment in segments:
        if segment.distance(head) < 20:
            time.sleep(1)
            head.goto(0, 0)
            head.direction = "stop"
            for s in segments:
                s.goto(1000, 1000)
            segments.clear()
            score = 0
            delay = 0.1
            pen.clear()
            pen.write(f"Score: {score}  High Score: {high_score}", align="center", font=("Arial", 18, "normal"))
            pen.goto(0, 200)
            pen.write("You lost! Press R to reselect difficulty, or wait to continue.", align="center", font=("Arial", 12, "normal"))
            wait_count = 0
            while DIFFICULTY is None and wait_count < 50:
                win.update()
                time.sleep(0.1)
                wait_count += 1

    time.sleep(delay)