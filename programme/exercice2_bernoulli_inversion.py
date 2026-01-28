"""
Exercice 2.1 - Bernoulli par inversion
TP Modèle Probabiliste - ING1-GI
"""

from random import random


def bernoulli_inversion(p):
    """
    Simule une loi de Bernoulli par inversion.
    
    Si U > 1-p, alors X = 1, sinon X = 0.
    """
    u = random()
    if u > 1 - p:
        return 1
    else:
        return 0


if __name__ == "__main__":
    # Verification
    p = 0.4
    n_simulations = 10000
    resultats = [bernoulli_inversion(p) for _ in range(n_simulations)]
    print(f"Frequence de 1 : {sum(resultats)/n_simulations:.4f} (attendu: {p})")
