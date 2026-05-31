# finals.py

import time

# Aquesta classe s'encarrega de decidir quin final de la història mostrar
# depenent del que hagi fet el jugador durant la partida.
class Finals:
    def __init__(self, jugador, objectius):
        self.jugador = jugador  # Necessitem saber com està l'heroi (vida, diners)
        self.objectius = objectius  # Necessitem saber quines missions ha complert

    # Comprova totes les condicions i imprimeix el final corresponent
    def mostrar_final(self):
        print("\n\n" + "*"*60)
        print("  Sents com el vent amaina. El teu viatge arriba a la fi.")
        print("*"*60)
        time.sleep(0.3)

        # Final 1 - Bó i Ric (Has matat el Golem i tens molts diners)
        if self.objectius.missions["Guerrer de Pedra"]["completat"] and self.jugador.monedes >= 150:
            print("\n FINAL 1 — L'HEROI DEL POBLE CORONAT")
            print("Després d’una lluita titànica, el Golem va caure derrotat sota la teva majestat.")
            print("Les runes del seu cos es desfan i el Bosc de l'Oblit recupera la llum que li havien pres.")
            print("I no només això: gràcies al teu botí (i seny inversor), has construït un orfenat per als més joves.")
            print("Els vilatans celebren el teu nom com a salvador i regent emèrit. Et cantaran per segles.")
            print("Pau, Riquesa, Glòria: ho has aconseguit tot.")
            print("\n  Gràcies per jugar!")
            return

        # Final 2 - Només Or (No has matat el Golem però ets molt ric)
        elif not self.objectius.missions["Guerrer de Pedra"]["completat"] and self.jugador.monedes >= 200:
            print("\n FINAL 2 — EL MERCADER DE LES OMBRES")
            print("No t'importava gaire el Golem ni la pau mundial. Vas entendre ràpid els negocis d'aquest món.")
            print("Has evitat la majoria de batalles i només t'has dedicat a la recopilació egoista.")
            print("Avui et retires al teu Palau de Vidre en una terra llunyana. Els monstres van destruir el poble...")
            print("Però bé, tu prens te a la teva luxosa terrassa, oi? L’aventura s’ha convertit en corporació.")
            print("\n  Gràcies per jugar! (Tot i ser un avar)")
            return

        # Final 3 - Supervivent (Has sobreviscut molt i usat herbes sense morir)
        elif self.objectius.missions["Supervivent Llop Solitari"]["completat"] and \
             self.objectius.missions["Herbolari del Bosc"]["completat"] and \
             self.jugador.salut > 0:
            print("\n FINAL 3 — EL SUPERVIVENT SOLITARI")
            print("No ets un heroi cantat en les tavernes, pudent ni ric... Però ets més viu que tots ells.")
            print("Has transitat els perills del bosc aprenent la màgia de les plantes i fugint de gesticulacions inútils.")
            print("Una tarda vas abraçar l'ombra d'un arbre mil·lenari i vas esdevenir part d'ell.")
            print("Ara vius lliure, tapat amb caputxa, entre les pinedes. Ningú t'empiparà mai més.")
            print("\n  Gràcies per jugar!")
            return

        # Final 4 - Game Over (T'han matat i la teva vida és 0 o inferior)
        elif self.jugador.salut <= 0:
            print("\n FINAL 4 — REQUIESCAT IN PACE")
            print("L'aventura... s’acaba. Ningú trobarà el teu cos. Vas subestimar els teus enemics i te'n vas adonar tard.")
            print("Potser algun dia un altre viatger trobarà la teva espasa rovellada al costat d'un esquelet i es preguntarà qui eres...")
            print("Però per ara, el teu nom s’esvaeix entre les runes brutes de la cova fosca.")
            print("\n  GAME OVER")
            return

        # Final 5 - Interromput de sobte (Si surts del joc prematurament per decisió pròpia)
        else:
            print("\n FINAL 5 — EL CAMÍ INACABAT")
            print("Abandones la campanya abans d'hora. Potser l'èpica no feia per tu i et vas espantar,")
            print("o simplement vas decidir instal·lar-te en una humil granja, penjant les armes definitivament.")
            print("Sempre hi haurà un heroi més valent demà... o potser demà no serà ahir...")
            print("\n  L'Aventura resta interrompuda.")
            return