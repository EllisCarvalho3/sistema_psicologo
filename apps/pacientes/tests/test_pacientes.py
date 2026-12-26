from datetime import datetime
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from apps.financeiro.services import resumo_financeiro
from apps.pacientes.models import Atendimento, Paciente


class AtendimentoTests(TestCase):
    def setUp(self):
        self.paciente = Paciente.objects.create(nome="Pessoa de teste")

    def criar_atendimento(self, *, valor, desconto=0, pago=False):
        return Atendimento.objects.create(
            paciente=self.paciente,
            data_hora=timezone.make_aware(datetime(2026, 12, 26, 10)),
            valor=Decimal(valor),
            desconto=Decimal(desconto),
            pago=pago,
        )

    def test_desconto_nao_pode_superar_valor(self):
        atendimento = Atendimento(
            paciente=self.paciente,
            data_hora=timezone.make_aware(datetime(2026, 12, 26, 10)),
            valor=Decimal("50.00"),
            desconto=Decimal("60.00"),
        )

        with self.assertRaises(ValidationError):
            atendimento.full_clean()

    def test_resumo_calcula_valores_liquidos_recebidos_e_pendentes(self):
        self.criar_atendimento(valor="100.00", desconto="10.00", pago=True)
        self.criar_atendimento(valor="80.00", desconto="5.00")

        resumo = resumo_financeiro()

        self.assertEqual(resumo["faturado"], Decimal("165.00"))
        self.assertEqual(resumo["recebido"], Decimal("90.00"))
        self.assertEqual(resumo["pendente"], Decimal("75.00"))

    def test_rotas_de_prontuario_exigem_login(self):
        resposta = self.client.get(reverse("pacientes:lista"))

        self.assertRedirects(
            resposta,
            f"{reverse('entrar')}?next={reverse('pacientes:lista')}",
        )

    def test_profissional_cadastra_atendimento_e_marca_como_pago(self):
        usuario = get_user_model().objects.create_user(
            username="profissional",
            password="senha-de-teste-segura",
        )
        self.client.force_login(usuario)

        resposta = self.client.post(
            reverse("pacientes:atendimento_novo", args=[self.paciente.pk]),
            {
                "data_hora": "2026-12-26T10:00",
                "anotacoes": "Registro de teste",
                "valor": "100.00",
                "desconto": "10.00",
                "pago": "on",
            },
        )

        self.assertRedirects(
            resposta,
            reverse("pacientes:detalhe", args=[self.paciente.pk]),
        )
        atendimento = Atendimento.objects.get(paciente=self.paciente)
        self.assertTrue(atendimento.pago)
        self.assertEqual(atendimento.valor_liquido, Decimal("90.00"))

    def test_paginas_principais_renderizam_para_usuario_autenticado(self):
        usuario = get_user_model().objects.create_user(
            username="profissional",
            password="senha-de-teste-segura",
        )
        self.client.force_login(usuario)

        paginas = (
            reverse("painel:inicio"),
            reverse("pacientes:lista"),
            reverse("pacientes:detalhe", args=[self.paciente.pk]),
            reverse("financeiro:lancamentos"),
        )
        for pagina in paginas:
            with self.subTest(pagina=pagina):
                resposta = self.client.get(pagina)
                self.assertEqual(resposta.status_code, 200)
