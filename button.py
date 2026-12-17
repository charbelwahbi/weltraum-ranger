from pathlib import Path
import pygame

class Schaltflaeche:

    # Initialisiert die Schaltfläche und ihre Beschriftung.
    def __init__(self, spiel, beschriftung):
        self.fenster = spiel.fenster
        self.image = pygame.image.load(
    str(Path(__file__).resolve().parent / "bilder" / "Button.png")
    ).convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.center = self.fenster.get_rect().center
        self.schriftart = pygame.font.SysFont("Arial", 32, bold=True)
        self.beschriftungsbild = self.schriftart.render(
            beschriftung, True, (20, 43, 73))
        self.beschriftungsrechteck = (self.beschriftungsbild.get_rect(
            center=self.rect.center))

    # Zeichnet die Schaltfläche und ihre Beschriftung.
    def schaltflaeche_zeichnen(self):
        self.fenster.blit(self.image, self.rect)
        self.fenster.blit(self.beschriftungsbild, self.beschriftungsrechteck)