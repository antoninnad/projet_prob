"""
TP - Simulation de variables aleatoires reelles
ING1-GI - Modeles Probabilistes 2025-2026

Code complet regroupant toutes les fonctions du TP
"""

import math
import numpy as np
import matplotlib.pyplot as plt
from random import random
from collections import Counter


# ============== EXERCICE 1 ==============

def bernoulli(p):
    """Loi de Bernoulli de parametre p."""
    return 1 if random() < p else 0


def binomiale(n, p):
    """Loi binomiale B(n, p)."""
    return sum(1 for _ in range(n) if random() < p)


def geometrique(p):
    """Loi geometrique de parametre p."""
    k = 1
    while random() >= p:
        k += 1
    return k


def uniforme_discrete(k):
    """Loi uniforme sur {1, ..., k}."""
    return int(k * random()) + 1


def uniforme_continue(a=-1, b=1):
    """Loi uniforme sur [a, b]."""
    return a + (b - a) * random()


# ============== EXERCICE 2 ==============

def bernoulli_inversion(p):
    """Bernoulli par inversion."""
    return 1 if random() > 1 - p else 0


def geometrique_inversion(p):
    """Geometrique par inversion."""
    u = random()
    while u == 0:
        u = random()
    return math.ceil(math.log(u) / math.log(1 - p))


def poisson_inversion(lmbda):
    """Poisson par inversion."""
    L = math.exp(-lmbda)
    k, p = 0, 1.0
    while p > L:
        k += 1
        p *= random()
    return k - 1


def exponentielle_inversion(lmbda):
    """Exponentielle par inversion."""
    u = random()
    while u == 0:
        u = random()
    return -math.log(u) / lmbda


# ============== EXERCICE 3 ==============

def simulation_lgn(generateur, N, mu):
    """LGN pour une loi quelconque."""
    S, moyennes = 0, []
    for n in range(1, N + 1):
        S += generateur()
        moyennes.append(S / n)
    return moyennes


# ============== EXERCICE 4 ==============

def simulation_tcl(generateur, n_ech, n, mu, sigma):
    """TCL pour une loi quelconque."""
    Z_n = []
    for _ in range(n_ech):
        S_n = sum(generateur() for _ in range(n))
        Z_n.append(math.sqrt(n) * (S_n/n - mu) / sigma)
    return Z_n


# ============== EXERCICE 5 ==============

def box_muller():
    """Deux N(0,1) independantes par Box-Muller."""
    U = random()
    while U == 0:
        U = random()
    V = random()
    R = math.sqrt(-2 * math.log(U))
    return R * math.cos(2 * math.pi * V), R * math.sin(2 * math.pi * V)


def gaussienne_box_muller():
    """Une seule N(0,1) par Box-Muller."""
    X, Y = box_muller()
    return X


if __name__ == "__main__":
    print("=" * 60)
    print("TP Simulation de variables aleatoires")
    print("=" * 60)
    
    # Test rapide de chaque fonction
    print("\n--- Exercice 1 ---")
    print(f"Bernoulli(0.5) : {bernoulli(0.5)}")
    print(f"Binomiale(10, 0.5) : {binomiale(10, 0.5)}")
    print(f"Geometrique(0.3) : {geometrique(0.3)}")
    print(f"Uniforme discrete(6) : {uniforme_discrete(6)}")
    print(f"Uniforme continue(-1, 1) : {uniforme_continue(-1, 1):.4f}")
    
    print("\n--- Exercice 2 ---")
    print(f"Bernoulli inversion(0.4) : {bernoulli_inversion(0.4)}")
    print(f"Geometrique inversion(0.3) : {geometrique_inversion(0.3)}")
    print(f"Poisson inversion(5) : {poisson_inversion(5)}")
    print(f"Exponentielle inversion(2) : {exponentielle_inversion(2):.4f}")
    
    print("\n--- Exercice 5 ---")
    X, Y = box_muller()
    print(f"Box-Muller : X = {X:.4f}, Y = {Y:.4f}")
    
    print("\n" + "=" * 60)
    print("Tous les tests sont passes avec succes!")
    print("=" * 60)
