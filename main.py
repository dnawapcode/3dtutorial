import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

# Define vertices of a cube
vertices = (
    (1, -1, -1),
    (1, 1, -1),
    (-1, 1, -1),
    (-1, -1, -1),
    (1, -1, 1),
    (1, 1, 1),
    (-1, -1, 1),
    (-1, 1, 1)
)

# Define edges connecting the vertices
edges = (
    (0, 1), (0, 3), (0, 4),
    (2, 1), (2, 3), (2, 7),
    (6, 3), (6, 4), (6, 7),
    (5, 1), (5, 4), (5, 7),
    (0, 6),(0,2),(1,3),(1,5),(7,4),(2,5),
)

def Cube():
    glBegin(GL_LINES)
    glColor3f(1.0, 1.0, 0.0) # Set line color to white
    for edge in edges:
        for vertex in edge:
            glVertex3fv(vertices[vertex])
    glEnd()

def main():
    pygame.init()
    display = (800, 600)
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)

    gluPerspective(45, (display[0] / display[1]), 0.1, 50.0)
    
    # Zoom out a bit to see the cube
    glTranslatef(0.0, 0.0, -5)

    last_pos = None
    rot_x = 0
    rot_y = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1: # Left mouse button
                    last_pos = pygame.mouse.get_pos()
            
            if event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    last_pos = None

            if event.type == pygame.MOUSEMOTION:
                if last_pos:
                    curr_pos = pygame.mouse.get_pos()
                    dx = curr_pos[0] - last_pos[0]
                    dy = curr_pos[1] - last_pos[1]
                    
                    rot_y += dx * 0.5
                    rot_x += dy * 0.5
                    
                    last_pos = curr_pos

        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        
        glPushMatrix()
        glRotatef(rot_x, 1, 0, 0)
        glRotatef(rot_y, 0, 1, 0)
        Cube()
        glPopMatrix()

        pygame.display.flip()
        pygame.time.wait(10)

if __name__ == "__main__":
    main()
