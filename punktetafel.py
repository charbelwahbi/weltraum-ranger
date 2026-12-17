import pygame


class Punktetafel:
    # Initialisiert die Punktetafel.
    def __init__(self, spiel):
        self.fenster = spiel.fenster
        self.statistiken = spiel.statistiken
        self.schriftart = pygame.font.Font(None, 30)

    # Zeigt die Punktzahl, Bestleistung, Leben und das Level an.
    def punktetafel_anzeigen(self):
        textfarbe = (240, 240, 240)
        punktzahl = self.schriftart.render(
            f"Punkte: {self.statistiken.punktzahl:,}", True, textfarbe )
        bestpunktzahl = self.schriftart.render(
            f"Bestleistung: {self.statistiken.bestpunktzahl:,}",True, textfarbe)
        leben = self.schriftart.render(
            f"Leben: {self.statistiken.verbleibende_ranger}", True, textfarbe)
        level = self.schriftart.render(
            f"Level: {self.statistiken.level}", True, textfarbe)
        self.fenster.blit(punktzahl,
            punktzahl.get_rect(topright=(self.fenster.get_width() - 15, 10)))
        self.fenster.blit(bestpunktzahl,
            bestpunktzahl.get_rect(midtop=(self.fenster.get_width() // 2, 10)))
        self.fenster.blit(leben, (15, 10))
        self.fenster.blit(level,level.get_rect(
            topright=(self.fenster.get_width() - 15, 40)))