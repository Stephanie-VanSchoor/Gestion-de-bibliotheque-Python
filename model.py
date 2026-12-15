
from PySide6.QtCore import QObject, Signal


class Livre:
    def __init__(self, titre, auteur):
        self.titre = titre
        self.auteur = auteur
        self.disponible = True

    def __repr__(self):
        return f"livre: {self.titre}, ecrit par {self.auteur}"


class Bibliotheque(QObject):
    livres_modifies = Signal()

    def __init__(self, repository):
        super().__init__()
        self.repository = repository
        self.livres = self.repository.obtenir_tous()

    def ajouter_livres(self, livre):
        self.repository.ajouter(livre)
        self.livres.append(livre)
        self.livres_modifies.emit()

    def modifier_livre(self, ancien_titre, nouveau_titre, nouvel_auteur):
        livre = self.rechercher_livre(ancien_titre)

        if livre is None:
            return False

        resultat = self.repository.modifier(
            ancien_titre, nouveau_titre, nouvel_auteur
        )

        if not resultat:
            return False

        livre.titre = nouveau_titre
        livre.auteur = nouvel_auteur
        self.livres_modifies.emit()
        return True

    def afficher_livres(self):
        for livre in self.livres:
            print(livre)
            print("Disponible :", livre.disponible)

    def rechercher_livre(self, titre):
        for livre in self.livres:
            if livre.titre.strip().lower() == titre.strip().lower():
                return livre
        return None

    def supprimer_livre(self, titre):
        livre = self.rechercher_livre(titre)

        if livre is None:
            return False

        resultat = self.repository.supprimer(titre)

        if not resultat:
            return False

        self.livres.remove(livre)
        self.livres_modifies.emit()
        return True

    def emprunter_livre(self, titre):
        livre = self.rechercher_livre(titre)

        if livre is None:
            print("Livre introuvable")
        elif livre.disponible:
            resultat = self.repository.modifier_disponibilite(titre, False)

            if resultat:
                livre.disponible = False
                self.livres_modifies.emit()
                print("Livre emprunté avec succès")
        else:
            print("Ce livre est déjà emprunté")

    def retourner_livre(self, titre):
        livre = self.rechercher_livre(titre)

        if livre is None:
            print("Livre introuvable")
        elif not livre.disponible:
            resultat = self.repository.modifier_disponibilite(titre, True)

            if resultat:
                livre.disponible = True
                self.livres_modifies.emit()
                print("Livre retourné avec succès")
        else:
            print("Ce livre est déjà disponible")
