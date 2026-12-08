from datetime import date, timedelta
from unittest.mock import patch

import requests
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient

from .models import Atividade, Disciplina, FeriadoCache
from .services import verificar_feriado_nacional


class FeriadoServiceTestCase(TestCase):
    @patch("atividades.services.requests.get")
    def test_consulta_brasilapi_e_grava_cache(self, mock_get):
        mock_get.return_value.status_code = 200
        mock_get.return_value.json.return_value = [
            {"date": "2026-12-25", "name": "Natal", "type": "national"}
        ]

        res = verificar_feriado_nacional(date(2026, 12, 25))
        self.assertTrue(res["eh_feriado"])
        self.assertEqual(res["nome_feriado"], "Natal")
        self.assertTrue(res["api_disponivel"])
        self.assertTrue(FeriadoCache.objects.filter(ano=2026).exists())

        # Segunda chamada deve usar cache local sem chamar requests.get novamente
        res2 = verificar_feriado_nacional(date(2026, 12, 25))
        self.assertTrue(res2["eh_feriado"])
        self.assertEqual(res2["nome_feriado"], "Natal")
        self.assertTrue(res2["api_disponivel"])
        self.assertEqual(mock_get.call_count, 1)

    @patch(
        "atividades.services.requests.get",
        side_effect=requests.RequestException("Timeout"),
    )
    def test_fallback_resiliente_quando_api_falha(self, _mock_get):
        res = verificar_feriado_nacional(date(2027, 1, 1))
        self.assertFalse(res["eh_feriado"])
        self.assertEqual(res["nome_feriado"], "")
        self.assertFalse(res["api_disponivel"])


class AtividadesWebEApiTestCase(TestCase):
    def setUp(self):
        self.user_a = User.objects.create_user(username="estudante_a", password="SenhaForte123!")
        self.user_b = User.objects.create_user(username="estudante_b", password="SenhaForte123!")
        self.disc_a = Disciplina.objects.create(
            usuario=self.user_a, nome="Banco de Dados", codigo="CIC0097"
        )
        self.disc_b = Disciplina.objects.create(
            usuario=self.user_b, nome="Redes", codigo="CIC0124"
        )
        self.ativ_a = Atividade.objects.create(
            usuario=self.user_a,
            disciplina=self.disc_a,
            titulo="Modelagem ER",
            data_entrega=date.today() + timedelta(days=2),
            prioridade="ALTA",
        )
        self.ativ_b = Atividade.objects.create(
            usuario=self.user_b,
            disciplina=self.disc_b,
            titulo="Simulação Packet Tracer",
            data_entrega=date.today() + timedelta(days=3),
        )

    def test_isolamento_dados_web_entre_usuarios(self):
        self.client.login(username="estudante_a", password="SenhaForte123!")
        response = self.client.get(reverse("atividades:atividade_lista"))
        self.assertContains(response, "Modelagem ER")
        self.assertNotContains(response, "Simulação Packet Tracer")

        resp_edit = self.client.get(
            reverse("atividades:atividade_editar", kwargs={"pk": self.ativ_b.pk})
        )
        self.assertEqual(resp_edit.status_code, 404)

    def test_exportacao_csv_retorna_arquivo_valido(self):
        self.client.login(username="estudante_a", password="SenhaForte123!")
        response = self.client.get(reverse("atividades:relatorio_csv"))
        self.assertEqual(response.status_code, 200)
        self.assertIn("text/csv", response["Content-Type"])
        self.assertIn("Modelagem ER", response.content.decode("utf-8-sig"))

    def test_api_v1_isolamento_e_conclusao(self):
        api = APIClient()
        api.force_authenticate(user=self.user_a)

        resp_list = api.get("/api/v1/atividades/")
        self.assertEqual(resp_list.status_code, 200)
        self.assertEqual(len(resp_list.data), 1)
        self.assertEqual(resp_list.data[0]["titulo"], "Modelagem ER")

        resp_concluir = api.post(f"/api/v1/atividades/{self.ativ_a.pk}/concluir/")
        self.assertEqual(resp_concluir.status_code, 200)
        self.ativ_a.refresh_from_db()
        self.assertEqual(self.ativ_a.status, "CONCLUIDA")
