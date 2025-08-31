from typing import Dict, Iterable, List, Optional
from dataclasses import dataclass

from logical_business.streaming_pricing import StreamingPricingService, SelectedPlan

@dataclass
class SavingSuggestion:
    description: str
    potential_saving_q: float

@dataclass
class GeneralSaving:
    description_key: str  # clave para language.py
    potential_saving_q: float
    detail: Optional[str] = None  # para incluir el nombre del servicio o gasto

class SavingAdvisor:
    """
    Servicio que genera sugerencias de ahorro basadas en:
    - Suscripciones de streaming
    - Microgastos recurrentes (café, snacks, delivery, comida rápida, apps, entretenimiento, compras impulsivas)
    - Gastos hormiga generales
    """

    def __init__(self, pricing_service: StreamingPricingService) -> None:
        self._pricing_service = pricing_service

    def _internal_subscription_suggestions(self, selections: Iterable[SelectedPlan]) -> List[GeneralSaving]:
        """
        Retorna sugerencias individuales por servicio de streaming.
        """
        results: List[GeneralSaving] = []
        for s in selections:
            monthly_q = self._pricing_service.resolve_monthly_gtq(
                service_id=s.service_id,
                plan_id=s.plan_id,
                user_price_override=s.user_price_override,
                user_currency_override=s.user_currency_override,
            )
            results.append(GeneralSaving(
                description_key="saving_streaming_individual",
                potential_saving_q=round(monthly_q, 2),
                detail=s.service_id
            ))
        return results

    def suggest_streaming_savings(self, selections: Iterable[SelectedPlan]) -> List[GeneralSaving]:
        return self._internal_subscription_suggestions(selections)

    def suggest_microexpense_savings(self, expense_summary: Dict[str, float], report_type: str = "general", threshold_q: float = 200.0) -> List[GeneralSaving]:
        """
        Sugiere reducir microgastos según el tipo de reporte que el usuario elija desde el GUI.
        """
        results: List[GeneralSaving] = []
        micro_total = expense_summary.get("total_microexpenses", 0.0)
        if micro_total <= threshold_q:
            return results

        if report_type == "general":
            results.append(GeneralSaving(description_key="saving_microgeneral", potential_saving_q=round(micro_total * 0.40, 2)))
        elif report_type == "coffee_snacks":
            results.append(GeneralSaving(description_key="saving_coffee_snacks", potential_saving_q=round(micro_total * 0.10, 2)))
        elif report_type == "delivery":
            results.append(GeneralSaving(description_key="saving_delivery", potential_saving_q=round(micro_total * 0.15, 2)))
        elif report_type == "fast_food":
            results.append(GeneralSaving(description_key="saving_fast_food", potential_saving_q=round(micro_total * 0.20, 2)))
        elif report_type == "apps_games":
            results.append(GeneralSaving(description_key="saving_apps_games", potential_saving_q=round(micro_total * 0.15, 2)))
        elif report_type == "entertainment":
            results.append(GeneralSaving(description_key="saving_entertainment", potential_saving_q=round(micro_total * 0.20, 2)))
        elif report_type == "impulse_shopping":
            results.append(GeneralSaving(description_key="saving_impulse_shopping", potential_saving_q=round(micro_total * 0.30, 2)))
        else:
            results.append(GeneralSaving(description_key="saving_microgeneral", potential_saving_q=round(micro_total * 0.40, 2)))

        return results

    def suggest_total_savings(self, selections: Iterable[SelectedPlan], expense_summary: Dict[str, float], report_type: Optional[str] = None) -> List[GeneralSaving]:
        """
        Genera un resumen final de ahorros combinados.
        """
        results: List[GeneralSaving] = []
        # sugerencias individuales de streaming
        results.extend(self.suggest_streaming_savings(selections))
        # sugerencias de microgastos
        if report_type:
            results.extend(self.suggest_microexpense_savings(expense_summary, report_type=report_type))
        else:
            results.extend(self.suggest_microexpense_savings(expense_summary, report_type="general"))
        return results

    def suggest_full_microexpense_cut(self, expense_summary: Dict[str, float]) -> GeneralSaving:
        """
        Calcula el ahorro total si el usuario eliminara completamente todos los microgastos.
        """
        micro_total = expense_summary.get("total_microexpenses", 0.0)
        return GeneralSaving(
            description_key="saving_full_microcut",
            potential_saving_q=round(micro_total, 2)
        )