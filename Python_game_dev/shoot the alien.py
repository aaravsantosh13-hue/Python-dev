import pgzrun
from random import randint

WIDTH = 700
HEIGHT = 700
TITLE = "Shoot the Alien!"

alien = Actor("alien", (50, 50))

message = ""

def draw():

    screen.clear()
    screen.fill("black")
    alien.draw()
    screen.draw.text(message, center=(WIDTH // 2, 50), fontsize=25, color="white")


def place_alien():

    alien.x = randint(50, WIDTH - 50)
    alien.y = randint(50, HEIGHT - 50)


def on_mouse_up(pos):

    global message

    if alien.collidepoint(pos):

        message = "Good shot!"
        place_alien()

    else:

        message = "You missed..."


place_alien()

pgzrun.go()