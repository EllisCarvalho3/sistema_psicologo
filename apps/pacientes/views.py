from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.shortcuts import get_object_or_404
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, DetailView, ListView, UpdateView

from .forms import AtendimentoForm, PacienteForm
from .models import Atendimento, Paciente


class ListaPacientesView(LoginRequiredMixin, ListView):
    model = Paciente
    template_name = "pacientes/lista.html"
    context_object_name = "pacientes"
    paginate_by = 25

    def get_queryset(self):
        queryset = super().get_queryset()
        busca = self.request.GET.get("busca", "").strip()
        if busca:
            queryset = queryset.filter(
                Q(nome__icontains=busca)
                | Q(email__icontains=busca)
                | Q(telefone__icontains=busca)
            )
        return queryset


class DetalhePacienteView(LoginRequiredMixin, DetailView):
    model = Paciente
    template_name = "pacientes/detalhe.html"
    context_object_name = "paciente"

    def get_queryset(self):
        return super().get_queryset().prefetch_related("atendimentos")


class CriarPacienteView(LoginRequiredMixin, CreateView):
    model = Paciente
    form_class = PacienteForm
    template_name = "pacientes/formulario.html"
    success_url = reverse_lazy("pacientes:lista")

    def form_valid(self, form):
        messages.success(self.request, "Paciente cadastrado.")
        return super().form_valid(form)


class EditarPacienteView(LoginRequiredMixin, UpdateView):
    model = Paciente
    form_class = PacienteForm
    template_name = "pacientes/formulario.html"

    def get_success_url(self):
        return reverse("pacientes:detalhe", kwargs={"pk": self.object.pk})

    def form_valid(self, form):
        messages.success(self.request, "Cadastro atualizado.")
        return super().form_valid(form)


class CriarAtendimentoView(LoginRequiredMixin, CreateView):
    model = Atendimento
    form_class = AtendimentoForm
    template_name = "pacientes/formulario_atendimento.html"

    def dispatch(self, request, *args, **kwargs):
        self.paciente = get_object_or_404(Paciente, pk=kwargs["paciente_pk"])
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.paciente = self.paciente
        messages.success(self.request, "Atendimento registrado.")
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("pacientes:detalhe", kwargs={"pk": self.paciente.pk})

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["paciente"] = self.paciente
        return context


class EditarAtendimentoView(LoginRequiredMixin, UpdateView):
    model = Atendimento
    form_class = AtendimentoForm
    template_name = "pacientes/formulario_atendimento.html"
    context_object_name = "atendimento"

    def get_success_url(self):
        return reverse(
            "pacientes:detalhe",
            kwargs={"pk": self.object.paciente_id},
        )

    def form_valid(self, form):
        messages.success(self.request, "Atendimento atualizado.")
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["paciente"] = self.object.paciente
        return context
