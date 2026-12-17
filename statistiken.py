class Statistiken:
    # Initialisiert die Spielstatistiken.
    def __init__(self, spiel):
        self.einstellungen = spiel.einstellungen
        self.bestpunktzahl = 0
        self.statistiken_zuruecksetzen()

    # Setzt die Statistiken für ein neues Spiel zurück.
    def statistiken_zuruecksetzen(self):
        self.verbleibende_ranger = self.einstellungen.ranger_anzahl
        self.punktzahl = 0
        self.level = 1