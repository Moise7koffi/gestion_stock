import json
import os

def demander_entier(question):
     nombre = None
     while nombre is None:
        try:
            nombre = int(input(question))
        except ValueError:
            print("Ce n'est pas un nombre, recommencez")
     return nombre

class Stock:

    def __init__(self):
        self.produits = {}

    def ajouter(self, nom, quantite):
        if nom in self.produits:
            self.produits[nom] += quantite
        else:
            self.produits[nom] = quantite

    def afficher(self):
        for nom, quantite in self.produits.items():
            print(f"{nom} -> {quantite}")

    def vendre(self, nom, quantite):
        if nom not in self.produits:
            print("Produit inconnu")
        elif self.produits[nom] < quantite:
            print("Stock insuffisant")
        else:
            self.produits[nom] -= quantite

    def alerter_stock_bas(self, seuil):
        for nom, quantite in self.produits.items():
            if quantite <= seuil:
                print("ATTENTION :", nom, "est presque épuisé !")

    def supprimer(self, nom):
        if nom not in self.produits:
            print("Produit inconnu")
        else:
            del self.produits[nom]

    def sauvegarder(self, chemin):
        with open(chemin, "w") as fichier:
            json.dump(self.produits, fichier)

    def charger(self, chemin):
        if os.path.exists(chemin):
            with open(chemin, "r") as fichier:
                self.produits = json.load(fichier)


# ---------- BLOC 2 : l'objet ----------
mon_stock = Stock()
mon_stock.charger("stock.json")


# ---------- BLOC 3 : le menu ----------
choix = ""
while choix != "q":
    print(f"{nom} -> {quantite}")
    print("2 - Ajouter un produit")
    print("3 - Vendre un produit")
    print("4 - Alerte stock bas")
    print("5 - Supprimer un produit")
    print("q - Quitter")

    choix = input("Votre choix : ")
    if choix == "1":
        mon_stock.afficher()
        
    elif choix == "2":
        nom = input("Nom du produit : ").strip().lower()   
        quantite = demander_entier("Quantité à ajouter : ")
        mon_stock.ajouter(nom, quantite)
    
    elif choix == "3":
        nom = input("Nom du produit : ").strip().lower()
        quantite = demander_entier("Quantité à vendre : ")
        mon_stock.vendre(nom, quantite)
        
    elif choix == "4":
        seuil = demander_entier("Seuil d'alerte : ")
        mon_stock.alerter_stock_bas(seuil)

    elif choix == "5":
        nom = input("Nom du produit : ").strip().lower()
        mon_stock.supprimer(nom)

    elif choix != "q":
        print("Choix invalide")

mon_stock.sauvegarder("stock.json")
print("Fin du programme")


