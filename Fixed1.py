import pygame, sys, random

from Script.action import spawn_enemy

class game:
    def __init__(self):
        pygame.init()

        self.WIDTH, self.HEIGHT = 800, 600
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        self.clock = pygame.time.Clock()

        # Player in the middle
        self.player = pygame.Rect(0, 0, 40, 40)
        self.player.center = (self.WIDTH // 2, self.HEIGHT // 2)

        # Enemy list (rect, direction, key)
        self.enemies = []

        # Spawn function (aligned to player)
    def run(self):   
        Running = True
        # Timer
        SPAWN_DELAY = 500
        last_spawn = pygame.time.get_ticks()
        speed = 7

        while Running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    Running = False
            
            # Spawn enemies one by one
                now = pygame.time.get_ticks()
                if now - last_spawn > SPAWN_DELAY:
                    self.enemies.append(spawn_enemy(self))
                    last_spawn = now

            # Move enemies + check near zone
            for enemy in self.enemies[:]:
                rect, direction, key = enemy
                rect.x += direction[0] * speed
                rect.y += direction[1] * speed

                keys = pygame.key.get_pressed()

                # If enemy near player (within 50px), check key press
                if self.player.colliderect(rect.inflate(50, 50)):
                    if keys[key]:
                        self.enemies.remove(enemy)  # eliminate enemy
                    elif rect.colliderect(self.player):  
                        print("Player hit!")  # later can subtract HP
                        self.enemies.remove(enemy)
            
            # Draw
            self.screen.fill((255, 255, 255))
            pygame.draw.rect(self.screen, (0, 0, 255), self.player)
            for rect, _, _ in self.enemies:
                pygame.draw.rect(self.screen, (255, 0, 0), rect)

            pygame.display.update()
            self.clock.tick(60)

        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    g = game()
    g.run()