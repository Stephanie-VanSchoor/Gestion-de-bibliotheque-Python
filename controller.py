
from model import Livre


class BibliothequeController:

    def __init__(self, model, view):
        self.model = model
        self.view = view

        # Connexion du signal du Model
        self.model.livres_modifies.connect(self.actualiser_vue)

        # Connexions des boutons
        self.view.bouton_ajouter.clicked.connect(self.ajouter_selection)
        self.view.bouton_emprunter.clicked.connect(self.emprunter_selection)
        self.view.bouton_retourner.clicked.connect(self.retourner_selection)
        self.view.bouton_supprimer.clicked.connect(self.supprimer_selection)
        self.view.bouton_modifier.clicked.connect(self.modifier_selection)

    def actualiser_vue(self):
        self.view.actualiser_liste(self.model.livres)

    def ajouter_selection(self):
        titre = self.view.champ_titre.text()
        auteur = self.view.champ_auteur.text()

        if titre.strip() == "" or auteur.strip() == "":
            self.view.message.setText(
                "Veuillez remplir le titre et le nom de l'auteur"
            )
            return

        if self.model.rechercher_livre(titre) is not None:
            self.view.message.setText("Ce livre existe déjà")
            return

        nouveau_livre = Livre(titre, auteur)
        self.model.ajouter_livres(nouveau_livre)

        self.view.message.setText("Livre ajouté avec succès")

        self.view.champ_titre.clear()
        self.view.champ_auteur.clear()

    def emprunter_selection(self):
        selection = self.view.tableau.currentRow()

        if selection == -1:
            self.view.message.setText("Veuillez sélectionner un livre")
            return

        livre = self.model.livres[selection]

        if livre.disponible:
            self.model.emprunter_livre(livre.titre)
            self.view.message.setText("Livre emprunté avec succès")
        else:
            self.view.message.setText("Ce livre est déjà emprunté")

        self.view.actualiser_liste(self.model.livres)

    def retourner_selection(self):
        selection = self.view.tableau.currentRow()

        if selection == -1:
            self.view.message.setText("Veuillez sélectionner un livre")
            return

        livre = self.model.livres[selection]

        if not livre.disponible:
            self.model.retourner_livre(livre.titre)
            self.view.message.setText("Livre retourné avec succès")
        else:
            self.view.message.setText("Ce livre est déjà disponible")

        self.view.actualiser_liste(self.model.livres)

    def supprimer_selection(self):
        selection = self.view.tableau.currentRow()

        if selection == -1:
            self.view.message.setText("Veuillez sélectionner un livre")
            return

        livre = self.model.livres[selection]
        self.model.supprimer_livre(livre.titre)

        self.view.message.setText("Livre supprimé avec succès")
        self.view.actualiser_liste(self.model.livres)

    def modifier_selection(self):
        selection = self.view.tableau.currentRow()

        if selection == -1:
            self.view.message.setText("Veuillez sélectionner un livre")
            return

        livre = self.model.livres[selection]

        nouveau_titre = self.view.champ_titre.text()
        nouvel_auteur = self.view.champ_auteur.text()

        if nouveau_titre.strip() == "" or nouvel_auteur.strip() == "":
            self.view.message.setText("Veuillez remplir les deux champs")
            return

        resultat = self.model.modifier_livre(
            livre.titre,
            nouveau_titre,
            nouvel_auteur
        )

        if resultat:
            self.view.message.setText("Livre modifié avec succès")
            self.view.actualiser_liste(self.model.livres)
            self.view.champ_titre.clear()
            self.view.champ_auteur.clear()
        else:
            self.view.message.setText("Livre introuvable")
