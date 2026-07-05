# netspace - a gamified network simulator
# by Joey S. (https://github.com/joeystoo)
# copyrighted 2026 ©

# IMPORTS
import time
import pygame
import sys
from device import Node
from deviceReg import DeviceReg
from packetManager import *

gameLog = []
registry = DeviceReg()
def gameTick():
    devices = registry.getValues().values()
    for device in devices:
        device.process(gameLog)
    for device in devices:
        device.queue = device.incoming
        device.incoming = []

registry.newDevice(1234, "01:23", 0)
registry.addPort(1234, "p1")


registry.newDevice(1235, "45:67", 0)
registry.addPort(1235, "p1")


registry.newDevice(1111, "11:11", 1)
registry.addPort(1111, "p1")
registry.addPort(1111, "p2")
registry.addPort(1111, "p3")


registry.newDevice(2222, "22:22", 1)
registry.addPort(2222, "p1")
registry.addPort(2222, "p2")
registry.addPort(2222, "p3")


registry.connect(1234, "p1", 1111, "p1")
registry.connect(1235, "p1", 2222, "p1")

registry.connect(1111, "p2", 2222, "p3")
registry.connect(2222, "p2", 1111, "p3")

#MUAHAHAHAHA

# INIT
pygame.init()
displayInf = pygame.display.Info()
screen_width = displayInf.current_w
screen_height = displayInf.current_h
width = 800
height = 800
screen = pygame.display.set_mode((width, height), pygame.RESIZABLE)
font = pygame.font.SysFont(None, 24)
pygame.display.set_caption("NetSpace")
clock = pygame.time.Clock()
# TIMING SETUP
framerate = 60
tickrate = 5
frameCount = 0

running = True

# MAIN LOOP
while running:
    frameCount = frameCount + 1
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.VIDEORESIZE:
            width, height = event.size
            screen = pygame.display.set_mode((width, height), pygame.RESIZABLE)
    # logic
    if frameCount >= framerate/tickrate:
        frameCount = 0
        gameTick()
    screen.fill((0, 0, 0))
    # drawing
    padding = 10
    y = padding
    for line in gameLog[:]:
        surf = font.render(str(line), True, (255, 255, 255))
        screen.blit(surf, (padding, y))
        y += surf.get_height() + 2
    pygame.display.flip()
    clock.tick(framerate)

pygame.quit()
sys.exit()