from __future__ import annotations
from typing import Union
import cubeGame as cb
from collections import deque
import heapq
import numpy as np


class Node:
    """Une classe de noeuds d'un arbre ou graphe de recherche"""
    def __init__(self, plateau: cb.Plateau,
                 pred: Union[Node, None] = None,
                 action: str = "None") -> None:
        """On mémorise dans le noeud
        - l'état du jeu correspondant : le plateau
        - le noeud précédent
        - l'action qui a mené dans cet état"""
        self._plateau = plateau
        self._predecesseur = pred
        self._action = action
        # la liste des actions possibles est les 4 directions
        # ici, je mémorise les 4 fonctions qui instancient ces directions
        # on peut accéder à une représentation sous forme de string
        # d'une fonction par l'attribut __name__
        self._actions = [plateau.haut, plateau.bas,
                         plateau.droite, plateau.gauche]

    def _solution_rec(self, acc: list = []) -> list:
        """On a besoin d'un accumulateur pour implanter la récursion
        qui calcule le chemin de la racine à ce noeud"""
        if self._predecesseur == None:
            return ["None"] + acc
        else:
            return self._predecesseur._solution_rec([self._action.__name__] + acc)

    def solution(self) -> list:
        """Calcul du chemin de la racine au noeud"""
        res = []
        n = self
        while n ._predecesseur != None:
            res.insert(0, n._action.__name__)
            n = n._predecesseur
        res.insert(0, "None")
        return res

    def __iter__(self):
        """Retourne un itérateur sur les actions de ce noeud.
        On peut donc écrire for "action in node"...
        """
        return self._actions.__iter__()

    def final(self):
        """Un noeud est final si le plateau est final"""
        return self._plateau.final()

    def __eq__(self, __o: object) -> bool:
        """Deux noeuds sont égaux si ils ont le même plateau"""
        if not isinstance(__o, Node):
            return NotImplemented
        return self._plateau == __o._plateau

    def __hash__(self) -> int:
        """On ne peut stocker que des valeurs hachables comme clef
        dans les dictionnaires (dict) ou ensembles (set).
        Par défaut, seuls les non mutables sont hachables.
        Mais ici un noeud ne doit pas être modifié, on va le
        hacher selon la représentation textuelle de son plateau
        (cela peut être coûteux si on avait un grand plateau...)"""
        return hash(self._plateau.__repr__())
    
    def __repr__(self):
        return str(self.__hash__())
    
    def __lt__(self, other):
        return True


def recherche_largeur(start: cb.Plateau) -> Union[None, list[str]]:
    """Parcours en largeur"""
    node_start = Node(start)
    a_visiter = deque([node_start])
    visites = set()
    stop = False
    while not stop:
        node = a_visiter.popleft()
        visites.add(node)
        if node._plateau.final():
            stop = True
        else:
            for action in node._actions:
                try:
                    node_action = Node(action(), node, action)
                    if node_action not in visites and node_action not in a_visiter:
                        a_visiter.append(node_action)
                except:
                    pass
    return node._solution_rec()

def recherche_profondeur_bornee(start: cb.Plateau, limite_profondeur : int = 10) -> Union[None, list[str]]:
    """Parcours en profondeur bornee"""
    node_start = (Node(start), 0)
    a_visiter = deque([node_start])
    visites = set()
    stop = False
    while not stop:
        node, profondeur = a_visiter.pop()
        visites.add(node)
        if node._plateau.final():
            stop = True
        elif (profondeur < limite_profondeur):
            for action in node._actions:
                try:
                    node_action = Node(action(), node, action)
                    if node_action not in visites and node_action not in a_visiter:
                        a_visiter.append((node_action, profondeur+1))
                except:
                    pass
    return node._solution_rec()

def heuristique(node):
    return 6-np.count_nonzero(node._plateau.cube.vals)

def Astar(start: cb.Plateau):
    "A*"
    node_start = Node(start)
    a_visiter = [(0, node_start)]
    stop = False
    distances = {node_start : 0}
    while not stop and len(a_visiter) > 0:
        n, node = heapq.heappop(a_visiter)
        if node._plateau.final():
            stop = True
        else:
            for action in node._actions:
                try:
                    node_action = Node(action(), node, action)
                    if distances[node] + 1 < distances.get(node_action, np.inf):
                        distances[node_action] = distances[node] + 1
                        heapq.heappush(a_visiter, (distances[node_action] + heuristique(node_action), node_action))
                except:
                    pass
    return node._solution_rec()


if __name__ == "__main__":
    
    p = cb.Plateau()
    
    p = p.droite()
    solution_largeur = recherche_largeur(p)
    print(solution_largeur)
    solution_profondeur_bornee = recherche_profondeur_bornee(p)
    print(solution_profondeur_bornee)
    solution_astar = Astar(p)
    print(solution_astar)
    print ("--------------------")
    p = p.droite()
    solution_largeur = recherche_largeur(p)
    print(solution_largeur)
    solution_profondeur_bornee = recherche_profondeur_bornee(p)
    print(solution_profondeur_bornee)
    solution_astar = Astar(p)
    print(solution_astar)
