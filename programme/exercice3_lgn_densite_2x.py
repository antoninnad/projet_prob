"""
Exercice 3.3 - LGN pour la densité f(x) = 2x
TP Modèle Probabiliste - ING1-GI
"""

import math
import numpy as np
import matplotlib.pyplot as plt
from random import random


def simulation_lgn_densite_2x(N):
    """
    Illustre la LGN pour des v.a. de densite f(x) = 2x sur [0,1].
    Simulation par inversion : X = sqrt(U).
    """
    S = 0
    moyennes = []
    for n in range(1, N+1):
        u = random()
        X_n = math.sqrt(u)  # Inversion de F(x) = x^2
        S += X_n
        moyennes.append(S / n)
    
    return moyennes


if __name__ == "__main__":
    # Simulation
    N = 10000
    moyennes = simulation_lgn_densite_2x(N)
    mu = 2/3

    # Graphique
    plt.figure(figsize=(12, 6))
    plt.plot(range(1, N+1), moyennes, 'b-', alpha=0.7, label='$S_n/n$')
    plt.axhline(y=mu, color='r', linestyle='--', linewidth=2, label=f'$\\mu$ = 2/3 = {mu:.4f}')
    plt.xlabel('n')
    plt.ylabel('$S_n/n$')
    plt.title('Loi des Grands Nombres - Densite f(x) = 2x')
    plt.legend()
    plt.xscale('log')
    plt.savefig('lgn_densite_2x.png', dpi=150)
    plt.show()

    print(f"Moyenne finale (n={N}) : {moyennes[-1]:.6f}")
    print(f"Esperance theorique (2/3) : {mu:.6f}")
