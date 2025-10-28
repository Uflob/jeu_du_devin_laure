from devin1 import devin1
from devin2 import devin2

def devin3():
    """Rejouer"""
    rejouer = "oui"
    while rejouer = "oui" :
        choix = ""
        while choix != "0":
            print("1 - L'ordinateur choisit un nombre et vous le devinez")
            print("2 - Vous choisissez un nombre et l'ordinateur le devine")
            print("0 - Quitter le programme")
            choix = input("Votre choix : ")
            if choix == "1":
                devin1()
            elif choix == "2":
                devin2()
            elif choix == "0":
                print("Au revoir...")
            else :
                print("Merci d'indiquer choix 1, 2 ou 0.")
        rejouer = input("Souhaitez-vous faire une nouvelle partie ? (oui/non) : ")
    print("Merci d'avoir joué, à bientôt !")
    
devin4()
