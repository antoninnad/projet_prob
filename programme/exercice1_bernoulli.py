"""
Exercice 1.1 - Simulation de la loi de Bernoulli
TP Modèle Probabiliste - ING1-GI
"""

import numpy as np
import matplotlib.pyplot as plt
from random import random


def bernoulli(p):
    """
    Simule une v.a. de loi de Bernoulli de parametre p.
    Utilise uniquement la loi uniforme sur [0,1].
    
    Parametres:
        p : float, probabilite de succes (0 <= p <= 1)
    
    Retourne:
        1 avec probabilite p, 0 sinon
    """
    u = random()  # U ~ Uniforme([0,1])
    if u < p:
        return 1
    else:
        return 0


if __name__ == "__main__":
    # Test : simulation de 10000 realisations avec p=0.3
    p = 0.3
    n_simulations = 10000
    resultats = [bernoulli(p) for _ in range(n_simulations)]
    frequence_1 = sum(resultats) / n_simulations

    print(f"Frequence empirique de 1 : {frequence_1:.4f}")
    print(f"Valeur theorique p : {p}")
