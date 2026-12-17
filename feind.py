from pathlib import Path
import pygame
from pygame.sprite import Sprite

class Feind(Sprite):
    # Initialisiert den Feind und seine Eigenschaften.
    def __init__(self, spiel):
        super().__init__()
        self.fenster = spiel.fenster
        self.einstellungen = spiel.einstellungen
        self.image = pygame.image.load(
            str(Path(__file__).resolve().parent / "bilder" / "Feind.png")
            ).convert_alpha()
        self.rect = self.image.get_rect()
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)

    # Zeichnet den Feind an seiner aktuellen Position.
    def feind_zeichnen(self):    
       self.fenster.blit(self.image, self.rect)
    
    # Aktualisiert die horizontale Position des Feindes.
    def aktualisieren(self):  
        self.x += (self.einstellungen.feind_geschwindigkeit *
                    self.einstellungen.feind_richtung)       
        self.rect.x = int(self.x)

    # Prüft, ob der Feind bei seiner nächsten Bewegung den Fensterrand erreicht.
    def rand_erreicht(self):
        naechste_x = self.x + (self.einstellungen.feind_geschwindigkeit 
                               * self.einstellungen.feind_richtung)
        return (naechste_x + self.rect.width >= self.fenster.get_width() or
            naechste_x <= 0)