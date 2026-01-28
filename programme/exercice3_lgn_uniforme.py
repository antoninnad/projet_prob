"""
Exercice 3.1 - LGN pour la loi uniforme sur [0,1]
TP Modèle Probabiliste - ING1-GI
"""

import numpy as np
import matplotlib.pyplot as plt
from random import random


def simulation_lgn_uniforme(N):
    """
    Illustre la LGN pour des v.a. uniformes sur [0,1].
    """
    # Generation des N v.a. uniformes
    X = [random() for _ in range(N)]
    
    # Calcul des moyennes cumulees
    S = 0
    moyennes = []
    for n in range(1, N+1):
        S += X[n-1]
        moyennes.append(S / n)
    
    return moyennes


if __name__ == "__main__":
    # Simulation
    N = 10000
    moyennes = simulation_lgn_uniforme(N)
    mu = 0.5

    # Graphique
    plt.figure(figsize=(12, 6))
    plt.plot(range(1, N+1), moyennes, 'b-', alpha=0.7, label='$S_n/n$')
    plt.axhline(y=mu, color='r', linestyle='--', linewidth=2, label=f'$\\mu$ = {mu}')
    plt.xlabel('n')
    plt.ylabel('$S_n/n$')
    plt.title('Loi des Grands Nombres - Loi uniforme sur [0,1]')
    plt.legend()
    plt.xscale('log')
    plt.savefig('lgn_uniforme.png', dpi=150)
    plt.show()

    print(f"Moyenne finale (n={N}) : {moyennes[-1]:.6f}")
    print(f"Esperance theorique : {mu}")
