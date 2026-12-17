import sys
import pygame

from ragner import Ragner
from einstellungen import Einstellungen
from kugel import Kugel
from feind import Feind
from statistiken import Statistiken
from button import Button
import spiel_funktionen as sp
from punktetafel import Punktetafel

class WeltraumRagnar():
    def __init__(self):
        pygame.init()
        
        self.einstellungen = Einstellungen()
        self.fenster = pygame.display.set_mode(
            (self.einstellungen.fenster_breite, self.einstellungen.fenster_hoehe)
            , pygame.RESIZABLE | pygame.SCALED)
        pygame.display.set_caption("Weltraum Ragnar")    
        self.uhr = pygame.time.Clock()  
        self.ragner = Ragner(self)   
        self.kugeln = pygame.sprite.Group()
        self.feinde = pygame.sprite.Group()
        sp.feinde_erstellen(self.feinde, self)
        self.statistiken = Statistiken(self)
        self.spiel_aktiv = False
        self.button = Button(self, "SPIELEN")
        self.punktetafel = Punktetafel(self)
        
    def spiel_ausfuehren(self):
        self.laeuft = True
        while self.laeuft:
            sp.ereignisse_ueberpruefen(self.ragner, self.kugeln, self)  
            if self.spiel_aktiv:
                sp.objekte_aktualisieren(self.ragner, self.kugeln, self.feinde, self)        
            sp.fenster_aktualisieren(self.ragner, self.kugeln, self.feinde, self)

     

                   
if __name__ == "__main__":
    spiel = WeltraumRagnar()
    spiel.spiel_ausfuehren()


    
