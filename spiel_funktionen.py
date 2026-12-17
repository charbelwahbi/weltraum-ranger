import sys
import pygame

from kugel import Kugel
from feind import Feind


# Verarbeitet Tastatur-, Maus- und Fensterereignisse.
def ereignisse_ueberpruefen(ranger, kugeln, spiel):
    for ereignis in pygame.event.get():
        if ereignis.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if ereignis.type == pygame.KEYDOWN:
            if ereignis.key == pygame.K_RIGHT:
                ranger.bewegung_nach_rechts = True
            if ereignis.key == pygame.K_LEFT:
                ranger.bewegung_nach_links = True
            if ereignis.key == pygame.K_SPACE and spiel.spiel_aktiv:
                if len(kugeln) < spiel.einstellungen.kugel_limit:
                    kugeln.add(Kugel(spiel))
        if ereignis.type == pygame.KEYUP:
            if ereignis.key == pygame.K_RIGHT:
                ranger.bewegung_nach_rechts = False
            if ereignis.key == pygame.K_LEFT:
                ranger.bewegung_nach_links = False
        if (
            ereignis.type == pygame.MOUSEBUTTONDOWN
            and ereignis.button == 1
        ):
            spiel_button_pruefen(spiel, ereignis.pos)

# Aktualisiert die Kugeln und prüft Kollisionen.
def kugeln_aktualisieren(feinde, kugeln, spiel):
    for kugel in kugeln.copy():
        kugel.aktualisieren()
        if kugel.rect.bottom <= 0:
            kugeln.remove(kugel)
    kugel_feind_kollisionen_pruefen(feinde, kugeln, spiel)

# Erstellt eine Flotte aus mehreren Feindreihen.
def feinde_erstellen(feinde, spiel):
    feind_breite = 50
    feind_hoehe = 40
    freiraum = 100
    abstand = 70
    spalten = max(0,(spiel.fenster.get_rect().width -
                      2 * freiraum+ abstand) // (feind_breite + abstand))
    for zeile in range(3):
        for spalte in range(spalten):
            feind = Feind(spiel)
            feind.rect.x = (freiraum+ spalte * (feind_breite + abstand))
            feind.rect.y = (50 + zeile * (feind_hoehe + abstand))
            feind.x = float(feind.rect.x)
            feinde.add(feind)

# Senkt die Flotte ab und kehrt ihre Richtung um.
def flottenrichtung_wechseln(feinde, spiel):
    if spiel.spiel_aktiv:
        for feind in feinde.sprites():
            feind.rect.y += (spiel.einstellungen.feind_absenkschritt)
        spiel.einstellungen.feind_richtung *= -1

# Prüft, ob die Flotte den Fensterrand erreicht.
def flottenrand_ueberpruefen(feinde, spiel):
    for feind in feinde.sprites():
        if feind.rand_erreicht():
            flottenrichtung_wechseln(feinde, spiel)
            break

# Aktualisiert die Feinde und prüft Kollisionen und den unteren Fensterrand.
def feinde_aktualisieren(feinde, spiel):
    flottenrand_ueberpruefen(feinde, spiel)
    for feind in feinde.sprites():
        feind.aktualisieren()
    if pygame.sprite.spritecollideany(spiel.ranger, feinde):
        ranger_getroffen(feinde, spiel)
    elif any(feind.rect.bottom >= spiel.fenster.get_height() 
             for feind in feinde):
        ranger_getroffen(feinde, spiel)

# Setzt das Spielfeld auf seinen Ausgangszustand zurück.
def spielfeld_zuruecksetzen(spiel):
    spiel.einstellungen.feind_richtung = 1
    spiel.ranger.rect.midbottom = (spiel.fenster.get_rect().midbottom)
    spiel.ranger.x = float(spiel.ranger.rect.x)
    spiel.ranger.bewegung_nach_links = False
    spiel.ranger.bewegung_nach_rechts = False
    spiel.kugeln.empty()
    spiel.feinde.empty()
    feinde_erstellen(spiel.feinde, spiel)

# Verarbeitet den Verlust eines Raumschiffs.
def ranger_getroffen(feinde, spiel):
    spiel.statistiken.verbleibende_ranger -= 1
    if spiel.statistiken.verbleibende_ranger <= 0:
        spiel.spiel_aktiv = False
    else:
        spielfeld_zuruecksetzen(spiel)

# Verarbeitet Treffer, aktualisiert die Punktzahl und startet neue Level.
def kugel_feind_kollisionen_pruefen(feinde, kugeln, spiel):
    statistiken = spiel.statistiken
    kollisionen = pygame.sprite.groupcollide(feinde, kugeln, True, True)
    if kollisionen:
        statistiken.punktzahl += (spiel.einstellungen.feindpunkte 
                                  * len(kollisionen))
        statistiken.bestpunktzahl = max(statistiken.bestpunktzahl,
                                         statistiken.punktzahl)
    if not feinde:
        kugeln.empty()
        spiel.einstellungen.schwierigkeit_erhoehen()
        statistiken.level += 1
        spiel.einstellungen.feind_richtung = 1
        feinde_erstellen(feinde, spiel)

# Aktualisiert alle beweglichen Spielobjekte.
def objekte_aktualisieren(ranger, kugeln, feinde, spiel):
    kugeln_aktualisieren(feinde, kugeln, spiel)
    feinde_aktualisieren(feinde, spiel)
    if spiel.spiel_aktiv:
        ranger.update()

# Prüft, ob die Startschaltfläche angeklickt wurde.
def spiel_button_pruefen(spiel, mausposition):
    if (not spiel.spiel_aktiv and spiel.button.rect.collidepoint(mausposition)):
        spiel_beginnen(spiel)

# Startet ein neues Spiel und setzt die Spielwerte zurück.
def spiel_beginnen(spiel):
    statistiken = spiel.statistiken
    einstellungen = spiel.einstellungen
    einstellungen.dynamische_einstellungen_initialisieren()
    statistiken.statistiken_zuruecksetzen()
    spielfeld_zuruecksetzen(spiel)
    spiel.spiel_aktiv = True

# Zeichnet alle Spielobjekte und aktualisiert das Spielfenster.
def fenster_aktualisieren(ranger, kugeln, feinde, spiel):
    fenster = spiel.fenster
    einstellungen = spiel.einstellungen
    uhr = spiel.uhr
    fenster.fill(einstellungen.hintergrundfarbe)
    ranger.blitme()
    for kugel in kugeln:
        kugel.kugel_zeichnen()
    for feind in feinde:
        feind.feind_zeichnen()
    if not spiel.spiel_aktiv:
        spiel.button.schaltflaeche_zeichnen()
    spiel.punktetafel.punktetafel_anzeigen()
    pygame.display.flip()
    uhr.tick(einstellungen.fps)