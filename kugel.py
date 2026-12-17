import pygame
from pygame.sprite import Sprite

class Kugel(Sprite):
    def __init__(self, spiel):
        """Grundeigenschaften der Kugel"""
        super().__init__()
        self.fenster = spiel.fenster
        self.einstellungen = spiel.einstellungen
        
        self.image = pygame.image.load("bilder/Kugel.png")
        self.rect = self.image.get_rect()
        self.rect.midbottom = spiel.ragner.rect.midtop
        self.y = float(self.rect.y)

    def aktualisieren(self):
        """Kugel im Fenster aktualisieren"""
        self.y -= self.einstellungen.kugel_geschwindigkeit
        self.rect.y = int(self.y)

    def kugel_zeichnen(self):
        """Kugel im zeichnen"""
        self.fenster.blit(self.image, self.rect)