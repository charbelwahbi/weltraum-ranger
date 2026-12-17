from pathlib import Path
import pygame
from pygame.sprite import Sprite

class Kugel(Sprite):
    # Initialisiert die Eigenschaften und die Startposition der Kugel.
    def __init__(self, spiel):
        super().__init__()
        self.fenster = spiel.fenster
        self.einstellungen = spiel.einstellungen
        
        self.image = pygame.image.load(
    str(Path(__file__).resolve().parent / "bilder" / "Kugel.png")
    ).convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.midbottom = spiel.ranger.rect.midtop
        self.y = float(self.rect.y)

    # Aktualisiert die vertikale Position der Kugel.
    def aktualisieren(self):
        self.y -= self.einstellungen.kugel_geschwindigkeit
        self.rect.y = int(self.y)

    # Zeichnet die Kugel an ihrer aktuellen Position.
    def kugel_zeichnen(self):
        self.fenster.blit(self.image, self.rect)