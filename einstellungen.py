class Einstellungen():
    # Initialisiert die grundlegenden Spieleinstellungen.
    def __init__(self):
        
        self.fenster_breite = 1300
        self.fenster_hoehe = 750
        self.hintergrundfarbe = (11, 16, 38)
        self.fps = 60    
        self.geschwindigkeitsfaktor = 1.2
        self.punktefaktor = 1.5
        self.dynamische_einstellungen_initialisieren()

    # Setzt die dynamischen Spieleinstellungen auf ihre Anfangswerte zurück.
    def dynamische_einstellungen_initialisieren(self):
        self.ranger_geschwindigkeit = 7
        self.ranger_anzahl = 3    
        self.kugel_geschwindigkeit = 5
        self.kugel_limit = 3
        self.feindpunkte = 50
        self.feind_geschwindigkeit = 1
        self.feind_absenkschritt = 20
        self.feind_richtung = 1

    # Erhöht die Spielgeschwindigkeit und die Punkte pro Feind.
    def schwierigkeit_erhoehen(self):
        self.ranger_geschwindigkeit *= self.geschwindigkeitsfaktor
        self.kugel_geschwindigkeit *= self.geschwindigkeitsfaktor
        self.feind_geschwindigkeit *= self.geschwindigkeitsfaktor
        self.feindpunkte = int(self.feindpunkte * self.punktefaktor)