import pygame

class Button():
    def __init__(self, spiel, beschriftung):
        self.fenster = spiel.fenster
        self.image = pygame.image.load("bilder/Button.png")
        self.rect = self.image.get_rect()
        self.rect.center = self.fenster.get_rect().center
        self.font = pygame.font.SysFont("Arial", 32, bold=True )
        self.beschriftung_image = self.font.render(beschriftung, True, (20, 43, 73))
        self.beschriftung_rect = self.beschriftung_image.get_rect(center=self.rect.center)

    def button_zeichnen(self):
        self.fenster.blit(self.image, self.rect)
        self.fenster.blit(self.beschriftung_image, self.beschriftung_rect)