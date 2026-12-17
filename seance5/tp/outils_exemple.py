"""Exemple de module personnel — séance 5."""

def total_velos(stations):
    """Calcule le total des disponibilités de la collection reçue."""
    total = 0
    for station in stations:
        total = total + station["velos"]
    return total
