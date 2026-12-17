import pygame

class Einstellungen():
    def __init__(self):
        """Fenster Einstellungen"""
        self.fenster_breite = 1300
        self.fenster_hoehe = 750
        self.bg_farbe = (11, 16, 38)
        self.fps = 60
        self.feind_punkte = 50
        self.geschwidigkeitsfaktor = 1.2
        self.punkte_faktor = 1.5
        self.dynamische_einstellungen()

    def dynamische_einstellungen(self):
        """Ragner Einstellungen"""
        self.ragner_geschwindigkeit = 7
        self.ragner_limit = 3
        
        """Kugel Einstellungen"""
        self.kugel_geschwindigkeit = 5
        self.kugel_limit = 3

        """Feind Einstellungen"""    
        self.feind_geschwindigkeit = 1
        self.feind_absenkschritt = 20
        self.feind_richtung = 1

    def geschwindigkeit_erhoehen(self):
        self.ragner_geschwindigkeit *= self.geschwidigkeitsfaktor
        self.kugel_geschwindigkeit *= self.geschwidigkeitsfaktor
        self.feind_geschwindigkeit *= self.geschwidigkeitsfaktor
        self.feind_punkte = int(self.feind_punkte * self.geschwidigkeitsfaktor)
