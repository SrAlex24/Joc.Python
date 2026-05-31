# joc.py
import random
import time
import glob
from personatge import Personatge
from combat import Combat
from objectius import Objectius
from finals import Finals

# Neteja la pantalla afegint salts de línia
def netejar_pantalla():
    print("\n" * 4)

# Mostra la història inicial del joc
def introduccio_historia():
    netejar_pantalla()
    print("=" * 70)
    print("                      L'ÚLTIM AVENTURER                      ")
    print("=" * 70)
    print("\n*Sents el cruixit de les fulles sota les teves botes i el vent gèlid acarona la teva cara.*")
    time.sleep(0.3)
    print("Fa moltes llunes, a les profunditats del [Bosc de l'Oblit], s'hi amagaven forces pures i tranquil·les.")
    time.sleep(0.3)
    print("Tanmateix, la foscor ha emergit. Un Golem Corromput ha pres les runes màgiques que mantenien l'equilibri.")
    time.sleep(0.3)
    print("Ara, bestioles mutants i criatures de la nit assetgen els nostres pobles.")
    time.sleep(0.3)
    print("\nEts la feble espurna d'esperança que ens queda. Aixeca't, Aventurer.")
    print("Quina decisió prendràs davant dels teus majors reptes?\n")

# Funció per crear un nou personatge a l'inici
def crear_jugador():
    introduccio_historia()
    print("— Així que has decidit acceptar el destí... Com t'han anomenat els teus pares, heroi?")
    nom = input("Escriu el teu nom: ")
    print(f"\n— Ah, {nom}... I quin seria el teu llegat o professió per abatre aquesta amenaça?")
    print("  [Guerrer]   - 120 HP | Alta armadura   | Dany constant i pesant")
    print("  [Lladre]    - 80 HP  | Armor regular   | Dany lleuger i crític")
    print("  [Mag]       - 60 HP  | Armor paper     | Danys de foc brutals")
    print("  [Aventurer] - 100 HP | Equilibrat      | Versàtil en tots camps")

    classes_disponibles = ["guerrer", "lladre", "mag", "aventurer"]
    classe = ""
    # Bucle fins que l'usuari triï una classe vàlida
    while classe.lower() not in classes_disponibles:
        classe = input("\nTria acuradament la teva classe (Guerrer, Lladre, Mag, Aventurer): ").lower()
        if classe not in classes_disponibles:
            print("— No reconec aquesta dita professió. Intenta-ho de nou, fill.")
            
    return Personatge(nom.capitalize(), classe)

# Guarda les dades del jugador i les missions en un fitxer .txt
def guardar_partida(jugador, objectius):
    nom_partida = input("\nIntrodueix un nom per guardar aquesta partida (ex: meva_partida): ").strip()
    if not nom_partida:
        nom_partida = jugador.nom.lower()
        
    nom_arxiu = f"guardat_{nom_partida}.txt"
    
    # Utilitzem el mode "w" per sobreescriure aquest arxiu concret
    with open(nom_arxiu, "w", encoding="utf-8") as f:
        # Guardem les estadístiques bàsiques
        f.write("Personatge:\n")
        f.write(f"Nom: {jugador.nom}\n")
        f.write(f"Jugador: {jugador.classe}\n")
        f.write(f"Salut: {jugador.salut}\n")
        f.write(f"Salut maxima: {jugador.max_salut}\n")
        f.write(f"Or: {jugador.monedes}\n")
        
        # Guardem l'inventari unint els objectes amb comes
        items_str = ",".join(jugador.inventari.items)
        f.write(f"Inventari: {items_str}\n\n")
        
        # Guardem el progrés de cada missió
        f.write("Missions:\n")
        for nom, info in objectius.missions.items():
            estat = "Completa" if info['completat'] else "Incompleta"
            f.write(f"{nom} | {info['progres']}/{info['objectiu']} | {estat}\n")
            
    print(f"\n[PARTIDA GUARDADA AMB ÈXIT COM A '{nom_partida}'!]")

