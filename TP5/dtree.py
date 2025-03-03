from typing import Optional


class DatasetException(BaseException):
    pass


def gini(nb_total: int, nb: int) -> float:
    """computes the gini score for the binary case.
    calcule le score de gini pour un échantillon contenant nb_total
    éléments dont nb sont de classe 1 et le reste de classe 0.
    """
    if nb_total == 0:
        return 0
    p = nb/nb_total
    return 2 * p * (1 - p)


class Dataset:
    def load(self, filename: str) -> None:
        """loads a file, containing a comma separated list of values. 
        The first line contains the column names. All other values are binary : 0 or 1. 
        Raises an DatasetException if the format in incorrect """
        with open(filename) as f:
            self.columns = [v.strip() for v in f.readline().strip().split(',')]
            self.attributes = set(range(len(self.columns)-1))
            n = len(self.columns)
            self.data = []
            for line in f:
                vec = []
                for v in line.strip().split(","):
                    v = v.strip()
                    if v.isdigit():
                        v = int(v)
                    vec.append(v)
                if len(vec) != n:
                    raise DatasetException("Incorrect line", line, self.columns, vec)
                self.data.append(vec)
    
    def __repr__(self):
        res = ""
        for l in self.data:
            res += str(l) + "\n"
        return res


class BinaryDataset(Dataset):
    """ a matrix of binary values represented as 0 and 1 
      columns is the list of column names
      attributes is the set of column indexes
    """
    def load(self, filename: str) -> None:
        """loads a file, containing a comma separated list of values. 
        The first line contains the column names. All other values are binary : 0 or 1. 
        Raises an DatasetException if the format in incorrect """
        with open(filename) as f:
            self.columns = [v.strip() for v in f.readline().strip().split(',')]
            self.attributes = set(range(len(self.columns)-1))
            n = len(self.columns)
            self.data = []
            for line in f:
                vec = []
                for v in line.strip().split(","):
                    v = int(v)
                    if v==0 or v==1:
                        vec.append(v)
                if len(vec) != n:
                    raise DatasetException("Incorrect line", line, self.columns, vec)
                self.data.append(vec)

    def sort(self, start: int, end: int, attribute: int) -> int:
        """puts all samples such that attributes is 0 before all samples such that attribute is 1, 
        between start and end. Returns the index where we find the latest 0"""
        last_0 = start
        for i in range(start, end):
            if self.data[i][attribute] == 0:
                self.data[i], self.data[last_0] = self.data[last_0], self.data[i]
                last_0 += 1
        return last_0

    def get_nb_pos(self, a: int, start: int, end: int) -> tuple[int, int, int]:
        """ returns the number of samples between start and end 
            - with target 1 and attribute a=0 and 
            - with target 1 and attribute a=1 and 
            - with attribute a = 1 """
        nb_target1_attribute1 = 0
        nb_target1_attribute0 = 0
        nb_attribute1 = 0
        for i in range(start, end):
            if self.data[i][-1] == 1:
                if self.data[i][a] == 1:
                    nb_target1_attribute1 += 1
                else:
                    nb_target1_attribute0 += 1
            if self.data[i][a] == 1:
                nb_attribute1 += 1
        return nb_target1_attribute1, nb_target1_attribute0, nb_attribute1

    def majority(self, start: int, end: int) -> int:
        """ returns the majority class of samples between start and end  """
        pa, pna, a = self.get_nb_pos(-1, start, end)
        if a > end-start-a:
            return 1
        else :
            return 0

    def same_class(self, start: int, end: int) -> bool:
        """returns True iff all the samples are of the same class between start and end"""
        same = True
        v = self.data[start][-1]
        for i in range(start+1, end):
            if self.data[i][-1] != v:
                same = False
                break
        return same

