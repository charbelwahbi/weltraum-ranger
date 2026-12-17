class Statistiken():
    def __init__(self, spiel):
        self.einstellungen = spiel.einstellungen
        self.high_score = 0
        self.zurück_setzen()
                
    def zurück_setzen(self):
        self.ragner_noch = self.einstellungen.ragner_limit
        self.score = 0
        self.level = 1