"""Prepares the training data: a placeholder for the demonstration."""


def bmi(weight_kg: float, height_m: float) -> float:
    """Body mass index from weight in kilograms and height in metres."""
    return weight_kg / height_m**2
