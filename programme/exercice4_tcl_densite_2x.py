"""
Exercice 4.3 - TCL pour la densité f(x) = 2x
TP Modèle Probabiliste - ING1-GI
"""

import math
import numpy as np
import matplotlib.pyplot as plt
from random import random


def simulation_tcl_densite_2x(n_echantillons, n):
    """
    Simule n_echantillons valeurs de Z_n pour f(x) = 2x.
    """
    mu = 2/3
    sigma = 1 / (3 * math.sqrt(2))
    
    Z_n_values = []
    for _ in range(n_echantillons):
        S_n = sum(math.sqrt(random()) for _ in range(n))
        Z_n = math.sqrt(n) * (S_n/n - mu) / sigma
        Z_n_values.append(Z_n)
    
    return Z_n_values


if __name__ == "__main__":
    # Simulation
    plt.figure(figsize=(14, 10))
    n_echantillons = 10000

    for i, n in enumerate([1, 5, 30, 100], 1):
        plt.subplot(2, 2, i)
        Z_n = simulation_tcl_densite_2x(n_echantillons, n)
        
        plt.hist(Z_n, bins=50, density=True, alpha=0.7, 
                 edgecolor='black', label=f'n={n}')
        
        x = np.linspace(-4, 4, 100)
        densite_normale = np.exp(-x**2/2) / np.sqrt(2*np.pi)
        plt.plot(x, densite_normale, 'r-', linewidth=2, label='N(0,1)')
        
        plt.xlabel('$Z_n$')
        plt.ylabel('Densite')
        plt.title(f'TCL - Densite f(x)=2x (n={n})')
        plt.legend()
        plt.xlim(-4, 4)

    plt.tight_layout()
    plt.savefig('tcl_densite_2x.png', dpi=150)
    plt.show()
