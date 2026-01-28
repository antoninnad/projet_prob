"""
Exercice 3.2 - LGN pour la loi exponentielle
TP Modèle Probabiliste - ING1-GI
"""

import math
import numpy as np
import matplotlib.pyplot as plt
from random import random


def simulation_lgn_exponentielle(N, lmbda):
    """
    Illustre la LGN pour des v.a. exponentielles.
    """
    S = 0
    moyennes = []
    for n in range(1, N+1):
        u = random()
        while u == 0:
            u = random()
        X_n = -math.log(u) / lmbda
        S += X_n
        moyennes.append(S / n)
    
    return moyennes


if __name__ == "__main__":
    # Simulation avec lambda = 2
    N = 10000
    lmbda = 2
    moyennes = simulation_lgn_exponentielle(N, lmbda)
    mu = 1 / lmbda

    # Graphique
    plt.figure(figsize=(12, 6))
    plt.plot(range(1, N+1), moyennes, 'b-', alpha=0.7, label='$S_n/n$')
    plt.axhline(y=mu, color='r', linestyle='--', linewidth=2, label=f'$\\mu$ = {mu}')
    plt.xlabel('n')
    plt.ylabel('$S_n/n$')
    plt.title(f'Loi des Grands Nombres - Loi exponentielle (lambda={lmbda})')
    plt.legend()
    plt.xscale('log')
    plt.savefig('lgn_exponentielle.png', dpi=150)
    plt.show()

    print(f"Moyenne finale (n={N}) : {moyennes[-1]:.6f}")
    print(f"Esperance theorique (1/lambda) : {mu}")
