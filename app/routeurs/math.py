from fastapi import APIRouter

from app.outils.math import est_premier, factorielle, pgcd

router = APIRouter()


@router.get("/factorielle/{n}")
def route_factorielle(n: int):
    return {"n": n, "factorielle": factorielle(n)}


@router.get("/est_premier/{n}")
def route_est_premier(n: int):
    return {"n": n, "est_premier": est_premier(n)}


@router.get("/pgcd/{a}/{b}")
def route_pgcd(a: int, b: int):
    return {"a": a, "b": b, "pgcd": pgcd(a, b)}
