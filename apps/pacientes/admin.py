from django.contrib import admin

from .models import Atendimento, Paciente


class AtendimentoInline(admin.TabularInline):
    model = Atendimento
    extra = 0


@admin.register(Paciente)
class PacienteAdmin(admin.ModelAdmin):
    list_display = ("nome", "telefone", "email", "ativo")
    list_filter = ("ativo",)
    search_fields = ("nome", "telefone", "email")
    inlines = [AtendimentoInline]


@admin.register(Atendimento)
class AtendimentoAdmin(admin.ModelAdmin):
    list_display = ("paciente", "data_hora", "valor", "desconto", "pago")
    list_filter = ("pago", "data_hora")
    search_fields = ("paciente__nome",)
