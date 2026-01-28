"""
Exercice 2.4 - Loi exponentielle par inversion
TP Modèle Probabiliste - ING1-GI
"""

import math
import numpy as np
import matplotlib.pyplot as plt
from random import random


def exponentielle_inversion(lmbda):
    """
    Simule une loi exponentielle de parametre lambda par inversion.
    
    X = -ln(U) / lambda
    """
    u = random()
    while u == 0:  # Eviter ln(0)
        u = random()
    return -math.log(u) / lmbda


if __name__ == "__main__":
    # Verification avec lambda = 2
    lmbda = 2
    n_simulations = 10000
    resultats = [exponentielle_inversion(lmbda) for _ in range(n_simulations)]

    moyenne_emp = sum(resultats) / n_simulations
    variance_emp = sum((x - moyenne_emp)**2 for x in resultats) / n_simulations

    print(f"Moyenne empirique : {moyenne_emp:.4f} (theorique: {1/lmbda})")
    print(f"Variance empirique : {variance_emp:.4f} (theorique: {1/lmbda**2})")

    # Histogramme et densite
    plt.figure(figsize=(10, 6))
    plt.hist(resultats, bins=50, density=True, alpha=0.7, 
             edgecolor='black', label='Histogramme')

    x = np.linspace(0, max(resultats), 100)
    densite = lmbda * np.exp(-lmbda * x)
    plt.plot(x, densite, 'r-', linewidth=2, label=f'Densite exp({lmbda})')

    plt.xlabel('x')
    plt.ylabel('Densite')
    plt.title(f'Loi exponentielle de parametre lambda = {lmbda}')
    plt.legend()
    plt.savefig('exponentielle.png', dpi=150)
    plt.show()
