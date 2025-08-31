from dataclasses import dataclass
from typing import Dict, Tuple, Optional

@dataclass(frozen=True)
class Plan:
    plan_id: str
    display_name: str
    price: float
    currency: str  # 'USD' or 'GTQ'
    period: str    # 'monthly' or 'annual'
    notes: Optional[str] = None

@dataclass(frozen=True)
class Service:
    service_id: str
    display_name: str
    currency_mode: str  # 'USD', 'GTQ', or 'MIXED'
    range_only: bool    # True si no hay desglose de planes
    plans: Tuple[Plan, ...]

CATALOG: Dict[str, Service] = {
    # Netflix Guatemala (precios exactos por plan en USD)
    "netflix": Service(
        service_id="netflix",
        display_name="Netflix",
        currency_mode="USD",
        range_only=False,
        plans=(
            Plan("basic_m", "Básico (mensual)", 5.99, "USD", "monthly"),
            Plan("standard_m", "Estándar (mensual)", 8.99, "USD", "monthly"),
            Plan("premium_m", "Premium (mensual)", 12.50, "USD", "monthly"),
        )
    ),

    # Disney+ Guatemala (USD)
    "disney_plus": Service(
        service_id="disney_plus",
        display_name="Disney+",
        currency_mode="USD",
        range_only=False,
        plans=(
            Plan("standard_m", "Standard (mensual)", 10.99, "USD", "monthly"),
            Plan("standard_y", "Standard (anual)", 91.99, "USD", "annual"),
            Plan("premium_m", "Premium (mensual)", 15.99, "USD", "monthly"),
            Plan("premium_y", "Premium (anual)", 133.99, "USD", "annual"),
        )
    ),

    # Spotify Guatemala (USD)
    "spotify": Service(
        service_id="spotify",
        display_name="Spotify",
        currency_mode="USD",
        range_only=False,
        plans=(
            Plan("individual_m", "Individual (mensual)", 6.49, "USD", "monthly"),
            Plan("duo_m", "Duo (mensual)", 7.99, "USD", "monthly"),
            Plan("family_m", "Familiar (mensual)", 9.99, "USD", "monthly"),
        )
    ),

    # Max (HBO Max) Guatemala (GTQ)
    "max": Service(
        service_id="max",
        display_name="Max (HBO Max)",
        currency_mode="GTQ",
        range_only=False,
        plans=(
            Plan("basic_ads_m", "Básico con anuncios (mensual)", 39.90, "GTQ", "monthly"),
            Plan("standard_m", "Estándar (mensual)", 59.90, "GTQ", "monthly"),
            Plan("platinum_m", "Platino (mensual)", 79.90, "GTQ", "monthly"),
            Plan("basic_ads_y", "Básico con anuncios (anual, 12x)", 29.90, "GTQ", "annual", notes="12 pagos de Q29.90 (Q358.80 total)"),
            Plan("standard_y", "Estándar (anual, 12x)", 39.90, "GTQ", "annual", notes="12 pagos de Q39.90 (Q478.80 total)"),
            Plan("platinum_y", "Platino (anual, 12x)", 59.90, "GTQ", "annual", notes="12 pagos de Q59.90 (Q718.80 total)"),
        )
    ),

    # Prime Video Guatemala (GTQ, con planes actualizados)
    "prime_video": Service(
        service_id="prime_video",
        display_name="Prime Video",
        currency_mode="GTQ",
        range_only=False,
        plans=(
            Plan("basic_m", "Prime Video Básico (mensual)", 45.00, "GTQ", "monthly"),
            Plan("no_ads_m", "Prime Video sin anuncios (mensual)", 60.00, "GTQ", "monthly"),
            Plan("premium_m", "Amazon Prime Premium (mensual)", 115.00, "GTQ", "monthly"),
        )
    ),

    # Crunchyroll Guatemala (GTQ, con planes actualizados)
    "crunchyroll": Service(
        service_id="crunchyroll",
        display_name="Crunchyroll",
        currency_mode="GTQ",
        range_only=False,
        plans=(
            Plan("fan_m", "Fan (mensual)", 29.00, "GTQ", "monthly"),
            Plan("megafan_m", "Mega Fan (mensual)", 39.00, "GTQ", "monthly"),
            Plan("megafan_y", "Mega Fan (anual)", 399.00, "GTQ", "annual"),
        )
    ),
}