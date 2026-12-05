import turtle
import random

# 게임 화면 설정
screen = turtle.Screen()
screen.title("Turtle Food Game")
screen.bgcolor("lightblue")
screen.setup(600, 600)

# 거북이 생성
player = turtle.Turtle()
player.shape("turtle")
player.color("green")
player.penup()
player.speed(0)

# 먹이 생성
food = turtle.Turtle()
food.shape("circle")
food.color("red")
food.penup()
food.speed(0)
food.goto(random.randint(-250, 250),
          random.randint(-250, 250))

# 점수 설정
score = 0

pen = turtle.Turtle()
pen.hideturtle()
pen.penup()
pen.goto(0, 260)
pen.write("Score: 0", align="center",
          font=("Arial", 20, "bold"))

# 먹이 먹기 및 점수 확인
def check_food():
    global score

    if player.distance(food) < 20:
        score += 1

        food.goto(random.randint(-250, 250),
                  random.randint(-250, 250))

        pen.clear()
        pen.write("Score: " + str(score),
                  align="center",
                  font=("Arial", 20, "bold"))

        if score == 10:
            food.hideturtle()
            pen.goto(0, 0)
            pen.write("GAME CLEAR!",
                      align="center",
                      font=("Arial", 30, "bold"))

# 방향키 이동 함수
def up():
    if score < 10 and player.ycor() < 250:
        player.setheading(90)
        player.forward(20)
        check_food()

def down():
    if score < 10 and player.ycor() > -250:
        player.setheading(270)
        player.forward(20)
        check_food()

def left():
    if score < 10 and player.xcor() > -250:
        player.setheading(180)
        player.forward(20)
        check_food()

def right():
    if score < 10 and player.xcor() < 250:
        player.setheading(0)
        player.forward(20)
        check_food()

# 키보드 설정
screen.listen()
screen.onkey(up, "Up")
screen.onkey(down, "Down")
screen.onkey(left, "Left")
screen.onkey(right, "Right")

screen.mainloop()
