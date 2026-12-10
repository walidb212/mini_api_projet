from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError

from app.erreurs import requete_invalide, valeur_invalide
from app.routeurs import convert, math, sante, texte, validation

app = FastAPI(title="Mini API")
app.add_exception_handler(ValueError, valeur_invalide)
app.add_exception_handler(RequestValidationError, requete_invalide)

app.include_router(sante.router)
app.include_router(math.router)
app.include_router(convert.router)
app.include_router(texte.router)
app.include_router(validation.router)
