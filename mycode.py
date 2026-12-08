# mycode.py — version initiale (contient des défauts à trouver)


def division(a: Number, b: Number) -> float:
    """Divise a par b et retourne le résultat.

    Gère la division par zéro et valide les types basiques.
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Les arguments 'a' et 'b' doivent être des nombres.")

    if b == 0:
        raise ValueError("Impossible de diviser par zéro.")

    return a / b


def factorielle(n: int) -> int:
    """Calcule la factorielle de n de manière itérative (recommandé en Python)

    ou récursive sécurisée.
    """
    if not isinstance(n, int):
        raise TypeError("L'argument 'n' doit être un entier.")

    if n < 0:
        raise ValueError("La factorielle n'est pas définie pour les nombres négatifs.")

    # Approche itérative : évite le RecursionError et est plus performante en Python
    resultat = 1
    for i in range(2, n + 1):
        resultat *= i
    return resultat


