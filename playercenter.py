import pygame

class Player():
    def __init__(self):
        self.screen = pygame.display.set_mode((1000, 800))
        self.player = pygame.Rect(0, 0, 50, 50)
        self.player.center = ((1000 // 2, 800 // 2))

    def run(self):  
        Running = True
        while Running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    Running = False
            
            self.screen.fill((255, 255, 255))
            pygame.draw.rect(self.screen, (0, 0, 255), self.player)

            pygame.display.update()

        pygame.quit()

Player().run()
                
            