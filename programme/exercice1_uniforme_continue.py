"""
Exercice 1.5 - Simulation de la loi uniforme continue sur [-1, 1]
TP Modèle Probabiliste - ING1-GI
"""

import numpy as np
import matplotlib.pyplot as plt
from random import random


def uniforme_continue(a=-1, b=1):
    """
    Simule une v.a. de loi uniforme sur [a, b].
    
    Parametres:
        a, b : float, bornes de l'intervalle
    
    Retourne:
        Un reel uniformement distribue sur [a, b]
    """
    u = random()
    return a + (b - a) * u


if __name__ == "__main__":
    # Simulation de 10000 realisations sur [-1, 1]
    n_simulations = 10000
    resultats = [uniforme_continue(-1, 1) for _ in range(n_simulations)]

    # Histogramme et densite
    plt.figure(figsize=(10, 6))
    plt.hist(resultats, bins=50, density=True, alpha=0.7, 
             edgecolor='black', label='Histogramme')

    # Densite theorique
    x = np.linspace(-1.5, 1.5, 100)
    densite = np.where((x >= -1) & (x <= 1), 0.5, 0)
    plt.plot(x, densite, 'r-', linewidth=2, label='Densite theorique f(x)=1/2')

    plt.xlabel('x')
    plt.ylabel('Densite')
    plt.title('Loi uniforme sur [-1, 1]')
    plt.legend()
    plt.xlim(-1.5, 1.5)
    plt.savefig('uniforme_continue.png', dpi=150)
    plt.show()

    # Verification
    moyenne_emp = sum(resultats) / n_simulations
    variance_emp = sum((x - moyenne_emp)**2 for x in resultats) / n_simulations
    print(f"Moyenne empirique : {moyenne_emp:.4f} (theorique: 0)")
    print(f"Variance empirique : {variance_emp:.4f} (theorique: 1/3 = 0.333)")
