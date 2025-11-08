class Employe:
    def __init__(self, nom, salaire_base):
        self.nom = nom
        self.salaire_base = salaire_base

    def salaire_total(self):
        """Retourne le salaire total de l'employé."""
        return self.salaire_base

    def __str__(self):
        return f"{self.nom} gagne {self.salaire_total()} dh"

class Manager(Employe):
    def __init__(self, nom, salaire_base, prime):
        super().__init__(nom, salaire_base)
        self.prime = prime

    def salaire_total(self):
        """Salaire total = salaire de base + prime."""
        return self.salaire_base + self.prime

    def __str__(self):
        return f"{self.nom} gagne {self.salaire_total()} dh (Manager)"


class Developpeur(Employe):
    def __init__(self, nom, salaire_base, technologie):
        super().__init__(nom, salaire_base)
        self.technologie = technologie

    def salaire_total(self):
        """Salaire total = salaire de base + bonus selon la technologie."""
        bonus = 500 if self.technologie.lower() == 'python' else 300
        return self.salaire_base + bonus

    def __str__(self):
        return f"{self.nom} gagne {self.salaire_total()} dh (Dev: {self.technologie})"

if __name__ == '__main__':
    e = Employe("Alice", 2000)
    m = Manager("Bob", 2500, 800)
    d = Developpeur("Charlie", 2200, "Python")

    for personne in [e, m, d]:
        print(personne)
