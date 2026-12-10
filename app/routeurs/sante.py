from fastapi import APIRouter

router = APIRouter()


@router.get("/sante")
def route_sante():
    return {"statut": "ok"}
