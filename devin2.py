import random
def devin2 () :
    """ Faire deviner un nombre entre 1 et 999 à un programme"""
	
    # Comment faire deviner un nombre entre 1 et 999 ?
    essai = 0
    min = 1
    max = 999
    proposition = 0
    resultat = ""

	# Comment fait une proposition ?
    print ("Avez-vous choisi un nombre compris entre 1 et 999 (o/n?)")
    reponse = input()
    while reponse != "o" : 
        print ("J'attends...")
        print ("Avez-vous choisi un nombre compris entre 1 et 999 (o/n?)")
        reponse = input()
        
    # Comment le programme ajuste sa proposition selon que sa réponse est trop grande/petite/juste ?
    while resultat != "t" :
        proposition = (min+max) // 2
        essai += 1  
        print ("Proposition ", essai,":", proposition)
        resultat = input("Trop (g)rand, trop (p)etit ou (t)rouvé ? ")
        if resultat == "g" : 
            max = proposition-1
        elif resultat == "p" : 
            min = proposition+1      
        elif resultat == "t" :
            print ("J'ai trouvé en", essai ,".")
        else : 
            print ("""Je n'ai pas compris la réponse. Merci de répondre :'
            'g si ma proposition est trop grande '
            'p si ma proposition est trop petite '
            't si j'ai trouvé le nombre""") 
        print ("J'ai trouvé en", essai, "essais.")

