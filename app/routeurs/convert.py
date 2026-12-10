from fastapi import APIRouter

from app.outils.convert import celsius_fahrenheit, euros_devise, km_miles

router = APIRouter()


@router.get("/celsius_fahrenheit/{celsius}")
def route_celsius_fahrenheit(celsius: float):
    return {"celsius": celsius, "fahrenheit": celsius_fahrenheit(celsius)}


@router.get("/km_miles/{km}")
def route_km_miles(km: float):
    return {"km": km, "miles": km_miles(km)}


@router.get("/euros_devise/{montant}/{devise}")
def route_euros_devise(montant: float, devise: str):
    return {
        "montant": montant,
        "devise": devise.upper(),
        "resultat": euros_devise(montant, devise),
    }
