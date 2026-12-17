# Schreiben alle Funktionen hier, damit das Hauptprogram in Ordnung bleibt.

import sys
import pygame

from kugel import Kugel
from feind import Feind

def ereignisse_ueberpruefen(ragner, kugeln, spiel):
    """Tastatur und Maus Ereignisse"""
    ragner = spiel.ragner
    kugeln = spiel.kugeln
    for ereignis in pygame.event.get():
        if ereignis.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        # Wenn das Ereignis ein Tastendruck ist.    
        if ereignis.type == pygame.KEYDOWN:
            if ereignis.key == pygame.K_RIGHT:
                ragner.bewegen_rechts = True
            if ereignis.key == pygame.K_LEFT:
                ragner.bewegen_links = True
            if ereignis.key == pygame.K_SPACE and spiel.spiel_aktiv:
                if len(kugeln) < spiel.einstellungen.kugel_limit:
                    kugeln.add(Kugel(spiel))
        # Wenn das Ereignis das Loslassen einer Taste ist.       
        if ereignis.type == pygame.KEYUP:
            if ereignis.key == pygame.K_RIGHT:
                ragner.bewegen_rechts = False
            if ereignis.key == pygame.K_LEFT:
                ragner.bewegen_links = False
        if ereignis.type == pygame.MOUSEBUTTONDOWN and ereignis.button == 1:
            spiel_button_prüfen(spiel, ereignis.pos)

def kugeln_erschaffen(feinde, kugeln, spiel):
    """Erschaffen Kugeln im Fenster"""
    kugeln = spiel.kugeln
    for kugel in kugeln.copy():
        kugel.aktualisieren()
        if kugel.rect.y < 0:
             kugeln.remove(kugel)
    feinde_kugeln_collisons(feinde, kugeln, spiel)        
def feinde_erstellen(feinde, spiel):
    """Erschaffen Feinde im Fenster"""
    feinde = spiel.feinde
    feind_breit = 50
    feind_höhe = 40
    freiraum = 100
    abstand = 70
    
    spalten = max(0,
        (spiel.fenster.get_rect().width - 2 * freiraum + abstand)//
          (feind_breit + abstand))
    for zeile in range(3):
        for spalte in range(spalten):
            feind = Feind(spiel)
            feind.rect.x = freiraum + spalte * (feind_breit + abstand)
            feind.rect.y = 50 + zeile * (feind_höhe + abstand )
            feind.x = float(feind.rect.x)
            feinde.add(feind)

def flotte_richtung_wechseln(feinde, spiel):
    feinde = spiel.feinde
    if spiel.spiel_aktiv:
        for feind in feinde.sprites():
            feind.rect.y += spiel.einstellungen.feind_absenkschritt
        spiel.einstellungen.feind_richtung *= -1



def flottenrand_überprüfen(feinde, spiel):

    for feind in feinde.sprites():
        if feind.rand_erreicht():
            flotte_richtung_wechseln(feinde, spiel)
            break
def feinde_aktualisiern(feinde, spiel):
    flottenrand_überprüfen(feinde, spiel)
    feinde = spiel.feinde
    for feind in feinde.sprites():        
        feind.aktualisieren()
    if pygame.sprite.spritecollideany(spiel.ragner, feinde):
        ragner_hit(feinde, spiel)
    elif any(feind.rect.bottom >= spiel.fenster.get_height() for feind in feinde):
        ragner_hit(feinde, spiel)
def ragner_hit(feinde, spiel):
    feinde = spiel.feinde
    spiel.einstellungen.feind_richtung = 1
    spiel.ragner.rect.midbottom = spiel.fenster.get_rect().midbottom
    spiel.ragner.x = float(spiel.ragner.rect.x)
    spiel.ragner.bewegen_links = False
    spiel.ragner.bewegen_rechts = False
    spiel.kugeln.empty()
    feinde.empty()
    feinde_erstellen(feinde, spiel)
    if spiel.statistiken.ragner_noch > 0:
        spiel.statistiken.ragner_noch -= 1
    else:
        spiel.spiel_aktiv = False

def feinde_kugeln_collisons(feinde, kugeln, spiel):
    feinde = spiel.feinde
    kugeln = spiel.kugeln
    statistiken = spiel.statistiken
    collision = pygame.sprite.groupcollide(feinde, kugeln, True, True)
    for getroffene_feind in collision.values():
        statistiken.score += spiel.einstellungen.feind_punkte * len(getroffene_feind)
        statistiken.high_score = max(statistiken.high_score, statistiken.score)
    if not feinde:
        kugeln.empty()
        spiel.einstellungen.geschwindigkeit_erhoehen()
        spiel.statistiken.level += 1
        spiel.einstellungen.feind_richtung = 1
        feinde_erstellen(feinde, spiel)

def objekte_aktualisieren(ragner, kugeln, feinde, spiel):
    kugeln_erschaffen(feinde, kugeln, spiel)
    feinde_aktualisiern(feinde, spiel)    
    feinde.update()
    ragner.update()

def spiel_button_prüfen(spiel, mouse_pos):
    if not spiel.spiel_aktiv and spiel.button.rect.collidepoint(mouse_pos):
        spiel_beginnen(spiel)

def spiel_beginnen(spiel):
    statistiken = spiel.statistiken
    einstellungen = spiel.einstellungen
    einstellungen.dynamische_einstellungen()    
    ragner_hit(spiel.feinde, spiel)
    spiel.spiel_aktiv = True

    
def fenster_aktualisieren(ragner, kugeln, feinde, spiel):
    """um Fenster abzubilden und zu aktualisieren"""
    fenster = spiel.fenster   
    feinde = spiel.feinde 
    einstellungen = spiel.einstellungen
    fenster.fill(einstellungen.bg_farbe)
    ragner = spiel.ragner
    kugeln = spiel.kugeln
    einstellungen = spiel.einstellungen
    uhr = spiel.uhr
    ragner.blitme()
    for kugel in kugeln:
        kugel.kugel_zeichnen()
    for feind in feinde:
        feind.feind_zeichnen()
    if not spiel.spiel_aktiv:    
        spiel.button.button_zeichnen()
    spiel.punktetafel.show_score()
    pygame.display.flip()
    uhr.tick(einstellungen.fps)

