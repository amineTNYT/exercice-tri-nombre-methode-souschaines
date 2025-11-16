# exercice-tri-nombre-methode-souschaines
Description du Programme Objectif Ce programme permet de saisir un entier positif et de trier ses chiffres dans l'ordre croissant en
# Fonctionnement
1. Fonction tri(n)
Paramètre : n (entier à trier)

Retour : Chaîne de caractères contenant les chiffres triés

Étapes de la fonction :

Convertit l'entier en chaîne de caractères : ch = str(n)

Crée une copie de travail : ch2 = ch

Utilise un algorithme de tri à bulles adapté aux chaînes :

Parcourt la chaîne de gauche à droite

Si deux chiffres adjacents sont dans le mauvais ordre (chiffre de gauche > chiffre de droite)

Les permute en reconstruisant la chaîne

Répète le processus jusqu'à ce qu'aucune permutation ne soit nécessaire

2. Programme Principal
Saisie contrôlée : Demande un entier positif (vérification par boucle while)

Appel de la fonction : tri(n) pour trier les chiffres

Affichage du résultat : Affiche le nombre avec ses chiffres triés
# example:
donner nombre: 41532
le nombre trié: 12345
# methode 1
<img width="1056" height="528" alt="image" src="https://github.com/user-attachments/assets/4023e910-f9d9-40da-ba88-5c8c81fe51be" />


# methode 2
<img width="1088" height="532" alt="Capture d’écran 2025-11-16 142229" src="https://github.com/user-attachments/assets/e1d6ea5d-3882-4598-85b2-18d8222fd9f2" />
