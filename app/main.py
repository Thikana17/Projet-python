from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.conversion import celsius_fahrenheit, euros_devise, kg_livres, km_miles
from app.erreurs import APIErreurBase
from app.lot import RequeteLot, traiter_lot
from app.outils.math import est_premier, factorielle, pgcd, ppcm
from app.outils.texte import compter_mots, compter_voyelles, est_palindrome, inverser
from app.outils.validation import (
    code_postal,
    email_valide,
    mdp_robuste,
    telephone_valide,
)
from app.reponse import VERSION_API, reponse_erreur, reponse_succes

app = FastAPI(title="Mini API", version=VERSION_API)


@app.exception_handler(StarletteHTTPException)
async def gestionnaire_erreur_http(_request: Request, exc: StarletteHTTPException):
    return reponse_erreur(str(exc.detail), exc.status_code)


@app.exception_handler(RequestValidationError)
async def gestionnaire_erreur_validation(_request: Request, exc: RequestValidationError):
    return reponse_erreur("Paramètre invalide : " + str(exc.errors()[0]["msg"]), 400)


@app.get("/sante")
def route_sante():
    return reponse_succes({"statut": "API active"})


@app.get("/palindrome/{mot}")
def route_palindrome(mot: str):
    try:
        return {"mot": mot, "resultat": est_palindrome(mot)}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/celsius_fahrenheit/{celsius}")
def route_celsius_fahrenheit(celsius: float):
    try:
        return reponse_succes(
            {"celsius": celsius, "fahrenheit": celsius_fahrenheit(celsius)}
        )
    except ValueError as e:
        return reponse_erreur(str(e), 400)


@app.get("/km_miles/{km}")
def route_km_miles(km: float):
    try:
        return reponse_succes({"km": km, "miles": km_miles(km)})
    except ValueError as e:
        return reponse_erreur(str(e), 400)


@app.get("/kg_livres/{kg}")
def route_kg_livres(kg: float):
    try:
        return reponse_succes({"kg": kg, "livres": kg_livres(kg)})
    except ValueError as e:
        return reponse_erreur(str(e), 400)


@app.get("/euros_devise/{euros}")
def route_euros_devise(euros: float):
    try:
        return reponse_succes({"euros": euros, "devise": euros_devise(euros)})
    except ValueError as e:
        return reponse_erreur(str(e), 400)


@app.get("/voyelles")
def route_compter_voyelles(texte: str):
    try:
        return {"texte": texte, "nombre_voyelles": compter_voyelles(texte)}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/inverser")
def route_inverser(texte: str):
    try:
        return {"texte_original": texte, "texte_inverse": inverser(texte)}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/compter_mots")
def route_compter_mots(texte: str):
    try:
        return reponse_succes({"texte": texte, "nombre_mots": compter_mots(texte)})
    except ValueError as e:
        return reponse_erreur(str(e), 400)


@app.get("/est_premier/{n}")
def route_est_premier(n: int):
    try:
        return {"n": n, "resultat": est_premier(n)}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/pgcd/{a}/{b}")
def route_pgcd(a: int, b: int):
    try:
        return {"a": a, "b": b, "resultat": pgcd(a, b)}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/ppcm/{a}/{b}")
def route_ppcm(a: int, b: int):
    try:
        return reponse_succes({"a": a, "b": b, "ppcm": ppcm(a, b)})
    except ValueError as e:
        return reponse_erreur(str(e), 400)


@app.get("/factorielle/{n}")
def route_factorielle(n: int):
    try:
        return {"n": n, "resultat": factorielle(n)}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/validation/email/{email}")
def route_validation_email(email: str):
    try:
        return reponse_succes({"email": email, "valide": email_valide(email)})
    except ValueError as e:
        return reponse_erreur(str(e), 400)


@app.get("/validation/mdp/{mdp}")
def route_validation_mdp(mdp: str):
    try:
        return reponse_succes({"mdp": mdp, "valide": mdp_robuste(mdp)})
    except ValueError as e:
        return reponse_erreur(str(e), 400)


@app.get("/validation/code-postal/{cp}")
def route_validation_code_postal(cp: str):
    try:
        return reponse_succes({"cp": cp, "valide": code_postal(cp)})
    except ValueError as e:
        return reponse_erreur(str(e), 400)


@app.get("/validation/telephone/{numero}")
def route_validation_telephone(numero: str):
    try:
        return reponse_succes({"numero": numero, "valide": telephone_valide(numero)})
    except ValueError as e:
        return reponse_erreur(str(e), 400)


@app.post("/lot")
def route_lot(requete: RequeteLot):
    try:
        resultats = traiter_lot(requete.operation, requete.valeurs)
        return reponse_succes(resultats)
    except APIErreurBase as e:
        return reponse_erreur(str(e), 400)