from pathlib import Path
import pygame

class Ranger():
    # Initialisiert das Raumschiff und seine Eigenschaften.

    def __init__(self, spiel):
        self.fenster = spiel.fenster
        self.einstellungen = spiel.einstellungen
        self.fenster_rechteck = self.fenster.get_rect()
        self.image = pygame.image.load(
            str(Path(__file__).resolve().parent / "bilder" / "Ranger.png")
            ).convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.midbottom = self.fenster_rechteck.midbottom
        self.x = float(self.rect.x)
        self.bewegung_nach_rechts = False
        self.bewegung_nach_links = False

    # Aktualisiert die Position des Raumschiffs innerhalb des Fensters.
    def update(self):
        if self.bewegung_nach_rechts:
            self.x += self.einstellungen.ranger_geschwindigkeit
        if self.bewegung_nach_links:
            self.x -= self.einstellungen.ranger_geschwindigkeit
        self.x = max(0, min(self.x, self.fenster_rechteck.right - self.rect.width))
        self.rect.x = int(self.x)

    # Zeichnet das Raumschiff an seiner aktuellen Position.
    def blitme(self):
        self.fenster.blit(self.image, self.rect)