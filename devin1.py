import random
def devin1 () :
    """ Faire deviner un nombre entre 1 et 999 à un utilisateur"""
	
    # Comment choisir un nombre entre 1 et 999 ?
    compteur = 0
    choix_user = 0
    choix_prog = random.randint (1,999)	
    print ("J'ai choisi un nombre compris entre 1 et 999.")
	
	# Comment demander à l’utilisateur un nombre entre 1 et 999 ?

    while choix_user != choix_prog : 
        choix_user = int(input())
        compteur += 1
		
		# Comment évaluer la réponse de l’utilisateur ?
        if choix_user > choix_prog : 					
            print ("Trop grand !")
        elif choix_user < choix_prog : 
            print ("Trop petit !")
        else : 
            print ("Trouvé !")
	    # Comment indiquer le nombre d’essais de l’utilisateur lorsque la réponse est trouvée ?
    print ("Bravo ! Vous avez trouvé en", compteur, "essais.")

