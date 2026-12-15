
from PySide6.QtWidgets import (
    QWidget, QLabel, QPushButton,
    QLineEdit, QTableWidget, QTableWidgetItem
)


class BibliothequeView(QWidget):

    def __init__(self):
        super().__init__()

        # Fenêtre
        self.setObjectName("fenetre")
        self.setWindowTitle("Ma bibliothèque")
        self.resize(800, 550)

        # Champs de saisie
        self.champ_titre = QLineEdit(self)
        self.champ_titre.setObjectName("champ")
        self.champ_titre.setGeometry(550, 80, 220, 35)
        self.champ_titre.setPlaceholderText("Titre du livre")

        self.champ_auteur = QLineEdit(self)
        self.champ_auteur.setObjectName("champ")
        self.champ_auteur.setGeometry(550, 125, 220, 35)
        self.champ_auteur.setPlaceholderText("Nom de l'auteur")

        # Titre
        self.titre_fenetre = QLabel("MA BIBLIOTHÈQUE", self)
        self.titre_fenetre.setObjectName("titre")
        self.titre_fenetre.setGeometry(30, 20, 740, 40)

        # Message
        self.message = QLabel("", self)
        self.message.setObjectName("message")
        self.message.setGeometry(550, 200, 220, 100)
        self.message.setWordWrap(True)

        # Tableau
        self.tableau = QTableWidget(self)
        self.tableau.setObjectName("tableau")
        self.tableau.setGeometry(30, 80, 500, 300)

        self.tableau.setColumnCount(3)
        self.tableau.setHorizontalHeaderLabels([
            "Titre", "Auteur", "Disponibilité"
        ])

        self.tableau.setAlternatingRowColors(True)
        self.tableau.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )
        self.tableau.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )
        self.tableau.setSelectionMode(
            QTableWidget.SelectionMode.SingleSelection
        )
        self.tableau.horizontalHeader().setStretchLastSection(True)

        # Bouton emprunter
        self.bouton_emprunter = QPushButton("Emprunter le livre", self)
        self.bouton_emprunter.setObjectName("emprunter")
        self.bouton_emprunter.setGeometry(30, 400, 200, 40)

        # Bouton retourner
        self.bouton_retourner = QPushButton("Retourner le livre", self)
        self.bouton_retourner.setObjectName("retourner")
        self.bouton_retourner.setGeometry(250, 400, 200, 40)

        # Bouton ajouter
        self.bouton_ajouter = QPushButton("Ajouter un livre", self)
        self.bouton_ajouter.setObjectName("ajouter")
        self.bouton_ajouter.setGeometry(550, 350, 220, 40)

        # Bouton modifier
        self.bouton_modifier = QPushButton("Modifier le livre", self)
        self.bouton_modifier.setObjectName("modifier")
        self.bouton_modifier.setGeometry(550, 400, 220, 40)

        # Bouton supprimer
        self.bouton_supprimer = QPushButton("Supprimer le livre", self)
        self.bouton_supprimer.setObjectName("supprimer")
        self.bouton_supprimer.setGeometry(550, 450, 220, 40)

        # Style graphique
        self.setStyleSheet("""
            QWidget#fenetre {
                background-color: #EDF3EE;
                color: #26382D;
                font-family: Arial;
                font-size: 13px;
            }

            QLabel#titre {
                background-color: #315C45;
                color: white;
                font-size: 23px;
                font-weight: bold;
                padding-left: 15px;
                border-radius: 8px;
            }

            QLabel#message {
                color: #315C45;
                font-size: 13px;
                font-weight: bold;
            }

            QLineEdit#champ {
                background-color: white;
                border: 1px solid #B8CDBD;
                border-radius: 7px;
                padding: 7px;
                color: #26382D;
            }

            QLineEdit#champ:focus {
                border: 2px solid #477A5C;
            }

            QTableWidget#tableau {
                background-color: white;
                alternate-background-color: #F1F6F2;
                border: 1px solid #C9D8CD;
                border-radius: 8px;
                gridline-color: #E1EAE3;
                selection-background-color: #C5DDCB;
                selection-color: #26382D;
            }

            QHeaderView::section {
                background-color: #315C45;
                color: white;
                padding: 9px;
                border: none;
                font-weight: bold;
            }

            QPushButton {
                color: white;
                border: none;
                border-radius: 8px;
                font-weight: bold;
                padding: 8px;
            }

            QPushButton#ajouter { background-color: #39845A; }
            QPushButton#ajouter:hover { background-color: #286A45; }

            QPushButton#emprunter { background-color: #3979A5; }
            QPushButton#emprunter:hover { background-color: #286187; }

            QPushButton#retourner { background-color: #8062A5; }
            QPushButton#retourner:hover { background-color: #684A8C; }

            QPushButton#supprimer { background-color: #B94B4B; }
            QPushButton#supprimer:hover { background-color: #963838; }

            QPushButton#modifier { background-color: #607D8B; }
            QPushButton#modifier:hover { background-color: #455A64; }
        """)

    # Actualisation du tableau
    def actualiser_liste(self, livres):
        self.tableau.setRowCount(len(livres))

        for ligne, livre in enumerate(livres):
            status = "Disponible" if livre.disponible else "Emprunté"

            self.tableau.setItem(
                ligne, 0, QTableWidgetItem(livre.titre)
            )
            self.tableau.setItem(
                ligne, 1, QTableWidgetItem(livre.auteur)
            )
            self.tableau.setItem(
                ligne, 2, QTableWidgetItem(status)
            )
