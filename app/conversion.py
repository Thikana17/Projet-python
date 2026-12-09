def km_miles(km: float) -> float:
    if km < 0:
        raise ValueError("La distance en kilomètres ne peut pas être négative.")
    return km * 0.621371
def euros_devise(euros: float) -> float:
    if euros < 0:
        raise ValueError("Le montant en euros ne peut pas être négatif.")
    return euros * 1.05
