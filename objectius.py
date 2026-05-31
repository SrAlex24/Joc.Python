# objectius.py

# Aquesta classe gestiona les missions (objectius) que ha de complir l'heroi
class Objectius:
    def __init__(self, jugador):
        self.jugador = jugador
        # Diccionari amb totes les missions disponibles al joc
        self.missions = {
            "Caçador Novell": {
                "descripcio": "Soca de bèsties. Matar 3 enemics ens acompanyarà a un camí de pau.", 
                "progres": 0, "objectiu": 3, "completat": False, 
                "recompensa": {"monedes": 10, "objecte": None, "missatge": "MISSIVA COMPLETADA: Has demostrat ser un valent caçador. La gent del poble ho agraeix."}
            },
            "Guerrer de Pedra": {
                "descripcio": "Acaba amb the terrificant Golem Corromput que infesta la Cova.", 
                "progres": 0, "objectiu": 1, "completat": False, 
                "recompensa": {"monedes": 50, "objecte": "Medalla Llegenda", "missatge": "MISSIVA ÈPICA COMPLETADA: Ets l'Heroi Llegendari! Mites escriuran cançons sobre tu!"}
            },
            "Herbolari del Bosc": {
                "descripcio": "La saviesa del riu. Troba i consumeix 3 herbes/pocions per calmar el teu dolor.", 
                "progres": 0, "objectiu": 3, "completat": False, 
                "recompensa": {"monedes": 5, "objecte": "Herba Curativa Pura", "missatge": "MISSIVA COMPLETADA: La natura t'escolta. T'has guanyat el respecte d'aquells que estimen la flora."}
            },
            "Comerciant i Avar": {
                "descripcio": "Acumula un tresor amagat de 150 monedes d'or.", 
                "progres": 0, "objectiu": 150, "completat": False, 
                "recompensa": {"monedes": 50, "objecte": None, "missatge": "MISSIVA COMPLETADA: Ja tens suficients riqueses per comprar un castell. Però... mai n'hi ha prou!"}
            },
            "Supervivent Llop Solitari": {
                "descripcio": "Forja de foc. Participa en 10 combats i no caiguis vençut.", 
                "progres": 0, "objectiu": 10, "completat": False, 
                "recompensa": {"monedes": 15, "objecte": "Poció Mitjana", "missatge": "MISSIVA COMPLETADA: El teu cos és ple de cicatrius, però el cor continua bategant. Increïble."}
            }
        }

    # Funció que comprova i actualitza el progrés de les missions segons el que faci el jugador
    def actualitzar_progres(self, tipus_event):
        # Incrementa el progres segons l'acció del jugador
        if tipus_event == "enemics_derrotats":
            self.missions["Caçador Novell"]["progres"] += 1
            self.missions["Supervivent Llop Solitari"]["progres"] += 1
        elif tipus_event == "golem_derrotat":
            self.missions["Guerrer de Pedra"]["progres"] = 1
        elif tipus_event == "herba_utilitzada":
            self.missions["Herbolari del Bosc"]["progres"] += 1
        elif tipus_event == "monedes":
            self.missions["Comerciant i Avar"]["progres"] = self.jugador.monedes
        elif tipus_event == "combat":
            self.missions["Supervivent Llop Solitari"]["progres"] += 1

        # Comprova si les missions s'han completat i aplica les recompenses si és així
        for nom, info in self.missions.items():
            if not info["completat"] and info["progres"] >= info["objectiu"]:
                info["progres"] = info["objectiu"]  # topat visualment perquè no passi del 100%
                info["completat"] = True
                print("\n" + "="*50)
                print(f"\n NOVA FITESA ASSOLIDA: {nom.upper()}!")
                
                recompensa = info.get("recompensa", {})
                
                # Mostra el missatge narratiu de la recompensa
                if recompensa.get("missatge"):
                    print(f"\n {recompensa['missatge']}")

                # Dona l'objecte al personatge si la missió en té un
                if recompensa.get("objecte"):
                    self.jugador.afegir_inventari(recompensa["objecte"])
                    print(f"\n Has obtingut un objecte sagrat: {recompensa['objecte']}")

                # Dona monedes al personatge si la missió en dona
                if recompensa.get("monedes"):
                    self.jugador.monedes += recompensa["monedes"]
                    print(f"\n T'han ofert {recompensa['monedes']} monedes màgiques del gremi com a obsequi.")
                
                print("="*50)

    # Mostra l'estat actual de totes les missions (completes i incompletes)
    def mostrar_objectius(self):
        print("\n PERGAMÍ DE MISSIONS DEL REY:")
        print("-" * 50)
        for nom, info in self.missions.items():
            # Si està completada mostra "COMPLETAT", si no mostra els punts (ex: 1/3)
            estat = "COMPLETAT" if info["completat"] else f"{info['progres']}/{info['objectiu']}"
            print(f" {nom} [{estat}]")
            print(f"   ↳ {info['descripcio']}")
        print("-" * 50)