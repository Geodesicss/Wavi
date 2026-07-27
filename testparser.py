import objparser as objp
import pygame as pg
import math
sin = math.sin
cos = math.cos

objp.feed("./resources/test.obj")
points, edges = objp.contents()

WIDTH , HEIGHT = 700,700
CAM = 2.5
screen = pg.display.set_mode((WIDTH, HEIGHT))
clock = pg.time.Clock()

# takes screen coords and converts to  pygame coords (x , y , z)
def world(world_point):
    x, y, z = world_point
    x = ((x + 1) / 2) * WIDTH
    y = (1 - (y + 1) / 2) * HEIGHT
    return (x, y, z)

def project(wpoint):
    x , y, z = wpoint
    if z == 0:
        z = 0.00001

    x -= 0.5
    y -= 0.5
    z += CAM
    X = x / z
    Y = y / z
    return (X, Y, z)

def rotate_z(point, theta):
    x, y, z = point

    X = x * cos(theta) - z * sin(theta)
    Z = x * sin(theta) + z * cos(theta)

    return (X, y, Z)

def batch_display(set_of_edges, dt):
    for edge in set_of_edges:
        x1, y1, z1 = rotate_z(edge[0], dt)
        x2, y2, z2 = rotate_z(edge[1], dt)

        x1, y1, z1 = project((x1, y1, z1))
        x2, y2, z2 = project((x2, y2, z2))

        x1, y1, z1 = world((x1, y1, z1))
        x2, y2, z2 = world((x2, y2, z2))
        
        pg.draw.line(screen, "WHITE", (x1, y1), (x2,y2))
    
def display_wire_frame(dt):
    for i in range(0 , len(edges) - 3, 4):
        set_of_edges = []
        for j in range(0,3):
            index = (i+j)
            next_index = (i+j+1)
            p1 = points[edges[index]]
            p2 = points[edges[next_index]]
            set_of_edges.append((p1, p2))
        p1 = points[edges[i]]
        p2 = points[edges[i + 3]]
        set_of_edges.append((p1, p2))
    
        batch_display(set_of_edges, dt)

loop = True
angle = 0
while loop:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            loop = False

    dt = clock.tick(30) / 1000

    angle += 2 * math.pi * dt * 0.08

    screen.fill("BLACK")  
    display_wire_frame(angle)
    pg.display.flip()
pg.quit()