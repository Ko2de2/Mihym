import pygame, random

def spawn_enemy(self):
        side = random.choice(["top", "bottom", "left", "right"])
        self.size = 30
        if side == "top":
            rect = pygame.Rect(self.player.centerx - self.size//2, 0, self.size, self.size)
            return [rect, (0, 1), pygame.K_i]   # key "I"
        elif side == "bottom":
            rect = pygame.Rect(self.player.centerx - self.size//2, self.HEIGHT - self.size, self.size, self.size)
            return [rect, (0, -1), pygame.K_k]  # key "K"
        elif side == "left":
            rect = pygame.Rect(0, self.player.centery - self.size//2, self.size, self.size)
            return [rect, (1, 0), pygame.K_j]   # key "J"
        else:  # right
            rect = pygame.Rect(self.WIDTH - self.size, self.player.centery - self.size//2, self.size, self.size)
            return [rect, (-1, 0), pygame.K_l]  # key "L"
