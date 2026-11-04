
class Forme:
    def __init__(self, nom):
        self.nom = nom

    def afficher_infos(self):
        print("Nom de la forme :", self.nom)

    @staticmethod
    def est_aire_valide(aire):
        return aire > 0


class Rectangle(Forme):
    def __init__(self, largeur, hauteur):
        super().__init__("Rectangle")
        self.largeur = largeur
        self.hauteur = hauteur

    def calculer_aire(self):
        return self.largeur * self.hauteur

    def afficher_infos(self):
        super().afficher_infos()
        print("Largeur :", self.largeur)
        print("Hauteur :", self.hauteur)
        print("Aire :", self.calculer_aire())


class Cercle(Forme):
    def __init__(self, rayon):
        super().__init__("Cercle")
        self.rayon = rayon

    def calculer_aire(self):
        return 3.14159 * self.rayon ** 2

    def afficher_infos(self):
        super().afficher_infos()
        print("Rayon :", self.rayon)
        print("Aire :", self.calculer_aire())


rectangle = Rectangle(5, 4)
cercle = Cercle(3)


formes = [rectangle, cercle]


for forme in formes:
    print("\n--------------------")
    forme.afficher_infos()


print("\n----- Validation des aires -----")

for forme in formes:
    aire = forme.calculer_aire()

    if Forme.est_aire_valide(aire):
        print("Aire valide :", aire)
    else:
        print("Aire invalide :", aire)
