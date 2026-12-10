from fastapi import APIRouter

from app.outils.texte import compter_voyelles, est_palindrome, inverser

router = APIRouter()


@router.get("/est_palindrome")
def route_est_palindrome(texte: str):
    return {"texte": texte, "est_palindrome": est_palindrome(texte)}


@router.get("/compter_voyelles")
def route_compter_voyelles(texte: str):
    return {"texte": texte, "voyelles": compter_voyelles(texte)}


@router.get("/inverser")
def route_inverser(texte: str):
    return {"texte": texte, "inverse": inverser(texte)}
