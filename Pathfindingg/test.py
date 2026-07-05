import sys
import time
import pygame
def render():
    for Y in range(-20, 20):
        print("")
        for X in range(-40, 40):
            imagin = ((Y/20) + centerY)/zoom
            num = ((X/40) + centerX)/zoom
            com = complex(num, imagin)
            Z = 0
            detail = 30
            while abs(Z) <= 2 and detail > 0:
                Z = (Z * Z - Z) + com
                detail-=1
            if detail == 0:
                print("❚",end="")
            else:
                print(" ",end="")
centerX = -0.5
centerY = 0.0
zoom = 1.2
renderCount = 0
pygame.init()
render()
while True:
    for event in pygame.event.get():
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_w:
                print("\033c", end="")
                centerY-=0.1
                render()
            if event.key == pygame.K_s:
                print("\033c", end="")
                centerY+=0.1
                render()
            if event.key == pygame.K_a:
                print("\033c", end="")
                centerX-=0.1
                render()
            if event.key == pygame.K_d:
                print("\033c", end="")
                centerX+=0.1
                render()
            if event.key == pygame.K_n:
                print("\033c", end="")
                zoom+=0.1
                render()
            if event.key == pygame.K_m:
                print("\033c", end="")
                zoom-=0.1
                render()