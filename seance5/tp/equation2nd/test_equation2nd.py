"""Tester la fonction resoudre_second_degre avec pytest."""
from equation2nd import resoudre_second_degre


def test_deux_solutions():
    assert resoudre_second_degre(1, -3, 2) == [1, 2]


def test_a_negatif_ordre_croissant():
    assert resoudre_second_degre(-1, 3, -2) == [1, 2]


def test_une_seule_solution():
    assert resoudre_second_degre(1, -2, 1) == [1]


def test_aucune_solution_reelle():
    assert resoudre_second_degre(1, 1, 1) == []


def test_a_nul():
    assert resoudre_second_degre(0, 2, 1) is None