# Carrega les dades d'un fitxer .txt si existeix
def carregar_partida():
    # Busquem totes les partides guardades
    partides = glob.glob("guardat_*.txt")
    if not partides:
        return None, None
        
    print("\nPartides disponibles:")
    for i, p in enumerate(partides, 1):
        nom_net = p.replace("guardat_", "").replace(".txt", "")
        print(f"  [{i}] - {nom_net}")
        
    triat = input("\nEscriu el número de la partida que vols carregar (o '0' per cancel·lar): ").strip()
    
    if triat.isdigit() and 1 <= int(triat) <= len(partides):
        nom_arxiu = partides[int(triat) - 1]
        try:
            # Mode "r" per llegir el fitxer
            with open(nom_arxiu, "r", encoding="utf-8") as f:
                # Eliminem línies buides per no tenir errors de desquadre
                linies = [linia.strip() for linia in f if linia.strip()]
                if not linies:
                    return None, None
                
                # Detectem si és el nou format (comença per "Personatge:") o el vell
                if linies[0] == "Personatge:":
                    nom = linies[1].replace("Nom: ", "")
                    classe = linies[2].replace("Jugador: ", "")
                    jugador = Personatge(nom, classe)
                    jugador.salut = int(linies[3].replace("Salut: ", ""))
                    jugador.max_salut = int(linies[4].replace("Salut maxima: ", ""))
                    jugador.monedes = int(linies[5].replace("Or: ", ""))
                    
                    inv_str = linies[6].replace("Inventari: ", "")
                    jugador.inventari.items = []
                    if inv_str:
                        jugador.inventari.items = inv_str.split(",")
                        
                    objectius = Objectius(jugador)
                    
                    # Les missions comencen a la línia 8 (índex 8 de la llista de línies no buides)
                    for i in range(8, len(linies)):
                        parts = linies[i].split(" | ")
                        if len(parts) == 3:
                            nom_missio = parts[0]
                            # parts[1] és "X/Y", agafem l'X
                            progres = int(parts[1].split("/")[0])
                            completat = (parts[2] == "Completa")
                            
                            if nom_missio in objectius.missions:
                                objectius.missions[nom_missio]["progres"] = progres
                                objectius.missions[nom_missio]["completat"] = completat
                else:
                    # Carregar fitxer vell per retrocompatibilitat
                    nom = linies[0].replace("Nom: ", "")
                    classe = linies[1].replace("Jugador: ", "")
                    jugador = Personatge(nom, classe)
                    jugador.salut = int(linies[2].replace("Salut: ", ""))
                    jugador.max_salut = int(linies[3].replace("Salut maxima: ", ""))
                    jugador.monedes = int(linies[4].replace("Or: ", ""))
                    
                    jugador.inventari.items = []
                    if linies[5]:
                        jugador.inventari.items = linies[5].split(",")
                        
                    objectius = Objectius(jugador)
                    for i in range(6, len(linies)):
                        parts = linies[i].split("|")
                        if len(parts) >= 3:
                            nom_missio = parts[0]
                            progres = int(parts[1])
                            completat = (parts[2] == "True") 
                            if nom_missio in objectius.missions:
                                objectius.missions[nom_missio]["progres"] = progres
                                objectius.missions[nom_missio]["completat"] = completat
                
                return jugador, objectius
        except FileNotFoundError:
            return None, None
    return None, None

# Mostra el menú de comandes disponibles
def mostrar_ajuda():
    print("\n" + "="*30)
    print("MAPA DE COMANDES DE CAMÍ:")
    print("="*30)
    print(" [A] - Demanar Ajuda (Mostra aquest menú)")
    print(" [T] - Dades i Estat de l'Heroi")
    print(" [I] - Obre la teva motxilla (Inventari)")
    print(" [E] - Ficar-se al bosc i Explorar (Risc d'embolic!)")
    print(" [C] - Cerca un Enemic i ataca'l (Combat Directe)")
    print(" [O] - Revisar el compliment de les Missions (Objectius)")
    print(" [G] - Guardar la teva partida actual")
    print(" [S] - Surt i deixa descansar la teva llegenda")
    print("="*30 + "\n")

# Lògica d'exploració aleatòria
def explorar(jugador, objectius):
    print("\nT'endinses caminant cap a la foscor profunda i misteriosa...")
    time.sleep(0.3)
    # Escollim un esdeveniment a l'atzar amb les seves probabilitats
    event = random.choices(["objecte", "enemics", "res", "monedes"], weights=[0.25, 0.40, 0.20, 0.15], k=1)[0]
    
    if event == "objecte":
        objectes_possibles = ["Herba curativa aromàtica", "Poció petita lluminosa", "Poció mitjana tèbia", "Flor misteriosa de la cova"]
        trobat = random.choice(objectes_possibles)
        jugador.afegir_inventari(trobat)
        print(f"Brillant entre unes roques, descobreixes un[a] {trobat}!")
        
    elif event == "monedes":
        monedes_trobades = random.randint(5, 12)
        jugador.monedes += monedes_trobades
        print(f"Descobreixes uns vells ossos amb una bossa de cuir... hi ha {monedes_trobades} orquins!")
        objectius.actualitzar_progres("monedes")

    elif event == "enemics":
        # Inicia un combat si trobem un enemic
        combat = Combat(jugador)
        combat.iniciar_combat()
        objectius.actualitzar_progres("combat")
        if not combat.fugit and combat.enemic.vida <= 0:
            if combat.enemic.tipus == "Golem Corromput":
                objectius.actualitzar_progres("golem_derrotat")
            else:
                objectius.actualitzar_progres("enemics_derrotats")
                
    else:
        print("Només escoltes el xiuxiueig del fum, el vent et remou els cabells... Tristesa.")

