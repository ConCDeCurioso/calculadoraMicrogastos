from typing import Dict, Iterable, List, Optional
from dataclasses import dataclass
from logical_business.streaming_catalog import CATALOG, Service, Plan

@dataclass(frozen=True)
class SelectedPlan:
    service_id: str
    plan_id: Optional[str]  # puede ser None si se ingresa monto manual
    user_price_override: Optional[float] = None  # precio que ingrese el usuario (opcional)
    user_currency_override: Optional[str] = None # 'USD' o 'GTQ' si aplica override

class StreamingPricingService:
    """
    Servicio para:
    - listar servicios y planes
    - resolver precio mensual y convertir moneda
    - sumar costos y producir mensajes para reportes
    """

    def __init__(self, usd_to_gtq_rate: float = 7.80) -> None:
        """
        Args:
            usd_to_gtq_rate: tipo de cambio a usar para convertir USD->GTQ.
                             La GUI puede permitir que el usuario lo ajuste.
        """
        if usd_to_gtq_rate <= 0:
            raise ValueError("usd_to_gtq_rate must be > 0.")
        self._fx = usd_to_gtq_rate

    # -------- helpers de catálogo --------
    def list_services(self) -> List[Service]:
        return list(CATALOG.values())

    def get_service(self, service_id: str) -> Service:
        if service_id not in CATALOG:
            raise KeyError(f"Unknown service_id: {service_id}")
        return CATALOG[service_id]

    def list_plans(self, service_id: str) -> List[Plan]:
        return list(self.get_service(service_id).plans)

    # -------- lógica de precios / normalización --------
    def _convert_to_gtq(self, amount: float, currency: str) -> float:
        currency = currency.upper()
        if currency == "GTQ":
            return amount
        if currency == "USD":
            return round(amount * self._fx, 2)
        raise ValueError(f"Unsupported currency: {currency}")

    def _normalize_to_monthly(self, amount: float, period: str) -> float:
        period = period.lower()
        if period == "monthly":
            return amount
        if period == "annual":
            # anual → cuota mensual equivalente (12 meses)
            return round(amount / 12.0, 2)
        raise ValueError(f"Unsupported period: {period}")

    def resolve_monthly_gtq(self, service_id: str, plan_id: Optional[str],
                            user_price_override: Optional[float] = None,
                            user_currency_override: Optional[str] = None) -> float:
        """
        Devuelve costo mensual en GTQ para el plan/servicio indicado.
        Si el usuario da override manual, usamos ese valor.
        """
        service = self.get_service(service_id)

        plan = None
        if plan_id:
            plan = next((p for p in service.plans if p.plan_id == plan_id), None)
            if plan is None:
                raise KeyError(f"Unknown plan_id '{plan_id}' for service '{service_id}'.")

        # Permitir override manual
        if user_price_override is not None:
            amount = float(user_price_override)
            currency = (user_currency_override or (plan.currency if plan else service.currency_mode)).upper()
            monthly = self._normalize_to_monthly(amount, plan.period if plan else "monthly")
            return self._convert_to_gtq(monthly, currency)

        # Si no hay override, usamos el plan oficial
        if plan is None:
            raise ValueError(f"A plan_id or user_price_override must be provided for service '{service_id}'.")

        amount = plan.price
        currency = plan.currency
        monthly = self._normalize_to_monthly(amount, plan.period)
        return self._convert_to_gtq(monthly, currency)

    def summarize_selection(self, selections: Iterable[SelectedPlan]) -> Dict[str, float]:
        """
        Suma el costo mensual total en GTQ para una lista de suscripciones seleccionadas.
        Returns:
            dict con:
                - 'total_monthly_q'
        """
        total_q = 0.0
        for s in selections:
            total_q += self.resolve_monthly_gtq(
                service_id=s.service_id,
                plan_id=s.plan_id,
                user_price_override=s.user_price_override,
                user_currency_override=s.user_currency_override,
            )
        return {"total_monthly_q": round(total_q, 2)}
