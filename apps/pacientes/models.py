from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from django.db.models import F, Q


class Paciente(models.Model):
    nome = models.CharField("nome", max_length=150)
    email = models.EmailField("e-mail", blank=True)
    telefone = models.CharField("telefone", max_length=30, blank=True)
    data_nascimento = models.DateField("data de nascimento", null=True, blank=True)
    ativo = models.BooleanField("cadastro ativo", default=True)
    criado_em = models.DateTimeField("cadastrado em", auto_now_add=True)

    class Meta:
        ordering = ["nome"]
        verbose_name = "paciente"
        verbose_name_plural = "pacientes"

    def __str__(self):
        return self.nome


class Atendimento(models.Model):
    paciente = models.ForeignKey(
        Paciente,
        on_delete=models.PROTECT,
        related_name="atendimentos",
        verbose_name="paciente",
    )
    data_hora = models.DateTimeField("data e hora")
    anotacoes = models.TextField("anotações do atendimento", blank=True)
    valor = models.DecimalField(
        "valor cobrado",
        max_digits=9,
        decimal_places=2,
        validators=[MinValueValidator(0)],
    )
    desconto = models.DecimalField(
        "desconto",
        max_digits=9,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(0)],
    )
    pago = models.BooleanField("pago", default=False)
    criado_em = models.DateTimeField("registrado em", auto_now_add=True)

    class Meta:
        ordering = ["-data_hora"]
        verbose_name = "atendimento"
        verbose_name_plural = "atendimentos"
        constraints = [
            models.CheckConstraint(
                condition=Q(valor__gte=0),
                name="atendimento_valor_nao_negativo",
            ),
            models.CheckConstraint(
                condition=Q(desconto__gte=0),
                name="atendimento_desconto_nao_negativo",
            ),
            models.CheckConstraint(
                condition=Q(desconto__lte=F("valor")),
                name="atendimento_desconto_ate_valor",
            ),
        ]

    def clean(self):
        super().clean()
        if self.desconto is not None and self.valor is not None and self.desconto > self.valor:
            raise ValidationError({"desconto": "O desconto não pode superar o valor cobrado."})

    @property
    def valor_liquido(self):
        return self.valor - self.desconto

    def __str__(self):
        return f"{self.paciente} — {self.data_hora:%d/%m/%Y}"
