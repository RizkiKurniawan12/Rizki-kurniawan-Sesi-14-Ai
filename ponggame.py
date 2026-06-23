from tkinter import *
import random

WIDTH = 900
HEIGHT = 300

PAD_W = 10
PAD_H = 100

BALL_RADIUS = 15
INITIAL_SPEED = 5

PLAYER_1_SCORE = 0
PLAYER_2_SCORE = 0

root = Tk()
root.title("Pong Game AI")

c = Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
c.pack()

c.create_line(WIDTH/2, 0, WIDTH/2, HEIGHT, fill="white")

score_text = c.create_text(
    WIDTH/2,
    30,
    text="0 : 0",
    fill="white",
    font=("Arial", 20)
)

left_pad = c.create_rectangle(
    20,
    HEIGHT/2 - PAD_H/2,
    20 + PAD_W,
    HEIGHT/2 + PAD_H/2,
    fill="white"
)

right_pad = c.create_rectangle(
    WIDTH - 30,
    HEIGHT/2 - PAD_H/2,
    WIDTH - 20,
    HEIGHT/2 + PAD_H/2,
    fill="white"
)

ball = c.create_oval(
    WIDTH/2 - BALL_RADIUS,
    HEIGHT/2 - BALL_RADIUS,
    WIDTH/2 + BALL_RADIUS,
    HEIGHT/2 + BALL_RADIUS,
    fill="white"
)

ball_x_speed = random.choice([-INITIAL_SPEED, INITIAL_SPEED])
ball_y_speed = random.choice([-INITIAL_SPEED, INITIAL_SPEED])

def move_up(event):
    c.move(left_pad, 0, -20)

def move_down(event):
    c.move(left_pad, 0, 20)

root.bind("<Up>", move_up)
root.bind("<Down>", move_down)

def move_ball():
    global ball_x_speed
    global ball_y_speed
    global PLAYER_1_SCORE
    global PLAYER_2_SCORE

    c.move(ball, ball_x_speed, ball_y_speed)

    ball_pos = c.coords(ball)

    if ball_pos[1] <= 0:
        ball_y_speed = -ball_y_speed

    if ball_pos[3] >= HEIGHT:
        ball_y_speed = -ball_y_speed

    left_pos = c.coords(left_pad)
    if (
        ball_pos[0] <= left_pos[2]
        and left_pos[1] < ball_pos[3]
        and left_pos[3] > ball_pos[1]
    ):
        ball_x_speed = -ball_x_speed

    right_pos = c.coords(right_pad)
    if (
        ball_pos[2] >= right_pos[0]
        and right_pos[1] < ball_pos[3]
        and right_pos[3] > ball_pos[1]
    ):
        ball_x_speed = -ball_x_speed

    if ball_pos[0] <= 0:
        PLAYER_2_SCORE += 1
        reset_ball()

    if ball_pos[2] >= WIDTH:
        PLAYER_1_SCORE += 1
        reset_ball()

    c.itemconfig(
        score_text,
        text=f"{PLAYER_1_SCORE} : {PLAYER_2_SCORE}"
    )

    move_ai()

    root.after(20, move_ball)

def move_ai():
    ball_pos = c.coords(ball)
    right_pos = c.coords(right_pad)

    center_ball = (ball_pos[1] + ball_pos[3]) / 2
    center_pad = (right_pos[1] + right_pos[3]) / 2

    if center_ball > center_pad:
        c.move(right_pad, 0, 5)

    elif center_ball < center_pad:
        c.move(right_pad, 0, -5)

def reset_ball():
    global ball_x_speed
    global ball_y_speed

    c.coords(
        ball,
        WIDTH/2 - BALL_RADIUS,
        HEIGHT/2 - BALL_RADIUS,
        WIDTH/2 + BALL_RADIUS,
        HEIGHT/2 + BALL_RADIUS
    )

    ball_x_speed = random.choice([-INITIAL_SPEED, INITIAL_SPEED])
    ball_y_speed = random.choice([-INITIAL_SPEED, INITIAL_SPEED])

move_ball()

root.mainloop()