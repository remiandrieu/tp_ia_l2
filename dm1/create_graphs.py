import networkx as nx
import matplotlib.pyplot as plt
from typing import Union
from collections import deque
import numpy as np

# Fichiers de graphes sont ici : https://people.math.sc.edu/Burkardt/datasets/cities/cities.html


def create_graph(filename, limit=None):
    G = nx.Graph()
    source = 0 
    nb_nodes = None
    with open(filename) as f:
        for line in f:
            if not line.startswith("#"):
                dists = [int(i) for i in line.strip().split()]
                if nb_nodes == None:
                    nb_nodes = len(dists)
                if len(dists) != nb_nodes:
                    print("erreur", line)
                    continue
                # Je suppose que c'est bon
                for target, dist in enumerate(dists):
                    if source != target and (limit == None or limit > dist):
                        G.add_edge(source, target, weight=dist)
                source += 1
    return G

def coordinates(filename, limit=None):
    res = []
    with open(filename) as f:
        for line in f:
            if not line.startswith("#"):
                co = [float(i) for i in line.strip().split()]
                res.append(co)
    return res

def recherche_largeur(G: nx.Graph, start: int, end: int) -> Union[None, list[int]]:
    """Parcours en profondeur bornee"""
    node_start = start
    a_visiter = deque([node_start])
    visites = set()
    stop = False
    predecesseur = {start : None}
    while not stop:
        node = a_visiter.popleft()
        visites.add(node)
        if node == end:
            stop = True
        else:
            for adj in G.neighbors(node):
                if adj not in visites and adj not in a_visiter:
                    a_visiter.append(adj)
                    predecesseur[adj] = node
    return predecesseur

def recherche_profondeur_bornee(G: nx.Graph, start: int, end: int, limite_profondeur : int = 100) -> Union[None, list[int]]:
    """Parcours en profondeur bornee"""
    node_start = (start, 0)
    a_visiter = deque([node_start])
    visites = set()
    stop = False
    predecesseur = {start : None}
    while not stop:
        node, profondeur = a_visiter.pop()
        visites.add(node)
        if node == end:
            stop = True
        elif (profondeur < limite_profondeur):
            for adj in G.neighbors(node):
                if adj not in visites and adj not in a_visiter:
                    a_visiter.append((adj, profondeur+1))
                    predecesseur[adj] = node
    return predecesseur

def chemin(predecesseur, start, end):
    c = [end]
    while end != start:
        end = predecesseur[end]
        c.append(end)
    return c

def solution_largeur(G, start, end):
    return chemin(recherche_largeur(G, start, end), start, end)

def solution_profondeur_bornee(G, start, end, p=100):
    return chemin(recherche_profondeur_bornee(G, start, end, p), start, end)

class Node:
    def __init__(self, val, pred=None, path_cost=0):
        self.val = val
        self.pred = pred
        self.path_cost = path_cost
        self.depth = 0
        if pred:
            self.depth = pred.depth + 1
    
    def __eq__(self, other):
        return self.val == other.val
    
    def __repr__(self):
        return str(self.val) + " " + str(self.pred.val) + " " + str(self.path_cost)

def heuristique(s, v):
    print(np.linalg.norm(np.array(coordonees[s]) - np.array(coordonees[v])))
    return np.linalg.norm(np.array(coordonees[s]) - np.array(coordonees[v]))

def RBFS(G : nx.Graph, node : Node, goal : Node, f_limit):
    if node == goal:
        return node, 0
    
    successors = [Node(n, node, node.path_cost+1) for n in list(G.neighbors(node.val))]
    if len(successors) == 0:
        return  None, np.inf
    
    for s in successors:
        #print(s)
        s.f = max(s.path_cost + heuristique(s.val, goal.val), node.f)
    
    while True:
        successors.sort(key=lambda x: x.f)
        best = successors[0]

        if best.f > f_limit:
            return None, best.f
        
        if len(successors) > 1:
            alternative = successors[1].f
        else:
            alternative = np.inf
        
        result, best.f = RBFS(G, best, goal, min(f_limit, alternative))

        if result is not None:
            return result, best.f

def chemin_node(node : Node):
    if not isinstance(node, Node):
        return []
    else:
        return [node.val] + chemin_node(node.pred)


if __name__ == '__main__':
    G = create_graph("sgb128_dist.txt", limit=300)
    start = 1
    end = 12
    sol_largeur = solution_largeur(G, start, end)
    sol_profondeur_bornee = solution_profondeur_bornee(G, start, end)

    coordonees = coordinates("sgb128_xy.txt")

    node_start = Node(start)
    node_end = Node(end)
    node_start.f = heuristique(node_start.val, node_end.val)
    result, bestf = RBFS(G, node_start, node_end, np.inf)
    sol_rbfs = chemin_node(result)


    print(sol_profondeur_bornee)
    print(sol_largeur)
    print(sol_rbfs)

    couleurs = {s: "blue" for s in G.nodes()}
    for node in sol_profondeur_bornee:
        couleurs[node] = "pink"
    nx.draw(G, node_color=couleurs.values())
    plt.show()
    nx.write_gml(G, "sgb128_dist-300.gml")