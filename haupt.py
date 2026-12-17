import sys
import pygame

from ranger import Ranger
from einstellungen import Einstellungen
from kugel import Kugel
from feind import Feind
from statistiken import Statistiken
from button import Schaltflaeche
import spiel_funktionen as sp
from punktetafel import Punktetafel

class WeltraumRagnar():
    # Initialisiert das Spiel und seine Komponenten.
    def __init__(self):
        pygame.init()
        
        self.einstellungen = Einstellungen()
        self.fenster = pygame.display.set_mode(
            (self.einstellungen.fenster_breite, self.einstellungen.fenster_hoehe)
            , pygame.RESIZABLE | pygame.SCALED)
        pygame.display.set_caption("Weltraum Ranger")
        self.uhr = pygame.time.Clock()
        self.ranger = Ranger(self)
        self.kugeln = pygame.sprite.Group()
        self.feinde = pygame.sprite.Group()
        sp.feinde_erstellen(self.feinde, self)
        self.statistiken = Statistiken(self)
        self.spiel_aktiv = False
        self.button = Schaltflaeche(self, "SPIELEN")
        self.punktetafel = Punktetafel(self)
        
    # Führt die Hauptschleife des Spiels aus.
    def spiel_ausfuehren(self):
        self.laeuft = True
        while self.laeuft:
            sp.ereignisse_ueberpruefen(self.ranger, self.kugeln, self)
            if self.spiel_aktiv:
                sp.objekte_aktualisieren(self.ranger, self.kugeln, self.feinde, self)
            sp.fenster_aktualisieren(self.ranger, self.kugeln, self.feinde, self)


if __name__ == "__main__":
    spiel = WeltraumRagnar()
    spiel.spiel_ausfuehren()