"""
Exercice 2.3 - Loi de Poisson par inversion
TP Modèle Probabiliste - ING1-GI
"""

import math
import numpy as np
import matplotlib.pyplot as plt
from random import random


def poisson_inversion(lmbda):
    """
    Simule une loi de Poisson par la methode de l'inversion.
    
    On utilise : X = max{n : U1*U2*...*Un >= exp(-lambda)}
    """
    L = math.exp(-lmbda)
    k = 0
    p = 1.0
    
    while p > L:
        k += 1
        u = random()
        p *= u
    
    return k - 1


if __name__ == "__main__":
    # Verification avec lambda = 5
    lmbda = 5
    n_simulations = 10000
    resultats = [poisson_inversion(lmbda) for _ in range(n_simulations)]

    moyenne_emp = sum(resultats) / n_simulations
    variance_emp = sum((x - moyenne_emp)**2 for x in resultats) / n_simulations

    print(f"Moyenne empirique : {moyenne_emp:.4f} (theorique: {lmbda})")
    print(f"Variance empirique : {variance_emp:.4f} (theorique: {lmbda})")

    # Histogramme
    plt.figure(figsize=(10, 6))
    plt.hist(resultats, bins=range(max(resultats)+2), density=True, 
             alpha=0.7, edgecolor='black', label='Simulation')
    plt.xlabel('k')
    plt.ylabel('P(X=k)')
    plt.title(f'Loi de Poisson avec lambda = {lmbda}')
    plt.legend()
    plt.savefig('poisson.png', dpi=150)
    plt.show()
