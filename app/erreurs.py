from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse


def valeur_invalide(request: Request, exc: ValueError) -> JSONResponse:
    """Transforme une ValueError levée par un outil en réponse 400."""
    return JSONResponse(status_code=400, content={"detail": str(exc)})


def requete_invalide(request: Request, exc: RequestValidationError) -> JSONResponse:
    """Renvoie la 422 de FastAPI sans recopier la valeur reçue.

    Par défaut FastAPI renvoie le champ "input" : un mot de passe mal formé
    se retrouverait dans la réponse d'erreur.
    """
    erreurs = []
    for erreur in exc.errors():
        erreurs.append({"loc": erreur["loc"], "msg": erreur["msg"]})
    return JSONResponse(status_code=422, content={"detail": erreurs})
