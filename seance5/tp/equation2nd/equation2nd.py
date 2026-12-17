"""Résoudre une équation du second degré : a*x**2 + b*x + c = 0."""
import math


def resoudre_second_degre(a, b, c):
    """Renvoie la liste des solutions réelles, par ordre croissant.

    Renvoie None si a vaut 0 : l'équation n'est pas du second degré.
    """
    if a == 0:
        return None

    delta = b**2 - 4 * a * c

    if delta < 0:
        return []

    if delta == 0:
        x = -b / (2 * a)
        return [x]

    x1 = (-b - math.sqrt(delta)) / (2 * a)
    x2 = (-b + math.sqrt(delta)) / (2 * a)
    return sorted([x1, x2])


if __name__ == "__main__":
    print("Équation a*x**2 + b*x + c = 0")
    a = int(input("Entrez a (nombre entier) : "))
    b = int(input("Entrez b (nombre entier) : "))
    c = int(input("Entrez c (nombre entier) : "))

    solutions = resoudre_second_degre(a, b, c)

    if solutions is None:
        print("a vaut 0 : ce n'est pas une équation du second degré.")
    elif len(solutions) == 0:
        print("Aucune solution réelle.")
    elif len(solutions) == 1:
        print(f"Une solution : x = {solutions[0]}")
    else:
        print(f"Deux solutions : x1 = {solutions[0]} et x2 = {solutions[1]}")
