def afficher_jeu():
    print("Bienvenu dans la première version de Tic Tac Toe !! ")

    symbole_joueur = input("Veuiller selectionner un des deux symboles pour commencer à jouer : O / X  : ")
    while symbole_joueur not in ("O", "X"):
        print("Symbole invalide !")
        symbole_joueur = input("Veuillez sélectionner un symbole valide : O / X : ")

    print("La partie va démarrer : ")


    plateau = [[" " for _ in range(3)] for _ in range(3)]

    if symbole_joueur == "O" :
        symbole_ia = "X"
    elif symbole_joueur == "X" :
        symbole_ia = "O"

        # --- boucle de jeu ---
    tour = "joueur"

    while True:

        afficher_plateau(plateau)

        if tour == "joueur":
            print("À toi de jouer !")
            ligne = int(input("Ligne (0-2) : "))
            colonne = int(input("Colonne (0-2) : "))

            if plateau[ligne][colonne] != " ":
                print("Case déjà prise, réessaie.")
                continue

            plateau[ligne][colonne] = symbole_joueur

            if victoire(plateau, symbole_joueur):
                afficher_plateau(plateau)
                print("🎉 Tu as gagné !")
                break

            if match_nul(plateau):
                afficher_plateau(plateau)
                print("Match nul !")
                break


            tour = "ia"

        else:
            while True : 
                suite = input("Lancer le tour de l'IA ( Y / n ) : ")

                if suite == "n" :
                    print("Si vous voulez quitter la partie faite : Ctrl+C ")
                elif suite not in ("Y", "n") :
                    print("Reponse invalide")
                else :
                    ia_joue(plateau, symbole_ia, symbole_joueur)

                    if victoire(plateau, symbole_ia):
                        afficher_plateau(plateau)
                        print("😈 L'IA a gagné...")

                    if match_nul(plateau):
                        afficher_plateau(plateau)
                        print("Match nul !")
                        break


                    tour = "joueur"
                    break
    


def afficher_plateau(plateau):
    for i, ligne in enumerate(plateau):
        print(" | ".join(ligne))
        if i < 2:
            print("--+---+--")
        




def victoire(plateau, symbole):
    # lignes
    for ligne in plateau:
        if ligne[0] == ligne[1] == ligne[2] == symbole:
            return True

    # colonnes
    for c in range(3):
        if plateau[0][c] == plateau[1][c] == plateau[2][c] == symbole:
            return True

    # diagonales
    if plateau[0][0] == plateau[1][1] == plateau[2][2] == symbole:
        return True

    if plateau[0][2] == plateau[1][1] == plateau[2][0] == symbole:
        return True

    return False



def cases_vides(plateau):
    liste = []
    for i in range(3):
        for j in range(3):
            if plateau[i][j] == " ":
                liste.append((i, j))
    return liste




def ia_joue(plateau, symbole_ia, symbole_joueur):
    # 1. L'IA essaie d'abord de GAGNER
    for (i, j) in cases_vides(plateau):
        plateau[i][j] = symbole_ia
        if victoire(plateau, symbole_ia):
            return
        plateau[i][j] = " "

    # 2. Bloquer le joueur si nécessaire
    for (i, j) in cases_vides(plateau):
        plateau[i][j] = symbole_joueur
        if victoire(plateau, symbole_joueur):
            plateau[i][j] = symbole_ia
            return
        plateau[i][j] = " "

    # 3. Sinon jouer la première case vide
    i, j = cases_vides(plateau)[0]
    plateau[i][j] = symbole_ia


def match_nul(plateau):
    for ligne in plateau:
        if " " in ligne:
            return False  # encore des cases vides
    return True  # aucune case vide → match nul


afficher_jeu()