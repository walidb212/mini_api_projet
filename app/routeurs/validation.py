from fastapi import APIRouter
from pydantic import BaseModel

from app.outils.validation import code_postal, email_valide, mdp_robuste

router = APIRouter()


class MotDePasse(BaseModel):
    mdp: str


@router.get("/email_valide/{email}")
def route_email_valide(email: str):
    return {"email": email, "valide": email_valide(email)}


@router.get("/code_postal/{code}")
def route_code_postal(code: str):
    return {"code": code, "valide": code_postal(code)}


@router.post("/mdp_robuste")
def route_mdp_robuste(corps: MotDePasse):
    # Le mot de passe n'est jamais renvoyé dans la réponse.
    return {"robuste": mdp_robuste(corps.mdp)}
