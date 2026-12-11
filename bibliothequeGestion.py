class Livre:
    def __init__(self,titre,auteur):
        self.titre =titre
        self.auteur= auteur
    def __repr__(self):
        return f"livre: {self.titre}, ecrit par{self.auteur}"


livre1 = Livre ("Python pour les débutant","Alice")
livre2 = Livre ("Apprendre Python ","Bob")
livre3 = Livre ("La programmation orienté objet", "Claire")
livre4 = Livre ("Python,niveau expert","Xavier")
livre5= Livre ("Application Python","Virginie")


# creer la bibliotheque
bibliotheque = [livre1,livre2,livre3,]
