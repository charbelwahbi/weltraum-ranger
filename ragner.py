import pygame

class Ragner():
    def __init__(self, spiel):
        self.fenster = spiel.fenster
        self.einstellungen = spiel.einstellungen
        self.fenster_rect = self.fenster.get_rect()
        self.image = pygame.image.load("bilder/Ragner.png")
        self.rect = self.image.get_rect()
        self.rect.midbottom = self.fenster_rect.midbottom
        self.x = float(self.rect.x)
        self.bewegen_rechts = False
        self.bewegen_links = False
    def update(self):
        if self.bewegen_rechts:
            self.x += self.einstellungen.ragner_geschwindigkeit
        if self.bewegen_links:
            self.x -= self.einstellungen.ragner_geschwindigkeit
        self.x = max(0, min(self.x, self.fenster_rect.right - self.rect.width))
        self.rect.x = int(self.x)
    def blitme(self):
        self.fenster.blit(self.image, self.rect)
    

