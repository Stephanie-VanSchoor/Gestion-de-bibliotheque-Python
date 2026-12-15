
import sys
from PySide6.QtWidgets import QApplication

from model import Livre, Bibliotheque
from view import BibliothequeView
from controller import BibliothequeController
from repository import BibliothequeRepository


app = QApplication(sys.argv)

# 1. Création du Repository et de la table SQLite
repository = BibliothequeRepository()
repository.creer_table()

# 2. Création du modèle connecté au Repository
bibliotheque = Bibliotheque(repository)

# 3. Ajout des livres initiaux uniquement si la bibliothèque est vide
if not bibliotheque.livres:
    livres_initiaux = [
        Livre("Python pour les débutants", "Alice"),
        Livre("Apprendre Python", "Bob"),
        Livre("La programmation orientée objet", "Claire"),
        Livre("Python, niveau expert", "Xavier"),
        Livre("Application Python", "Virginie")
    ]

    for livre in livres_initiaux:
        bibliotheque.ajouter_livres(livre)

# 4. Création de la vue et du contrôleur
view = BibliothequeView()
controller = BibliothequeController(bibliotheque, view)

# 5. Affichage des livres
view.actualiser_liste(bibliotheque.livres)

# 6. Fermeture de la connexion à la fermeture de l'application
app.aboutToQuit.connect(repository.fermer)

view.show()

sys.exit(app.exec())

