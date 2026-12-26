from decimal import Decimal

from django.db.models import Case, DecimalField, F, Sum, Value, When

from apps.pacientes.models import Atendimento


def resumo_financeiro():
    valor_liquido = F("valor") - F("desconto")
    totais = Atendimento.objects.aggregate(
        faturado=Sum(valor_liquido),
        pendente=Sum(
            Case(
                When(pago=False, then=valor_liquido),
                default=Value(0),
                output_field=DecimalField(max_digits=11, decimal_places=2),
            )
        ),
    )
    faturado = totais["faturado"] or Decimal("0.00")
    pendente = totais["pendente"] or Decimal("0.00")
    return {
        "faturado": faturado,
        "recebido": faturado - pendente,
        "pendente": pendente,
    }
