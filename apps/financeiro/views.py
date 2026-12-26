from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView

from apps.pacientes.models import Atendimento

from .services import resumo_financeiro


class LancamentosView(LoginRequiredMixin, ListView):
    template_name = "financeiro/lancamentos.html"
    context_object_name = "atendimentos"
    paginate_by = 25

    def get_queryset(self):
        queryset = Atendimento.objects.select_related("paciente")
        situacao = self.request.GET.get("situacao")
        if situacao == "pendente":
            queryset = queryset.filter(pago=False)
        elif situacao == "pago":
            queryset = queryset.filter(pago=True)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["resumo"] = resumo_financeiro()
        context["situacao_atual"] = self.request.GET.get("situacao", "")
        return context
