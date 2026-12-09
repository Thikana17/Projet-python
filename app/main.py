from fastapi import FastAPI, HTTPException

from app.conversion import km_miles
from app.outils.math import pgcd
from app.outils.math import factorielle
from app.conversion import euros_devise
from app.outils.math import est_premier, factorielle, pgcd
from app.outils.validation import code_postal, email_valide, mdp_robuste

app = FastAPI(title="Mini API")


@app.get("/sante")
def route_sante():
    return {"statut": "API active"}

@app.get("/km_miles/{km}")
def route_km_miles(km: float):
    try:
        return {"km": km, "resultat": km_miles(km)}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e)) 


    
@app.get("/est_premier/{n}")
def route_est_premier(n: int):
    try:
        return {"n": n, "resultat": est_premier(n)}
    except ValueError as e:
        raise HTTPException(400, detail=str(e))
@app.get("/euros_devise/{euros}")
def route_euros_devise(euros: float):
    try:
        return {"euros": euros, "resultat": euros_devise(euros)}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
@app.get("/pgcd/{a}/{b}")
def route_pgcd(a: int, b: int):
    try:
        return {"a": a, "b": b, "resultat": pgcd(a, b)}
    except ValueError as e:
        raise HTTPException(400, detail=str(e))

@app.get("/factorielle/{n}")
def route_factorielle(n: int):
    try:
        return {"n": n, "resultat": factorielle(n)}
    except ValueError as e:
        raise HTTPException(400, detail=str(e))


@app.get("/validation/email/{email}")
def route_validation_email(email: str):
    try:
        return {"email": email, "valide": email_valide(email)}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/validation/mdp/{mdp}")
def route_validation_mdp(mdp: str):
    try:
        return {"mdp": mdp, "valide": mdp_robuste(mdp)}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/validation/code-postal/{cp}")
def route_validation_code_postal(cp: str):
    try:
        return {"cp": cp, "valide": code_postal(cp)}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
