import pygame

class Punktetafel:
    def __init__(self, spiel):
        self.fenster = spiel.fenster
        self.statistiken = spiel.statistiken
        self.font = pygame.font.Font(None, 30)

    def show_score(self):
        color = (240, 240, 240)
        score = self.font.render(f"Score: {self.statistiken.score:,}", True, color)
        high = self.font.render(f"High: {self.statistiken.high_score:,}", True, color)
        lives = self.font.render(f"Lives: {self.statistiken.ragner_noch}", True, color)
        self.fenster.blit(score, score.get_rect(topright=(self.fenster.get_width()-15, 10)))
        self.fenster.blit(high, high.get_rect(midtop=(self.fenster.get_width()//2, 10)))
        self.fenster.blit(lives, (15, 10))
        level = self.font.render(f"Level: {self.statistiken.level}", True, color)
        self.fenster.blit(level, level.get_rect(topright=(self.fenster.get_width()-15, 40)))