import pygame
pygame.init()

screen = pygame.display.set_mode((600,600))
screen.fill("white")
pygame.display.update()


Camera = pygame.image.load("C:\\Users\\Hp\\Desktop\\Pro Game Development\\camera.jpg")
Calculator = pygame.image.load("C:\\Users\\Hp\\Desktop\\Pro Game Development\\calculator.jpg")
Music = pygame.image.load("C:\\Users\\Hp\\Desktop\\Pro Game Development\\spotify.jpg")


screen.blit(Camera,(90,90))
screen.blit(Calculator,(90,260))
screen.blit(Music,(90,0))

font = pygame.font.SysFont("calibri",40)

text1 = font.render("Songs",True,"black")
text2 = font.render("Photos",True,"black")
text3 = font.render("Math",True,"black")

screen.blit(text1,(360,90))
screen.blit(text2,(360,260))
screen.blit(text3,(360,0))

pygame.display.update()

run = True
while run:
    event = pygame.event.poll()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    if event.type == pygame.MOUSEBUTTONDOWN:
        pos = pygame.mouse.get_pos()
        pygame.draw.circle(screen,"black",(pos),30)
        pygame.display.update()

    elif event.type == pygame.MOUSEBUTTONUP:
        pos1 = pygame.mouse.get_pos()
        pygame.draw.line(screen,"black",(pos),(pos1),20)
        pygame.draw.circle(screen,"black",(pos1),30)
        pygame.display.update()