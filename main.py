import pygame as pg
import random
import math
sin = math.sin
cos = math.cos

pg.display.set_caption("Wavi")

WIDTH , HEIGHT = 700,700
RECT_SIZE = 15
CAM = 0.75
screen = pg.display.set_mode((WIDTH, HEIGHT))
clock = pg.time.Clock()

points = [
    ( 0.25  ,  0.25 ,  -0.25), # top right    0         
    ( -0.25 ,  0.25 ,  -0.25), # top left     1
    ( 0.25  , -0.25 ,  -0.25), # bottom right 2
    ( -0.25 , -0.25 ,  -0.25), # bottom left  3

    ( 0.25  ,  0.25 ,  0.25), # top right    4
    ( -0.25 ,  0.25 ,  0.25), # top left      5
    ( 0.25  , -0.25 ,  0.25), # bottom right 6
    ( -0.25 , -0.25 ,  0.25), # bottom left  7
]

edges = [
    (0,1),
    (1,3),
    (3,2),
    (2,0),

    (4,5),
    (5,7),
    (7,6),
    (6,4),

    (0,4),
    (1,5),
    (2, 6),
    (3, 7),
]

# takes screen coords and converts to  pygame coords (x , y , z)
def world(world_point):
    x, y, z = world_point
    x = ((x + 1) / 2) * WIDTH
    y = (1 - (y + 1) / 2) * HEIGHT
    return (x, y, z)

def rotate_z(point, theta):
    x, y, z = point
    
    X = x * cos(theta) - z * sin(theta)
    Z = x * sin(theta) + z * cos(theta)

    return (X, y, Z)

def project(wpoint):
    x , y, z = wpoint
    X = x / z
    Y = y / z
    return (X, Y, z)

def move(dz):
    for i in range(0, len(points)):
        x ,y ,z = points[i]
        points[i] = (x, y, z+dz)

def display_face(theta):
    for edge in edges:
        p1, p2 = points[edge[0]], points[edge[1]]

        p1 = rotate_z(p1, theta)
        p2 = rotate_z(p2, theta)

        p1 = (p1[0], p1[1], p1[2] + CAM)
        p2 = (p2[0], p2[1], p2[2] + CAM)
        
        p1 = project(p1)
        p2 = project(p2)

        x1, y1, z1 = world(p1)
        x2, y2, z2 = world(p2)
        pg.draw.line(screen, "WHITE", (x1, y1), (x2, y2), 2)

loop = True
theta = 0

while loop:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            loop = False

    dt = clock.tick(30) / 1000

    screen.fill("BLACK")  
    theta += dt
    display_face(theta)
    pg.display.flip()
pg.quit()