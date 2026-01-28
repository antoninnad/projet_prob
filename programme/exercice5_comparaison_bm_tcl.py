"""
Exercice 5 - Comparaison Box-Muller vs TCL
TP Modèle Probabiliste - ING1-GI
"""

import math
import numpy as np
import matplotlib.pyplot as plt
from random import random


def box_muller():
    """
    Simule deux v.a. independantes de loi N(0,1) par Box-Muller.
    """
    U = random()
    while U == 0:
        U = random()
    V = random()
    R = math.sqrt(-2 * math.log(U))
    return R * math.cos(2 * math.pi * V), R * math.sin(2 * math.pi * V)


def gaussienne_box_muller():
    """
    Retourne une seule v.a. N(0,1) par Box-Muller.
    """
    X, Y = box_muller()
    return X


if __name__ == "__main__":
    # Generation par Box-Muller
    n_simulations = 10000
    bm_samples = [gaussienne_box_muller() for _ in range(n_simulations)]

    # Generation par TCL (n=100, loi uniforme)
    n = 100
    mu = 0.5
    sigma = 1 / math.sqrt(12)
    tcl_samples = []
    for _ in range(n_simulations):
        S_n = sum(random() for _ in range(n))
        Z_n = math.sqrt(n) * (S_n/n - mu) / sigma
        tcl_samples.append(Z_n)

    # Comparaison
    plt.figure(figsize=(12, 5))

    plt.subplot(1, 2, 1)
    plt.hist(bm_samples, bins=50, density=True, alpha=0.7, label='Box-Muller')
    x = np.linspace(-4, 4, 100)
    densite = np.exp(-x**2/2) / np.sqrt(2*np.pi)
    plt.plot(x, densite, 'r-', linewidth=2, label='N(0,1)')
    plt.title('Methode de Box-Muller')
    plt.legend()

    plt.subplot(1, 2, 2)
    plt.hist(tcl_samples, bins=50, density=True, alpha=0.7, label='TCL (n=100)')
    plt.plot(x, densite, 'r-', linewidth=2, label='N(0,1)')
    plt.title('Methode du TCL (n=100)')
    plt.legend()

    plt.tight_layout()
    plt.savefig('comparaison_bm_tcl.png', dpi=150)
    plt.show()

    # Comparaison des statistiques
    print("Comparaison des methodes :")
    print(f"Box-Muller - Moyenne: {np.mean(bm_samples):.4f}, Variance: {np.var(bm_samples):.4f}")
    print(f"TCL (n=100) - Moyenne: {np.mean(tcl_samples):.4f}, Variance: {np.var(tcl_samples):.4f}")
