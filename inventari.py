# inventari.py

# Aquesta classe gestiona la motxilla o inventari del personatge
class Inventari:
    def __init__(self):
        # Llista on guardarem els noms dels objectes que té el jugador
        self.items = []

    # Afegeix un nou objecte a la llista d'items
    def afegir_item(self, item):
        self.items.append(item)
        print(f"[Has afegit '{item}' a la teva motxilla]")

    # Mostra per pantalla tot el que tenim guardat
    def mostrar_items(self):
        if self.items:
            print("\nEl teu Inventari:")
            # Recorrem la llista d'objectes i els numerem amb i
            for i, item in enumerate(self.items, 1):
                # Determina quina icona mostrar segons el nom de l'objecte
                icon = (
                        "[Poció]" if "Poció" in item or "poció" in item else
                        "[Herba]" if "Herba" in item else
                        "[Clau]" if "Clau" in item else
                        "[Objecte]"
                        )
                print(f"  [{i}]. {icon} {item}")
        else:
            # Missatge si la llista està buida
            print("\nL'inventari està completament buit... Només hi ha pols.")
        print("-" * 40)

    # Utilitza un objecte i aplica els seus efectes sobre el personatge
    def usar_item(self, item, personatge):
        # Fem una comparació ignorant majúscules i minúscules per evitar errors
        item_nom = item.lower()
        if item in self.items:
            curacio = 0
            # Depenent de l'objecte curem diferent quantitat de vida
            if "herba curativa" in item_nom:
                curacio = 15
                print(f"\nMastegues l'Herba curativa... Té un gust amarg però sents com et retorna l'energia!")
            elif "poció petita" in item_nom:
                curacio = 25
                print(f"\nBeus la Poció petita ràpidament. Una sensació de calor t'envaeix.")
            elif "poció mitjana" in item_nom:
                curacio = 40
                print(f"\nT'empases la Poció mitjana. Les teves ferides es tanquen gairebé a l'instant.")
            else:
                # Si no és una poció o herba, no es pot fer servir
                print(f"\n[!] Hmm... Aquest objecte ('{item}') no sembla que es pugui utilitzar ara mateix.")
                return

            # Augmentem la vida del personatge (sense superar el màxim permès)
            personatge.salut = min(personatge.salut + curacio, personatge.max_salut)
            # Eliminem l'objecte de la llista un cop gastat
            self.items.remove(item)
            print(f"{personatge.nom} recupera {curacio} punts de salut! (Ara tens {personatge.salut}/{personatge.max_salut} HP)")
        else:
            print("\n[!] Remenes a l'inventari, però no trobes aquest objecte. Potser t'has confós de nom.")
