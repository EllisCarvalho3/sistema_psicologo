from django.utils import timezone

from apps.financeiro.services import resumo_financeiro
from apps.pacientes.models import Atendimento, Paciente


def dados_painel():
    hoje = timezone.localdate()
    return {
        "total_pacientes": Paciente.objects.filter(ativo=True).count(),
        "atendimentos_hoje": Atendimento.objects.filter(data_hora__date=hoje).count(),
        "atendimentos_recentes": Atendimento.objects.select_related("paciente")[:5],
        "resumo": resumo_financeiro(),
    }
