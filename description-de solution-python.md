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
<img width="1066" height="612" alt="image" src="https://github.com/user-attachments/assets/dd6b2c67-6b4a-4d21-aa7a-2de33624c2aa" />
<img width="1091" height="525" alt="image" src="https://github.com/user-attachments/assets/1fc79532-3ed2-4e7c-ae2c-bb36900b063d" />

