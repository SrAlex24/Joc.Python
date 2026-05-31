# personatge.py
from inventari import Inventari

# Classe principal per crear i gestionar l'heroi (Jugador)
class Personatge:
    def __init__(self, nom, classe):
        self.nom = nom
        self.classe = classe.capitalize()
        self.monedes = 0  # Monedes inicials per defecte (comença pobre)
        self.inventari = Inventari() # Es crea un inventari per al personatge
        self.inventari.afegir_item("Poció petita") # Item inicial

        # Assignació d'estadístiques i lore segons la classe triada pel jugador
        if self.classe.lower() == "guerrer":
            self.max_salut = 120
            self.atac = (10, 15) # Dany mínim i màxim
            self.defensa = 8
            self.lore = "Has nascut per la batalla. Amb la teva armadura resistent, no temeràs cap cop."
        elif self.classe.lower() == "lladre":
            self.max_salut = 80
            self.atac = (12, 22)  # Una mica ajustat per ser més ràpid i perillós
            self.defensa = 5
            self.lore = "Vius entre les ombres. Confies en la teva agilitat i astúcia per sobreviure."
        elif self.classe.lower() == "mag":
            self.max_salut = 60
            self.atac = (15, 25)
            self.defensa = 3
            self.lore = "Un estudiós de les arts arcanes. El teu coneixement és gran, però el teu cos és fràgil."
        elif self.classe.lower() == "aventurer":
            self.max_salut = 100
            self.atac = (10, 20)
            self.defensa = 6
            self.lore = "Versàtil i llest. Cerca fortuna arreu on va, una mica de tot i molt de no res."
        else:
            raise ValueError("Classe no vàlida. Tria: Guerrer, Lladre, Mag, Aventurer")

        self.salut = self.max_salut # La salut inicial és la salut màxima

    # Funció per mostrar totes les dades del personatge per pantalla
    def mostrar_estat(self):
        print("\n" + "="*40)
        print(f"FITXA DE L'HEROI: {self.nom} (Nivell 1)")
        print(f"Professió: {self.classe}")
        print(f"Història: {self.lore}")
        print("-" * 40)
        print(f"Salut:   {self.salut}/{self.max_salut} HP")
        print(f"Atac:    {self.atac[0]} - {self.atac[1]}")
        print(f"Defensa: {self.defensa}")
        print(f"Monedes: {self.monedes}")
        print("="*40)

    # Mètode de drecera per utilitzar un objecte de l'inventari
    def usar_pocio(self, nom_pocio):
        self.inventari.usar_item(nom_pocio, self)

    # Mètode de drecera per afegir coses a l'inventari
    def afegir_inventari(self, item):
        self.inventari.afegir_item(item)