from __future__ import annotations
from collections.abc import Callable
from collections import Counter
import csv
import math
import random
import numpy as np
import matplotlib.pyplot as plt

def is_float(string):
    try:
        float(string)
        return True
    except ValueError:
        return False

class Dataset:
    """ A simple class for data sets. It contains 
    a list of examples (x,y) where x is a data point and y is a class (target).
    We have the following attributes: 
    - size: the number of records
    - data: a list of lists of floats, point coordinates, aka x
    - target: a list of str, classes, aka y.
    - ind_iter: the index of the iteration over the data set."""
    def __init__(self) -> None:
        pass

    def load(self, filename: str) -> None:
        """loads a file. We assume that the file is well formatted, i.e. 
        all lines contain the same number of floats, terminated by a str in a CSV file. """
        with open(filename) as f:
            self.data = []
            self.target = []
            for line in f:
                vec = []
                for v in line.strip().split(","):
                    if is_float(v):
                        vec.append(float(v))
                    else:
                        self.target.append(v)
                self.data.append(vec)
            self.size = len(self.data)

    def from_data(self, dataset: Dataset, indexes: list[int]) -> None:
        """loads data from another dataset. Not optimal, It duplicate records!
        The data and target values at the indexes are inserted in this data set.
        """
        pass

    def split(self, prop: float=0.75, seed: int=0) -> tuple[Dataset, Dataset]:
        """Splits a data set in 2 parts and returns a couple of datasets d1, d2 
        where the size of d1 is prop times the size of the current data set"""
        d1, d2 = Dataset(), Dataset()

        d1.size = int(prop * self.size)
        d2.size = int(self.size - d1.size)

        random.seed(seed)
        indices = [i for i in range(self.size)]
        random.shuffle(indices)

        d1.data = []
        d1.target = []
        for i in range(d1.size):
            d1.data.append(self.data[indices[i]])
            d1.target.append(self.target[indices[i]])

        d2.data = []
        d2.target = []
        for i in range(d2.size):
            d2.data.append(self.data[indices[d1.size+i]])
            d2.target.append(self.target[indices[d1.size+i]])
        
        return d1, d2

    def __iter__(self) -> Dataset:
        """The iterator definition. It will give all couples (x, y) in the data set"""
        # initialization of the index needed to enumerate all couples
        self.ind_iter = 0
        return self

    def __next__(self) -> tuple[list[float], str]:
        """next outputs the next couple (x,y) """
        ind = self.ind_iter
        self.ind_iter += 1
        if ind >= self.size:
            raise StopIteration
        return self.data[ind], self.target[ind]
    
    def sort(self, start: int, end: int, attribute: int) -> int:
        if (end-start > 1):
            pivot = self.tab[start][attribute]
            dg = start+1
            for i in range(start+1, end):
                if self.tab[i][attribute] < pivot:
                    self.tab[dg], self.tab[i] = self.tab[i], self.tab[dg]
                    dg += 1
            self.tab[start], self.tab[dg-1] = self.tab[dg-1], self.tab[start]
            self.sort(start, dg-1, attribute)
            self.sort(dg, end, attribute)

    def __str__(self) -> str:
        """ A string representation of the data set"""
        res = ""
        if self.size < 10:
            for ind in range(self.size):
                str_data = ", ".join([str(j) for j in self.data[ind]])
                res = res + f"{str(ind)}: {str_data}, {str(self.target[ind])}\n"
        else:
            for ind in range(5):
                str_data = ", ".join([str(j) for j in self.data[ind]])
                res = res + f"{str(ind)}: {str_data}, {str(self.target[ind])}\n"
            res += "...\n"
            for ind in range(self.size-5, self.size):
                str_data = ", ".join([str(j) for j in self.data[ind]])
                res = res + f"{str(ind)}: {str_data}, {str(self.target[ind])}\n"
        return res


def euclidean_distance(x1:list[float], x2: list[float]) -> float:
    """Compute the Euclidean distance between 2 points"""
    return math.sqrt(sum([(x2[i] - x1[i])**2 for i in range(len(x1))]))


class Node:
    def __init__(self, point, sag = None, sad = None):
        self.point = point
        self.sag = sag
        self.sad = sad

class Kdtree:
    
    def __init__(self, dataset: Dataset,
                 distance: Callable[[list[float], list[float]], float]= euclidean_distance,
                 k: int=3) -> None:
        self.dataset = dataset
        self.distance = distance
        self.k = k
        self.tree = None

    def build(self, debut, fin, profondeur = 0):
        if fin-debut == 1:
            return None
        
        axe = profondeur % self.k
        self.dataset.sort(debut, fin, axe)
        m = (debut+fin)//2
        pointM = self.dataset.data[m]

        noeud = Node(pointM,
                     self.build(debut, m, profondeur+1),
                     self.build(m+1, fin, profondeur+1))
        return noeud


