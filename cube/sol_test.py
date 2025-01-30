import solution
import cubeGame
import numpy as np


def prep():
    start = cubeGame.Plateau()
    start.terrain = np.full((4, 4), False)
    start.cube.vals = np.full(6, True)
    start.lig = start.col = 0

    commands = ['droite', 'droite', 'droite', 'bas', 'bas', 'bas',
                'gauche', 'gauche', 'gauche']

    terrains = [start]
    for i in range(len(commands)):
        terrains.append(terrains[i].__getattribute__(commands[i])())
    return terrains


def test_largeur():
    true_results = [["None"],
                    ["None", 'bas', 'haut', 'bas'],
                    ["None", 'gauche', 'droite'],
                    ["None", 'gauche', 'droite', 'gauche', 'gauche', 'droite'],
                    ["None", 'bas', 'haut', 'haut', 'gauche', 'gauche'],
                    ["None", 'haut', 'haut', 'gauche', 'gauche'],
                    ["None", 'haut', 'bas', 'haut', 'haut', 'haut', 'gauche',
                     'gauche'],
                    ["None", 'droite', 'haut', 'haut', 'haut', 'gauche',
                     'gauche'],
                    ["None", 'droite', 'droite', 'haut', 'haut', 'haut',
                     'gauche', 'gauche'],
                    ["None", 'haut', 'bas', 'droite', 'droite', 'droite',
                     'haut', 'haut', 'haut', 'gauche', 'gauche']]

    terrains = prep()
    results = []
    for terrain in terrains:
        print(terrain)
        sol = solution.recherche_largeur(terrain)
        print(sol)
        results.append(sol)
    assert(results == true_results)

def test_profondeur_bornee():
    true_results = [["None"],
                    ['None', 'gauche', 'droite', 'gauche'],
                    ['None', 'gauche', 'gauche', 'droite', 'droite', 'gauche', 'gauche'],
                    ['None', 'gauche', 'gauche', 'gauche', 'droite', 'droite', 'droite', 'gauche', 'gauche', 'gauche'],
                    ['None', 'gauche', 'gauche', 'haut', 'droite', 'droite', 'bas', 'gauche', 'gauche', 'droite']]

    terrains = prep()
    results = []
    for i in range(5):
        terrain = terrains[i]
        print(terrain)
        sol = solution.recherche_profondeur_bornee(terrain)
        print(sol)
        results.append(sol)
    assert(results == true_results)

def test_astar():
    true_results = [["None"],
                    ['None', 'gauche', 'droite', 'gauche'],
                    ["None", 'gauche', 'droite'],
                    ['None', 'gauche', 'droite', 'gauche', 'gauche', 'droite'],
                    ['None', 'bas', 'haut', 'haut', 'gauche', 'gauche'],
                    ['None', 'haut', 'haut', 'gauche', 'gauche']]

    terrains = prep()
    results = []
    for i in range(6):
        terrain = terrains[i]
        print(terrain)
        sol = solution.Astar(terrain)
        print(sol)
        results.append(sol)
    assert(results == true_results)
