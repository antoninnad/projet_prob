"""
Exercice 1.3 - Simulation de la loi géométrique
TP Modèle Probabiliste - ING1-GI
"""

import numpy as np
import matplotlib.pyplot as plt
from random import random


def geometrique(p):
    """
    Simule une v.a. de loi geometrique de parametre p.
    X = nombre d'epreuves jusqu'au premier succes.
    
    Parametres:
        p : float, probabilite de succes
    
    Retourne:
        Nombre d'epreuves jusqu'au premier succes
    """
    compteur = 0
    while True:
        compteur += 1
        if random() < p:
            return compteur


if __name__ == "__main__":
    # Test avec p = 0.2
    p = 0.2
    n_simulations = 10000
    resultats = [geometrique(p) for _ in range(n_simulations)]

    moyenne_empirique = sum(resultats) / n_simulations
    moyenne_theorique = 1 / p

    print(f"Moyenne empirique : {moyenne_empirique:.4f}")
    print(f"Moyenne theorique (1/p) : {moyenne_theorique}")

    # Histogramme
    plt.figure(figsize=(10, 6))
    plt.hist(resultats, bins=range(1, max(resultats)+1), density=True, 
             alpha=0.7, edgecolor='black')
    plt.xlabel('k')
    plt.ylabel('Frequence')
    plt.title(f'Loi geometrique de parametre p={p}')
    plt.savefig('geometrique.png', dpi=150)
    plt.show()
