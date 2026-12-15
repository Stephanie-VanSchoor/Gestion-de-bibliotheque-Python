
import sqlite3
from model import Livre


class BibliothequeRepository:

    def __init__(self, chemin="bibliotheque.db"):
        self.connexion = sqlite3.connect(chemin)

    def creer_table(self):
        self.connexion.execute("""
            CREATE TABLE IF NOT EXISTS livres (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titre TEXT NOT NULL,
                auteur TEXT NOT NULL,
                disponible INTEGER NOT NULL
            )
        """)
        self.connexion.commit()

    def ajouter(self, livre):
        self.connexion.execute(
            """
            INSERT INTO livres (titre, auteur, disponible)
            VALUES (?, ?, ?)
            """,
            (livre.titre, livre.auteur, int(livre.disponible))
        )
        self.connexion.commit()

    def obtenir_tous(self):
        curseur = self.connexion.execute(
            "SELECT titre, auteur, disponible FROM livres"
        )

        lignes = curseur.fetchall()
        livres = []

        for titre, auteur, disponible in lignes:
            livre = Livre(titre, auteur)
            livre.disponible = bool(disponible)
            livres.append(livre)

        return livres

    def modifier(self, ancien_titre, nouveau_titre, nouvel_auteur):
        curseur = self.connexion.execute(
            """
            UPDATE livres
            SET titre = ?, auteur = ?
            WHERE titre = ?
            """,
            (nouveau_titre, nouvel_auteur, ancien_titre)
        )
        self.connexion.commit()
        return curseur.rowcount > 0

    def supprimer(self, titre):
        curseur = self.connexion.execute(
            "DELETE FROM livres WHERE titre = ?",
            (titre,)
        )
        self.connexion.commit()
        return curseur.rowcount > 0

    def modifier_disponibilite(self, titre, disponible):
        curseur = self.connexion.execute(
            """
            UPDATE livres
            SET disponible = ?
            WHERE titre = ?
            """,
            (int(disponible), titre)
        )
        self.connexion.commit()
        return curseur.rowcount > 0

    def fermer(self):
        self.connexion.close()
