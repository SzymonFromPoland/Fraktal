import pygame_widgets
import pygame
import math
from pygame.locals import *
import pygame_widgets.button
import pygame_widgets.slider


w,h = 1600, 1200
size = 300
n = 5

xp = w/2
yp = 720
mx, my = (0,0)

run = True
sliding = False


pygame.init()
win = pygame.display.set_mode((w, h))

steps_slider = pygame_widgets.slider.Slider(win, 50, 50, 250, 30, min=1, max = 10, step=1, handleColour = (255,255,255), handleRadius = 17, initial = 5)
size_slider = pygame_widgets.slider.Slider(win, 50, 100, 250, 30, min=100, max = 10000, step=1, handleColour = (255,255,255), handleRadius = 17, initial = 300)
# quit_bt = pygame_widgets.button.Button(win, 50, 150, 100, 50, text="Exit", fontSize = 40, onClick=lambda: (run:=False))



def rysuj(step, skala, punkt = (0,0)):
    x, y = punkt

    dpm = skala * math.tan(math.radians(30))

    a = (x, y + skala / 2)
    b = (x - dpm, y - skala / 2)
    c = (x + dpm, y - skala / 2)

    size = (a, b, c)

    if step == n:
        a2 = (x, y - 3 * skala / 2)
        b2 = (x - dpm * 2, y + skala / 2)
        c2 = (x + dpm * 2, y + skala / 2)

        size2 = (a2, b2, c2)
        pygame.draw.polygon(win, (255,255,255), size2)

    pygame.draw.polygon(win, (0,0,0), size)

    if step == 0:
        pass
    else:
        rysuj(step - 1, skala / 2, (x, y - 3 * skala/4))
        rysuj(step - 1, skala / 2, (x - dpm, y + skala/4))
        rysuj(step - 1, skala / 2, (x + dpm, y + skala/4))


rysuj(n, size, (xp, yp))

while run:

    sliding = size_slider.selected or steps_slider.selected
    

    events = pygame.event.get()
    for e in events:
        if e.type == QUIT:
            run = False

    n = steps_slider.getValue()
    size = size_slider.getValue()
    pygame.Surface.fill(win, (0,0,0))
    rysuj(n, size, (xp, yp))

    pressed = pygame.mouse.get_pressed()[0]
    
    if not pressed:
        mx, my = pygame.mouse.get_pos()

    if pressed and not sliding:
        xp += pygame.mouse.get_pos()[0] - mx
        yp += pygame.mouse.get_pos()[1] - my
        mx, my = pygame.mouse.get_pos()
    
    pygame_widgets.update(events)
    pygame.display.update()