from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView

from .services import dados_painel


class InicioView(LoginRequiredMixin, TemplateView):
    template_name = "painel/inicio.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(dados_painel())
        return context
