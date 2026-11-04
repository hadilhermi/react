
class Employe:
    def __init__(self, nom, salaire_base):
        self.nom = nom
        self.salaire_base = salaire_base

    def afficher_infos(self):
        print("Nom :", self.nom)
        print("Salaire de base :", self.salaire_base)


class EmployeCadre(Employe):
    def __init__(self, nom, salaire_base, prime_responsabilite):
        super().__init__(nom, salaire_base)
        self.prime_responsabilite = prime_responsabilite

    def afficher_infos(self):
        super().afficher_infos()
        print("Prime de responsabilité :", self.prime_responsabilite)


class EmployeCommercial(Employe):
    def __init__(self, nom, salaire_base, commission):
        super().__init__(nom, salaire_base)
        self.commission = commission

    def calculer_salaire_total(self):
        return self.salaire_base + self.commission


employe = Employe("Ahmed", 2000)

cadre = EmployeCadre("Amine", 5000, 1500)

commercial = EmployeCommercial("Sara", 3000, 800)


print("----- Employé -----")
employe.afficher_infos()

print("\n----- Employé Cadre -----")
cadre.afficher_infos()

print("\n----- Employé Commercial -----")
commercial.afficher_infos()
print("Salaire total :", commercial.calculer_salaire_total())


print("\n----- Vérification -----")

print(isinstance(cadre, EmployeCadre)) 
print(isinstance(cadre, Employe))

print(issubclass(EmployeCadre, Employe))
