import math
import cmath


def equation_second_degre_simple(a, b, c):
    """
    Version simplifiée avec gestion des cas particuliers
    """
    if a == 0:
        if b == 0:
            if c == 0:
                return "Équation indéterminée (0=0)"
            else:
                return "Aucune solution (équation impossible)"
        else:
            x = -c / b
            return f"Équation du premier degré : x = {x}"
    
    # Calcul du discriminant
    delta = b**2 - 4*a*c
    
    if delta > 0:
        # Solutions réelles
        x1 = (-b - math.sqrt(delta)) / (2*a)
        x2 = (-b + math.sqrt(delta)) / (2*a)
        return x1, x2
    
    elif delta == 0:
        # Solution réelle double
        x = -b / (2*a)
        return x

    else:
        # Solutions complexes
        x1 = (-b - cmath.sqrt(delta)) / (2*a)
        x2 = (-b + cmath.sqrt(delta)) / (2*a)
        return x1, x2