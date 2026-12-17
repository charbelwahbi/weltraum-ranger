import pygame
from pygame.sprite import Sprite

class Feind(Sprite):
    def __init__(self, spiel):
        super().__init__()
        self.fenster = spiel.fenster
        self.einstellungen = spiel.einstellungen
        self.image = pygame.image.load("bilder/Feind.png")
        pygame.transform.scale_by(self.image, 0.2)
        self.rect = self.image.get_rect()
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)

    def feind_zeichnen(self):    
       self.fenster.blit(self.image, self.rect)


    
    def aktualisieren(self):  
        self.x += self.einstellungen.feind_geschwindigkeit * self.einstellungen.feind_richtung       
        self.rect.x = int(self.x)

    def rand_erreicht(self):
        nächste_x = self.x + self.einstellungen.feind_richtung
        return (
            nächste_x + self.rect.width >= self.fenster.get_width() or
            nächste_x <= 0
        )
    
    

    



