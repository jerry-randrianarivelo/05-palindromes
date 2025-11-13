"""Module pour vérifier les palindromes."""

#### Fonction secondaire


def ispalindrome(p):
    '''
    Vérifie si une chaîne de caractères est un palindrome.
    Args: p (str): chaîne de caractères à vérifier
    Returns: bool: True si p est un palindrome, False sinon
    '''
    table = str.maketrans(
        "àâäéèêëïîôöùûüœæçÀÂÄÉÈÊËÏÎÔÖÙÛÜŒÆÇ",
        "aaaeeeeiioouuuoecaaaeeeeiioouuuoec"
    )
    p = p.translate(table).lower()
    # Supprimer espaces, tirets, virgules, points, etc.
    p = ''.join(c for c in p if c.isalnum())
    if p==p[::-1]:
        return True

    return False

#### Fonction principale


def main():
    """Fonction principale pour tester les palindromes."""
    # vos appels à la fonction secondaire ici

    for s in ["radar", "kayak", "level", "rotor", "civique", "deifie"]:
        print(s, ispalindrome(s))


if __name__ == "__main__":
    main()
