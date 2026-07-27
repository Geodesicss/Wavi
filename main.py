import objparser as objp
import pygame as pg
import math
sin = math.sin
cos = math.cos

objp.feed("./resources/lowpolycar.obj")
verts, faces = objp.contents()


WIDTH , HEIGHT = 700,700
CAM = 1.5
CAM_Y = 1
screen = pg.display.set_mode((WIDTH, HEIGHT))
pg.display.set_caption("Wavi")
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
    z += CAM
    y -= CAM_Y
    X = x / z
    Y = y / z
    return (X, Y, z)

def rotate_z(point, theta):
    x, y, z = point

    X = x * cos(theta) - z * sin(theta)
    Z = x * sin(theta) + z * cos(theta)

    return (X, y, Z)

def batch_display(edges, angle):
    for edge in edges:
        x1, y1, z1 = verts[edge[0]]
        x2, y2, z2 = verts[edge[1]]

        x1, y1, z1 = rotate_z((x1, y1, z1), angle)
        x2, y2, z2 = rotate_z((x2, y2, z2), angle)
        
        x1, y1, z1 = project((x1, y1, z1 + CAM))
        x2, y2, z2 = project((x2, y2, z2 + CAM))

        x1, y1, z1 = world((x1, y1, z1))
        x2, y2, z2 = world((x2, y2, z2))

        pg.draw.line(screen, "GREEN",(x1, y1), (x2, y2) ,2)
    
    
def display_wire_frame(angle):
    for face in faces:
        size = len(face)
        edges = []
        for i in range(size):
            edges.append((face[ i ], face[ (i+1) % size]))
        batch_display(edges, angle)
    return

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