# def afficher_plateau_jeu(plateau) :
#     for i, ligne in enumerate(plateau):
#         print(" | ".join(ligne))
#         if i < len(plateau)-1:
#             print("-" * 9)

# plateau = [[" " for _ in range(3)] for _ in range(3)]

# afficher_plateau_jeu(plateau)






# Étape 1 : créer un plateau vide
plateau = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
]

# Étape 2 : fonction pour afficher le plateau
def afficher_plateau():
    for i, ligne in enumerate(plateau):
        print(" | ".join(ligne))  # affiche les cases de la ligne séparées par des |
        if i < 2:  # ajoute une ligne de séparation sauf après la dernière ligne
            print("---+---+---")

# Étape 3 : fonction pour placer un symbole
def placer_symbole(ligne, colonne, symbole):
    # On vérifie si la case est vide
    if plateau[ligne][colonne] == " ":
        plateau[ligne][colonne] = symbole
        return True
    else:
        print("Cette case est déjà prise.")
        return False

# Étape 4 : Test simple
afficher_plateau()
print("C'est le tour du joueur X")

# L'utilisateur choisit une ligne et une colonne
ligne = int(input("Choisis la ligne (0, 1 ou 2) : "))
colonne = int(input("Choisis la colonne (0, 1 ou 2) : "))

# On essaie de placer le symbole
placer_symbole(ligne, colonne, "X")

# On réaffiche le plateau après le coup
afficher_plateau()
