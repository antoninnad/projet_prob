"""
Exercice 1.4 - Simulation de la loi uniforme discrète
TP Modèle Probabiliste - ING1-GI
"""

import numpy as np
import matplotlib.pyplot as plt
from random import random
from collections import Counter


def uniforme_discrete(k):
    """
    Simule une v.a. de loi uniforme sur {1, ..., k}.
    
    Parametres:
        k : int, borne superieure (k >= 2)
    
    Retourne:
        Un entier aleatoire uniformement distribue dans {1, ..., k}
    """
    u = random()
    return int(k * u) + 1


if __name__ == "__main__":
    # Test avec k = 6 (simulation d'un de)
    k = 6
    n_simulations = 60000
    resultats = [uniforme_discrete(k) for _ in range(n_simulations)]

    # Verification des frequences
    frequences = Counter(resultats)
    print("Frequences empiriques :")
    for i in range(1, k+1):
        freq = frequences[i] / n_simulations
        print(f"  P(X={i}) = {freq:.4f} (theorique: {1/k:.4f})")

    # Histogramme
    plt.figure(figsize=(10, 6))
    plt.hist(resultats, bins=range(1, k+2), density=True, alpha=0.7, 
             edgecolor='black', align='left')
    plt.axhline(y=1/k, color='r', linestyle='--', label=f'1/k = {1/k:.4f}')
    plt.xlabel('k')
    plt.ylabel('Frequence')
    plt.title(f'Loi uniforme discrete sur {{1, ..., {k}}}')
    plt.legend()
    plt.savefig('uniforme_discrete.png', dpi=150)
    plt.show()
