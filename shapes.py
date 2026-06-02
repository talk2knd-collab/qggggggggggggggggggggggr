import pygame
pygame.init()

WIDTH=600
HEIGHT=600

screen=pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("Shapes")

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

    screen.fill("Blue")
    pygame.draw.circle(screen,"red",(310,170),100,5)
    pygame.draw.rect(screen,"purple",(180,280,250,80),7)
    pygame.draw.rect(screen,"green",(230,370,160,160),8)
    pygame.draw.line(screen,"yellow",(130,240),(250,190),7)
    pygame.draw.ellipse(screen,"orange",(240,320,200,180),3)
    pygame.display.update()
