from django.urls import path

from .views import (
    CriarAtendimentoView,
    CriarPacienteView,
    DetalhePacienteView,
    EditarAtendimentoView,
    EditarPacienteView,
    ListaPacientesView,
)

app_name = "pacientes"

urlpatterns = [
    path("", ListaPacientesView.as_view(), name="lista"),
    path("novo/", CriarPacienteView.as_view(), name="novo"),
    path("<int:pk>/", DetalhePacienteView.as_view(), name="detalhe"),
    path("<int:pk>/editar/", EditarPacienteView.as_view(), name="editar"),
    path(
        "<int:paciente_pk>/atendimentos/novo/",
        CriarAtendimentoView.as_view(),
        name="atendimento_novo",
    ),
    path(
        "atendimentos/<int:pk>/editar/",
        EditarAtendimentoView.as_view(),
        name="atendimento_editar",
    ),
]
