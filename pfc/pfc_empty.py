from enum import Enum
import random
import sys


get_val={'p': 0, 'pierre': 0, 
         'c': 1, 'ciseaux': 1,
         'f': 2, 'feuille': 2
         }
vals = ['Pierre', 'Ciseaux', 'Feuille']

class HistoriqueBase:
    """Une historique qui ne mémorise rien des coups passés et propose 
    un tirage aléatoire uniforme entre les 3 possibilités.
    Elle mémorise le nombre de parties jouées.
    """
    def __init__(self) -> None:
        pass

    def prop_ordi(self) -> int:
        """Retourne une proposition"""
        pass

    def add(self, prop_joueur: int, prop_ordi: int) -> None:
        """mémorise le nombre de parties jouées."""
        pass        

class Historique(HistoriqueBase):
    """On calcule simplement les probabilités de jeu du joueur"""
    def __init__(self, max_length: int=1) -> None:
        """Initialiser la clef, sa longueur 
        et la longueur maximale de l'historique"""
        super().__init__()
        # TODO ! 

    def add(self, prop_joueur: int, prop_ordi: int) -> None:
        """Ajouter un couple de propositions à l'historique et 
        met à jour la clef courante"""
        pass

    def _add_history(self, prop: int) -> None:
        """Mettre à jour l'historique avec le couple de propositions"""
        # shift the key to add the prop: we store histo x prop -> int
        pass

    def _add_to_key(self, prop1:int, prop2:int) -> None:
        """Store couples of propositions encoded as ternary values 
        and mark the older couple with a trailing 1.
        For instance, a play of self.length 2: (2, 1) followed by (0, 1) is encoded
        (0 * 3^0 + 1 * 3^1) + (2 * 3^2 + 1* 3^3) + 1 * 3^4
        Older propositions have higher powers. 
        """
        pass    

    def prop_ordi(self) -> int:
        """Calculer la proposition de la machine considérant l'historique
        Il faut trouver ici la/les proposition/s du joueur qui est la plus fréquente
        selon l'historique puis jouer ce qui va battre cette proposition. 
        En cas d'égalité ou tire au sort."""
        pass


def winner(prop_joueur: int, prop_ordi: int) -> int:
    """ Retourne 0 en cas d'égalité, 1 si la prop_joueur gagne et 2 sinon."""
    if prop_joueur == prop_ordi:
        return 0
    if (prop_joueur + 1) % 3 == prop_ordi :
        return 1
    else:
        return 2

def jeu(histo: Historique, debug: bool=True):
    nb_points = [0, 0]
    while True:
        # Les deux joueurs se prononcent !
        s_prop_joueur = input("Pierre, feuille ou ciseaux ? ").lower()
        prop_joueur = get_val.get(s_prop_joueur, None)
        if prop_joueur is None:
            break
        prop_ordi = histo.prop_ordi()

        # on conserve les choix pour les tours suivants
        histo.add(prop_joueur, prop_ordi)

        # on affiche le match et le résultat
        print("{} contre {} : ".format(vals[prop_joueur], vals[prop_ordi]), end="")

        w = winner(prop_joueur, prop_ordi)
        if w == 0:
            print("Égalité")
        else:
            nb_points[w-1] =nb_points[w-1] + 1
            if w == 1:
                print("Vous gagnez")
            else: 
                print("Vous perdez")
        if debug:
            print(histo.histo)
    print("Score final\n\tVous : {}\n\tOrdi : {}".format(*nb_points))


if __name__ == "__main__":
    jeu(Historique(3), True)
        
        