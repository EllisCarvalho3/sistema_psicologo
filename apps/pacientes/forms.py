from django import forms

from .models import Atendimento, Paciente


class PacienteForm(forms.ModelForm):
    class Meta:
        model = Paciente
        fields = ("nome", "email", "telefone", "data_nascimento", "ativo")
        widgets = {
            "data_nascimento": forms.DateInput(attrs={"type": "date"}),
        }


class AtendimentoForm(forms.ModelForm):
    data_hora = forms.DateTimeField(
        input_formats=["%Y-%m-%dT%H:%M"],
        widget=forms.DateTimeInput(
            attrs={"type": "datetime-local"},
            format="%Y-%m-%dT%H:%M",
        ),
    )

    class Meta:
        model = Atendimento
        fields = ("data_hora", "anotacoes", "valor", "desconto", "pago")
        widgets = {
            "anotacoes": forms.Textarea(attrs={"rows": 6}),
        }
