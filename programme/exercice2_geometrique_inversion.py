"""
Exercice 2.2 - Loi géométrique par inversion
TP Modèle Probabiliste - ING1-GI
"""

import math
from random import random


def geometrique_inversion(p):
    """
    Simule une loi geometrique par inversion de la fonction de repartition.
    
    X = ceil(ln(U) / ln(1-p))
    """
    u = random()
    # On evite u=0 qui donnerait ln(0)
    while u == 0:
        u = random()
    return math.ceil(math.log(u) / math.log(1 - p))


if __name__ == "__main__":
    # Verification
    p = 0.3
    n_simulations = 10000
    resultats = [geometrique_inversion(p) for _ in range(n_simulations)]
    moyenne_emp = sum(resultats) / n_simulations
    print(f"Moyenne empirique : {moyenne_emp:.4f}")
    print(f"Moyenne theorique (1/p) : {1/p:.4f}")
