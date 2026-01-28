"""
Exercice 1.2 - Simulation de la loi binomiale
TP Modèle Probabiliste - ING1-GI
"""

import numpy as np
import matplotlib.pyplot as plt
from random import random


def binomiale(n, p):
    """
    Simule une v.a. de loi binomiale B(n, p).
    
    Parametres:
        n : int, nombre d'epreuves
        p : float, probabilite de succes
    
    Retourne:
        Nombre de succes sur n epreuves
    """
    compteur = 0
    for _ in range(n):
        if random() < p:
            compteur += 1
    return compteur


if __name__ == "__main__":
    # Test : simulation de 10000 realisations avec n=10, p=0.5
    n, p = 10, 0.5
    n_simulations = 10000
    resultats = [binomiale(n, p) for _ in range(n_simulations)]

    # Verification
    moyenne_empirique = sum(resultats) / n_simulations
    moyenne_theorique = n * p

    print(f"Moyenne empirique : {moyenne_empirique:.4f}")
    print(f"Moyenne theorique (n*p) : {moyenne_theorique}")

    # Histogramme
    plt.figure(figsize=(10, 6))
    plt.hist(resultats, bins=range(n+2), density=True, alpha=0.7, 
             edgecolor='black', label='Simulation')
    plt.xlabel('k')
    plt.ylabel('Frequence')
    plt.title(f'Loi binomiale B({n}, {p})')
    plt.legend()
    plt.savefig('binomiale.png', dpi=150)
    plt.show()
