"""
Exercice 4.2 - TCL pour la loi exponentielle
TP Modèle Probabiliste - ING1-GI
"""

import math
import numpy as np
import matplotlib.pyplot as plt
from random import random


def simulation_tcl_exponentielle(n_echantillons, n, lmbda):
    """
    Simule n_echantillons valeurs de Z_n pour la loi exponentielle.
    """
    mu = 1 / lmbda
    sigma = 1 / lmbda
    
    Z_n_values = []
    for _ in range(n_echantillons):
        S_n = 0
        for _ in range(n):
            u = random()
            while u == 0:
                u = random()
            S_n += -math.log(u) / lmbda
        
        Z_n = math.sqrt(n) * (S_n/n - mu) / sigma
        Z_n_values.append(Z_n)
    
    return Z_n_values


if __name__ == "__main__":
    # Simulation
    lmbda = 1
    plt.figure(figsize=(14, 10))
    n_echantillons = 10000

    for i, n in enumerate([1, 5, 30, 100], 1):
        plt.subplot(2, 2, i)
        Z_n = simulation_tcl_exponentielle(n_echantillons, n, lmbda)
        
        plt.hist(Z_n, bins=50, density=True, alpha=0.7, 
                 edgecolor='black', label=f'n={n}')
        
        x = np.linspace(-4, 4, 100)
        densite_normale = np.exp(-x**2/2) / np.sqrt(2*np.pi)
        plt.plot(x, densite_normale, 'r-', linewidth=2, label='N(0,1)')
        
        plt.xlabel('$Z_n$')
        plt.ylabel('Densite')
        plt.title(f'TCL - Loi exponentielle (n={n})')
        plt.legend()
        plt.xlim(-4, 4)

    plt.tight_layout()
    plt.savefig('tcl_exponentielle.png', dpi=150)
    plt.show()