# Gestiona l'inventari del jugador i l'ús de pocions
def gestio_inventari(jugador, objectius):
    jugador.inventari.mostrar_items()
    if jugador.inventari.items:
        resposta = input("\nVols destapar o mossegar cap d'aquests objectes arcans? (si/no): ").lower()
        if resposta in ["si", "s", "yes"]:
            print("Introdueix només el número (ex: 1) o el nom exacte: ")
            try:
                opcio = input("> ")
                # Comprovem si el jugador ha introduït un número per l'objecte
                if opcio.isdigit() and 1 <= int(opcio) <= len(jugador.inventari.items):
                    item = jugador.inventari.items[int(opcio) - 1]
                else:
                    item = opcio

                # Intenta utilitzar la poció escollida
                jugador.usar_pocio(item)
                if "herba" in item.lower() or "poció" in item.lower():
                    objectius.actualitzar_progres("herba_utilitzada")
            except Exception as e:
                print("Els teus dits rodolons deixen caure l'objecte, no hi entens res...")

# Opció per iniciar un combat manual directament
def combat_manual(jugador, objectius):
    print("\nTreus la teva arma i piques l'escut buscant atenció. SURTIU I LLUITEU!")
    time.sleep(0.3)
    combat = Combat(jugador)
    combat.iniciar_combat()
    objectius.actualitzar_progres("combat")
    # Comprovem si hem derrotat l'enemic
    if not combat.fugit and combat.enemic.vida <= 0:
        if combat.enemic.tipus == "Golem Corromput":
            objectius.actualitzar_progres("golem_derrotat")
        else:
            objectius.actualitzar_progres("enemics_derrotats")

# Bucle principal i inici del joc
def start_game():
    netejar_pantalla()
    # Preguntem si vol carregar una partida abans de crear el personatge
    carregar = input("Vols carregar una partida guardada? (si/no): ").lower()
    
    if carregar in ["si", "s", "yes"]:
        jugador, objectius = carregar_partida()
        if jugador:
            print(f"\nS'ha restaurat la llegenda de {jugador.nom} amb èxit!")
            finals = Finals(jugador, objectius)
        else:
            print("\nNo s'ha trobat cap arxiu de partida. Començarem de zero...")
            jugador = crear_jugador()
            objectius = Objectius(jugador)
            finals = Finals(jugador, objectius)
    else:
        # Crear un personatge nou
        jugador = crear_jugador()
        objectius = Objectius(jugador)
        finals = Finals(jugador, objectius)
    
    print("\n" + "=" * 50)
    print(f"QUE LA LLUM ET GUII, {jugador.nom.upper()}!")
    print("Escriu 'A' en qualsevol moment per veure el mapa de camins o tecles i no perdre't pas.")
    print("=" * 50)
    
    # Mentre el jugador continuï viu, demanem accions
    while jugador.salut > 0:
        comanda = input("\nQue decideixes, viatger? (A/T/I/E/C/O/G/S) > ").upper().strip()
        
        if comanda == "A":
            mostrar_ajuda()
        elif comanda == "T":
            jugador.mostrar_estat()
        elif comanda == "I":
            gestio_inventari(jugador, objectius)
        elif comanda == "E":
            explorar(jugador, objectius)
        elif comanda == "C":
            combat_manual(jugador, objectius)
        elif comanda == "O":
            objectius.mostrar_objectius()
        elif comanda == "G":
            # Guarda la partida manualment
            guardar_partida(jugador, objectius)
        elif comanda == "S":
            print("\nSortint del llibre d'històries...")
            # Preguntem si vol guardar en sortir
            guardar_sortint = input("Vols guardar abans de marxar? (si/no): ").lower()
            if guardar_sortint in ["si", "s", "yes"]:
                guardar_partida(jugador, objectius)
            finals.mostrar_final()
            break
        else:
            print("Fas un crit ofegat però la natura sembla no entendre les teves paraules buides... Escriu 'A'.")

        objectius.actualitzar_progres("monedes") # Revisem l'objectiu de diners

    # Si mor, mostrem el final
    if jugador.salut <= 0:
        finals.mostrar_final()

if __name__ == "__main__":
    start_game()