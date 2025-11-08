from datetime import datetime

class Document:
    def __init__(self, titre, annee):
        self.titre = titre
        self.annee = annee

    def afficher(self):
        print(f"{self.titre} ({self.annee})")

    def est_recent(self):
        """Retourne True si le document a moins de 5 ans."""
        return datetime.now().year - self.annee <= 5

class Livre(Document):
    def __init__(self, titre, annee, auteur):
        super().__init__(titre, annee)
        self.auteur = auteur

    def afficher(self):
        print(f"Livre: {self.titre} par {self.auteur} ({self.annee})")

class Magazine(Document):
    def __init__(self, titre, annee, numero):
        super().__init__(titre, annee)
        self.numero = numero

    def afficher(self):
        print(f"Magazine: {self.titre} No. {self.numero} ({self.annee})")

class Bibliotheque:
    def __init__(self):
        self.documents = []

    def ajouter_document(self, doc):
        self.documents.append(doc)

    def afficher_tous(self):
        for doc in self.documents:
            doc.afficher()

    def rechercher(self, titre):
        return [doc for doc in self.documents if titre.lower() in doc.titre.lower()]

if __name__ == "__main__":
    biblio = Bibliotheque()

    livre1 = Livre("1984", 1949, "George Orwell")
    mag1 = Magazine("Science & Vie", 2023, 456)
    livre2 = Livre("Le Petit Prince", 1943, "Antoine de Saint-Exupery")

    biblio.ajouter_document(livre1)
    biblio.ajouter_document(mag1)
    biblio.ajouter_document(livre2)

    print("Affichage de tous les documents :")
    biblio.afficher_tous()

    print("\nDocuments recents :")
    for doc in biblio.documents:
        if doc.est_recent():
            doc.afficher()

    print("\nRecherche du mot 'Prince' :")
    for doc in biblio.rechercher("Prince"):
        doc.afficher()
