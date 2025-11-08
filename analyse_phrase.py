def analyser_phrase():
    # Initialisation des compteurs
    nb_caracteres = 0  # Longueur de la phrase
    nb_mots = 1       # Nombre de mots (on commence à 1 car le dernier mot n'est pas suivi d'un espace)
    nb_voyelles = 0   # Nombre de voyelles
    
    # Liste des voyelles
    voyelles = 'aeiouAEIOU'
    
    # Lecture caractère par caractère
    caractere = input("Entrez votre phrase (terminée par un point) : ")
    
    # Variable pour suivre le caractère précédent
    caractere_precedent = ''
    
    # Traitement de la phrase caractère par caractère
    while caractere != '.':
        # Incrémentation du nombre de caractères
        nb_caracteres += 1
        
        # Vérification si le caractère est une voyelle
        if caractere in voyelles:
            nb_voyelles += 1
        
        # Vérification si le caractère est un espace pour compter les mots
        if caractere == ' ' and caractere_precedent != ' ':
            nb_mots += 1
        
        # Sauvegarde du caractère actuel comme précédent pour la prochaine itération
        caractere_precedent = caractere
        
        # Lecture du prochain caractère
        caractere = input()
    
    # Affichage des résultats
    print(f"\nRésultats de l'analyse :")
    print(f"Nombre de caractères : {nb_caracteres}")
    print(f"Nombre de mots : {nb_mots}")
    print(f"Nombre de voyelles : {nb_voyelles}")

# Exécution du programme
if __name__ == "__main__":
    print("Programme d'analyse de phrase")
    print("Entrez les caractères un par un. Terminez par un point '.'")
    analyser_phrase()