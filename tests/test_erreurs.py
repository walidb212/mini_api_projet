import json

from fastapi.exceptions import RequestValidationError

from app.erreurs import requete_invalide, valeur_invalide


def test_valeur_invalide_renvoie_400():
    reponse = valeur_invalide(None, ValueError("entrée invalide"))
    assert reponse.status_code == 400


def test_valeur_invalide_renvoie_le_message():
    reponse = valeur_invalide(None, ValueError("entrée invalide"))
    assert json.loads(reponse.body) == {"detail": "entrée invalide"}


def test_requete_invalide_ne_recopie_pas_la_valeur():
    erreur = {"type": "string_type", "loc": ("body", "mdp"), "msg": "Input should be a valid string", "input": 12345678}
    reponse = requete_invalide(None, RequestValidationError([erreur]))
    assert reponse.status_code == 422
    assert json.loads(reponse.body) == {"detail": [{"loc": ["body", "mdp"], "msg": "Input should be a valid string"}]}