def One_hot_encoding(data: Dataset, attribute: int) -> BinaryDataset:
    
    res = BinaryDataset()
    
    values = []
    for i in range(len(data.data)):
        val = data.data[i][attribute]
        if val not in values:
            values.append(val)
    
    res.columns = data.columns[:attribute] + [data.columns[attribute] + "_" + val for val in values] + data.columns[attribute+1:]
    
    res.attributes = set([i for i in range(len(res.columns)-1)])

    res.data = [data.data[i][:attribute] + [1 if data.data[i][attribute] == val else 0 for val in values] + data.data[i][attribute+1:] for i in range(len(data.data))] 

    return res


class Node:

    def __init__(self, dataset: Dataset,
                 start: Optional[int] = 0,
                 end: Optional[int] = None,
                 attributes: Optional[set[int]] = None,
                 level: Optional[int] = None) -> None:
        """attributes est un ensemble d'indices, ce constructeur en fait une copie.
        En effet attributes est un set, donc un mutable. L'instance pourra modifier cet ensemble. 
        Et donc l'ensemble doit être spécifique à ce noeud et non partagé avec les autres noeuds 
        (ce qui pourrait être le cas si aucune copie n'est effectuée)
        """
        self.dataset = dataset
        if start is None:
            self.start = 0
        else:
            self.start = start
        if end is None:
            self.end = len(dataset.data)
        else:
            self.end = end
        if attributes:
            self.attributes = attributes.copy()
        else:
            self.attributes = dataset.attributes.copy()
        if level is None:
            self.level = 1
        else:
            self.level = level
        
    def score_gini(self, attribute: int) -> float:
        """ computes the gini score for the dataset and attribute as 
        P[x_a=1]Gini(P[y=1|x_a=1]) + P[x_a=0]Gini(P[y=1|x_a=0])
        """
        pa, pna, a = self.dataset.get_nb_pos(attribute, self.start, self.end)
        nb = self.end - self.start
        return a/nb * gini(a, pa) + (1-a/nb) * gini(nb-a, pna)

    def set_best_attribute(self) -> None:
        """ computes the best attribute """
        att_mini = -1
        mini = 2
        for a in range(len(self.attributes)):
            score_gini_a = self.score_gini(a)
            if score_gini_a < mini:
                mini = score_gini_a
                att_mini = a
        self.best_attribute = att_mini

    def build_tree(self, max_level: Optional[int] = None) -> None:
        if self.dataset.same_class(self.start, self.end) or len(self.attributes) == 0:
            self.label = self.dataset.majority(self.start, self.end)
            return None
        
        self.set_best_attribute()
        n = self.dataset.sort(self.start, self.end, self.best_attribute)

        if self.level == max_level or n == self.start or n == self.end:
            self.label = self.dataset.majority(self.start, self.end)
            return None
        
        self.label = self.dataset.majority(self.start, self.end)
        self.tree0 = Node(self.dataset, start=self.start, end=n, attributes=self.attributes.copy().remove(self.best_attribute), level=self.level+1)
        self.tree0.build_tree(max_level)
        self.tree1 = Node(self.dataset, start=n, end=self.end, attributes=self.attributes.copy().remove(self.best_attribute), level=self.level+1)
        self.tree1.build_tree(max_level)

    def __str__(self) -> str:
        try:
            return "x_{}=0? (classe {}):\n{}{}\n{}{}".format(self.best_attribute,
                                                             self.label,
                                                             "  " * self.level,
                                                             self.tree0,
                                                             "  " * self.level,
                                                             self.tree1)
        except AttributeError:
            return "{}: classe {}".format(" " * self.level,
                                   self.label)


def dtree(filename: str) -> Node:
    dataset = BinaryDataset()
    dataset.load(filename)
    n = Node(dataset)
    n.build_tree()
    return n


    
if __name__ == "__main__":
    d = BinaryDataset()
    d.load("test_large.data")
    n = Node(d)
    n.build_tree()
    print(n)
    print(d)

    d2 = Dataset()
    d2.load("test_ohe.data")
    d2 = One_hot_encoding(d2, 1)
    print(d2.columns)
    print(d2)

    d3 = Dataset()
    d3.load("test_ohe_large.data")
    d3 = One_hot_encoding(d3, 1)
    print(d3.columns)
    print(d3)