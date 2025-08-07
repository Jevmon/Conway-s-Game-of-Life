import pygame
import keyboard
from random import choice

WINDOW = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
WIDTH, HEIGHT = [int(x) for x in WINDOW.get_size()]
CUBE_SIZE = 5
clock = pygame.time.Clock()

def quit():
    global running
    running = False

keyboard.add_hotkey('escape', quit)

class Point:
    def __init__(self, Y, X, alive=False):
        self.Y = Y
        self.X = X
        self.alive = alive

    def change_state(self, state):
        self.alive = state

    def check_if_alive(self, grid):
        counting = 0
        for y in range(-1,2):
            for x in range(-1,2):
                if x == 0 and y == 0:
                    continue
                elif 0 <= self.Y + y < len(grid) and 0 <= self.X + x < len(grid[0]):
                    if grid[self.Y+y][self.X+x].alive:
                        counting+=1
        if counting == 3 or (self.alive and counting == 2):
            return True
        return False

grid = [[Point(Y=y, X=x) for x in range(int(WIDTH/CUBE_SIZE))] for y in range(int(HEIGHT/CUBE_SIZE))]
for _ in range(int(len(grid)*len(grid[0])/2)):
    y = choice(grid)
    choice(y).alive = True

running = True
def create_map():
    for layer in grid:
            for c in layer:
                if c.alive:
                    color = (255,255,255)
                else:
                    color = (0,0,0)
                pygame.draw.rect(WINDOW, color, (c.X*CUBE_SIZE, c.Y*CUBE_SIZE, CUBE_SIZE, CUBE_SIZE))
    pygame.display.flip()

def next_phase():
    global grid
    next_states = [[c.check_if_alive(grid) for c in row] for row in grid]
    for y, row in enumerate(grid):
        for x, c in enumerate(row):
            c.alive = next_states[y][x]
    create_map()

create_map()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    clock.tick(120)
    next_phase()