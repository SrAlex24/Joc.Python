# combat.py
import random
import time

# Aquesta classe representa un monstre o enemic contra qui lluitem
class Enemic:
    def __init__(self, tipus, vida, atac_min, atac_max, defensa, rapidesa=1, desc=""):
        self.tipus = tipus
        self.vida = vida
        self.atac_min = atac_min
        self.atac_max = atac_max
        self.defensa = defensa
        self.rapidesa = rapidesa  # Nombre de torns que pot atacar l'enemic en una ronda
        self.descripcio = desc

    # Calcula de forma aleatòria el dany que farà l'enemic
    def atacar(self):
        return random.randint(self.atac_min, self.atac_max)

# Aquesta classe gestiona tot l'enfrontament entre el jugador i l'enemic
class Combat:
    def __init__(self, jugador):
        self.jugador = jugador
        self.enemic = self.generar_enemic() # Genera un enemic aleatori en començar
        self.fugit = False

    # Escull un enemic a l'atzar basat en unes probabilitats establertes
    def generar_enemic(self):
        # Llista d'enemics: (Nom, Vida, Atac_Min, Atac_Max, Defensa, Rapidesa, Descripció)
        enemics = [
            ("Rata Gegant", 35, 5, 9, 1, 1, "Una bestiola fastigosa amb ulls vermells brillants!"),
            ("Bandoler Fosc", 80, 14, 22, 4, 1, "Porta un punyal esmolat i t'amenaça per robar-te l'or. És un rival molt dur!"),
            ("Llop Feroç", 45, 9, 15, 2, 2, "Sents el seu udol abans de veure'l. És extremadament ràpid i ataca 2 cops!"),
            ("Golem Corromput", 150, 22, 35, 12, 1, "Una muntanya de pedra viva controlada per les ombres. TREMOLA EL TERRA!")
        ]
        
        # Probabilitat de que surti cada monstre: 35%, 35%, 25%, 5% (Golem)
        probabilitats = [0.35, 0.35, 0.25, 0.05] 
        eleccio = random.choices(enemics, weights=probabilitats, k=1)[0]
        return Enemic(*eleccio)

    # Inicia el bucle principal de la batalla
    def iniciar_combat(self):
        print("\n" + "!"*50)
        print(f"ATENCIÓ! {self.enemic.descripcio}")
        print(f"Un/a {self.enemic.tipus} salvatge t'acaba d'interceptar! (HP: {self.enemic.vida})")
        print("!"*50)
        time.sleep(0.3)
        
        # Mentre tant el jugador com l'enemic estiguin vius
        while self.enemic.vida > 0 and self.jugador.salut > 0:
            self.torn_jugador() # Torn del jugador
            if self.fugit:
                break
            if self.enemic.vida <= 0:
                self.guanyar_combat() # Si el matem, guanyem i s'acaba
                break
            self.torn_enemic() # Si segueix viu, ataca l'enemic
            if self.jugador.salut <= 0:
                print("\n Taus de genolls a terra. La foscor t'envolta mentre el món s'esvaeix...")
                break

    # Lògica pel torn del jugador
    def torn_jugador(self):
        print("\n" + "-"*30)
        print(f"Tu: {self.jugador.salut}/{self.jugador.max_salut} HP  |  {self.enemic.tipus}: {self.enemic.vida} HP")
        print("Què vols fer pare? ")
        print("  [1] Atacar")
        print("  [2] Fugir covardament")
        
        accio = input("\nTria acció (1/2): ")
        if accio == "1":
            # Calculem el dany que li farem
            dany_brut = random.randint(*self.jugador.atac)
            dany = dany_brut - self.enemic.defensa
            dany = max(dany, 0) # No podem fer "dany negatiu" i curar-lo
            self.enemic.vida -= dany # Li restem la vida a l'enemic
            print(f"\nEscomets al {self.enemic.tipus} amb totes les teves forces!")
            time.sleep(0.3)
            if dany == 0:
                print("CLINK! El cop rebota contra l'armadura del monstre sense fer-li cap esgarrapada!")
            else:
                print(f"Has perforat la seva defensa fent {dany} punts de dany crític!")
                
        elif accio == "2":
            # Si intentem fugir, tenim un 50% d'encertar
            print("\nFas mitja volta i intentes sortir corrent...")
            time.sleep(0.3)
            if random.random() < 0.5:
                print("Uf! Te n'has sortit de miracle i perds de vista el monstre.")
                self.fugit = True  # Finalitza combat fugint i sortim vius sense recompensa
            else:
                print("Ensopegues amb una arrel! El monstre et talla el pas. Has perdut el torn!")
        else:
            # Per si l'usuari tecleja alguna cosa rara
            print("Fas un gest estrany. El monstre et mira confós i aprofita la teva distracció.")

        time.sleep(0.3)

    # Lògica pel torn de l'enemic
    def torn_enemic(self):
        for _ in range(self.enemic.rapidesa):
            # Comprova abans d'atacar que cap dels dos estigui mort
            if self.enemic.vida <= 0 or self.jugador.salut <= 0:
                break
            print(f"\nEl {self.enemic.tipus} es prepara per atacar...")
            time.sleep(0.3)
            # L'enemic ara sempre encerta l'atac per fer-te mal de forma assegurada
            dany_brut = self.enemic.atacar()
            dany = dany_brut - self.jugador.defensa
            dany = max(dany, 0)
            self.jugador.salut -= dany
            if dany == 0:
                print("Et protegeixes hàbilment i esmorteeses el cop completament!")
            else:
                print(f"AARGH! {self.enemic.tipus} et mossega i et fa {dany} punts de dany!")
            time.sleep(0.3)

    # El que passa quan acabem amb el monstre
    def guanyar_combat(self):
        print("\n" + "="*40)
        # Recompenses per monstres normals
        if self.enemic.tipus != "Golem Corromput" and self.enemic.vida <= 0:
            premi = random.randint(8, 20)
            self.jugador.monedes += premi
            print(f"Has derrotat victoriosament el {self.enemic.tipus}!")
            print(f"Regirant el seu cos o amagatall, has trobat {premi} monedes d'or brillants.")
        # Missatge especial pel cap final (El Golem)
        elif self.enemic.tipus == "Golem Corromput":
            print("CRAC! EL GOLEM CAU FENT TREMOLAR EL SÒL.")
            print("Has derrotat la bèstia colossal! Ets el salvador que les llegendes anunciaven!")
        print("="*40)