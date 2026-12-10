def email_valide(email: str) -> bool:
    if " " in email or ".." in email or email.count("@") != 1:
        return False
    local, domaine = email.split("@")
    if not local or "." not in domaine or domaine.startswith("."):
        return False
    nom, _, extension = domaine.rpartition(".")
    return bool(nom) and len(extension) >= 2


def code_postal(code: str) -> bool:
    return len(code) == 5 and code.isascii() and code.isdigit()


def mdp_robuste(mdp: str) -> bool:
    """Vrai si le mot de passe fait au moins 8 caractères et contient
    une minuscule, une majuscule, un chiffre et un caractère spécial.

    Caractère spécial : tout caractère qui n'est ni une lettre ni un chiffre
    (ponctuation, symbole, espace). Les lettres accentuées comptent comme
    des lettres.
    """
    if len(mdp) < 8:
        return False
    a_minuscule = False
    a_majuscule = False
    a_chiffre = False
    a_special = False
    for c in mdp:
        if c.islower():
            a_minuscule = True
        elif c.isupper():
            a_majuscule = True
        elif c.isdigit():
            a_chiffre = True
        elif not c.isalnum():
            a_special = True
    return a_minuscule and a_majuscule and a_chiffre and a_special
