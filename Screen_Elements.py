import pygame
import sys


pygame.init()


SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("My First Game Screen ")


clock = pygame.time.Clock()
FPS = 60


font = pygame.font.Font(None, 36)


running = True
while running:
    clock.tick(FPS)
    
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
   
    screen.fill(WHITE)
    
    
    pygame.draw.rect(screen, RED, (170, 150, 300, 200))
    
   
    text_surface = font.render("This is my Project!", True, BLACK)
    text_rect = text_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
    screen.blit(text_surface, text_rect)
    
    
    pygame.display.flip()


pygame.quit()
sys.exit()

