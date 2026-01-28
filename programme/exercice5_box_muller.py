"""
Exercice 5 - Méthode de Box-Muller
TP Modèle Probabiliste - ING1-GI
"""

import math
import numpy as np
import matplotlib.pyplot as plt
from random import random


def box_muller():
    """
    Simule deux v.a. independantes de loi N(0,1) par Box-Muller.
    
    Retourne un tuple (X, Y) de deux gaussiennes standard independantes.
    """
    U = random()
    while U == 0:  # Eviter ln(0)
        U = random()
    V = random()
    
    R = math.sqrt(-2 * math.log(U))
    X = R * math.cos(2 * math.pi * V)
    Y = R * math.sin(2 * math.pi * V)
    
    return X, Y


def gaussienne_box_muller():
    """
    Retourne une seule v.a. N(0,1) par Box-Muller.
    """
    X, Y = box_muller()
    return X


if __name__ == "__main__":
    # Simulation de 10000 echantillons
    n_simulations = 10000
    echantillons_X = []
    echantillons_Y = []

    for _ in range(n_simulations):
        X, Y = box_muller()
        echantillons_X.append(X)
        echantillons_Y.append(Y)

    # Verification des statistiques
    print("Statistiques pour X (Box-Muller) :")
    print(f"  Moyenne : {np.mean(echantillons_X):.4f} (theorique: 0)")
    print(f"  Variance : {np.var(echantillons_X):.4f} (theorique: 1)")

    print("\nStatistiques pour Y (Box-Muller) :")
    print(f"  Moyenne : {np.mean(echantillons_Y):.4f} (theorique: 0)")
    print(f"  Variance : {np.var(echantillons_Y):.4f} (theorique: 1)")

    # Verification de l'independance (correlation)
    correlation = np.corrcoef(echantillons_X, echantillons_Y)[0,1]
    print(f"\nCorrelation entre X et Y : {correlation:.4f} (theorique: 0)")

    # Graphique : comparaison avec N(0,1) theorique
    plt.figure(figsize=(14, 5))

    # Histogramme de X
    plt.subplot(1, 2, 1)
    plt.hist(echantillons_X, bins=50, density=True, alpha=0.7, 
             edgecolor='black', label='Box-Muller')
    x = np.linspace(-4, 4, 100)
    densite_normale = np.exp(-x**2/2) / np.sqrt(2*np.pi)
    plt.plot(x, densite_normale, 'r-', linewidth=2, label='N(0,1)')
    plt.xlabel('x')
    plt.ylabel('Densite')
    plt.title('Box-Muller : X ~ N(0,1)')
    plt.legend()

    # Nuage de points (X, Y) pour verifier l'independance
    plt.subplot(1, 2, 2)
    plt.scatter(echantillons_X[:1000], echantillons_Y[:1000], 
                alpha=0.3, s=5)
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.title('Nuage de points (X, Y) - Independance')
    plt.axis('equal')
    plt.grid(True)

    plt.tight_layout()
    plt.savefig('box_muller.png', dpi=150)
    plt.show()
