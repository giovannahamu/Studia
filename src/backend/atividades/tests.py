from datetime import date
from unittest.mock import patch

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient

from .forms import AtividadeForm, DisciplinaForm
from .models import Atividade, Disciplina, FeriadoCache


class StudiaWebEApiTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="estudante1", password="SenhaForte@2026")
        self.outro_user = User.objects.create_user(username="estudante2", password="SenhaForte@2026")

        self.disc1 = Disciplina.objects.create(
            usuario=self.user,
            nome="Engenharia de Software",
            codigo="ESW-101",
            cor_hex="#1E3A8A",
        )
        self.disc_outro = Disciplina.objects.create(
            usuario=self.outro_user,
            nome="Calculo I",
            codigo="MAT-101",
        )
        self.hoje = date(2026, 10, 10)

    def test_criacao_perfil_automatica_via_signal(self):
        self.assertTrue(hasattr(self.user, "perfil"))

    @patch("atividades.views.verificar_feriado_nacional")
    def test_criar_atividade_com_alerta_feriado(self, mock_feriado):
        mock_feriado.return_value = {
            "eh_feriado": True,
            "nome_feriado": "Nossa Senhora Aparecida",
            "api_disponivel": True,
        }
        self.client.login(username="estudante1", password="SenhaForte@2026")
        resp = self.client.post(
            reverse("atividades:atividade_criar"),
            {
                "disciplina": self.disc1.id,
                "titulo": "Entrega Final",
                "tipo": "PROJETO",
                "prioridade": "ALTA",
                "status": "PENDENTE",
                "data_entrega": "2026-10-12",
                "horas_estimadas": "3.5",
                "descricao": "Submeter repositorio.",
            },
        )
        self.assertEqual(resp.status_code, 302)
        ativ = Atividade.objects.get(titulo="Entrega Final")
        self.assertTrue(ativ.eh_feriado)
        self.assertEqual(ativ.nome_feriado, "Nossa Senhora Aparecida")

    def test_isolamento_entre_usuarios(self):
        Atividade.objects.create(
            usuario=self.outro_user,
            disciplina=self.disc_outro,
            titulo="Prova Secreta",
            data_entrega=self.hoje,
        )
        self.client.login(username="estudante1", password="SenhaForte@2026")
        resp = self.client.get(reverse("atividades:atividade_lista"))
        self.assertEqual(resp.status_code, 200)
        self.assertNotContains(resp, "Prova Secreta")

    def test_validacao_uc03_rejeita_horas_negativas_e_cor_invalida(self):
        form_disc = DisciplinaForm(
            data={"nome": "Redes", "codigo": "RED-01", "cor_hex": "azul-invalido"},
            usuario=self.user,
        )
        self.assertFalse(form_disc.is_valid())
        self.assertIn("cor_hex", form_disc.errors)

        form_ativ = AtividadeForm(
            data={
                "disciplina": self.disc1.id,
                "titulo": "Lista 1",
                "tipo": "LISTA",
                "prioridade": "MEDIA",
                "status": "PENDENTE",
                "data_entrega": "2026-10-15",
                "horas_estimadas": "-2.0",
            },
            usuario=self.user,
        )
        self.assertFalse(form_ativ.is_valid())
        self.assertIn("horas_estimadas", form_ativ.errors)

    def test_filtro_disciplina_nao_numerico_nao_gera_erro_500(self):
        self.client.login(username="estudante1", password="SenhaForte@2026")
        resp = self.client.get(reverse("atividades:atividade_lista"), {"disciplina": "abc"})
        self.assertEqual(resp.status_code, 200)

        api = APIClient()
        api.force_authenticate(user=self.user)
        resp_api = api.get("/api/v1/atividades/?disciplina=abc")
        self.assertEqual(resp_api.status_code, status.HTTP_400_BAD_REQUEST)

    def test_ordenacao_por_prioridade_alta_media_baixa(self):
        mesma_data = date(2026, 11, 20)
        Atividade.objects.create(
            usuario=self.user, disciplina=self.disc1, titulo="Item Baixa",
            prioridade="BAIXA", data_entrega=mesma_data,
        )
        Atividade.objects.create(
            usuario=self.user, disciplina=self.disc1, titulo="Item Media",
            prioridade="MEDIA", data_entrega=mesma_data,
        )
        Atividade.objects.create(
            usuario=self.user, disciplina=self.disc1, titulo="Item Alta",
            prioridade="ALTA", data_entrega=mesma_data,
        )
        titulos = list(
            Atividade.objects.filter(usuario=self.user)
            .ordenado_por_prioridade()
            .values_list("titulo", flat=True)
        )
        self.assertEqual(titulos, ["Item Alta", "Item Media", "Item Baixa"])

    def test_busca_por_data_e_filtro_periodo_relatorio(self):
        Atividade.objects.create(
            usuario=self.user, disciplina=self.disc1, titulo="Atividade Outubro",
            data_entrega=date(2026, 10, 10),
        )
        Atividade.objects.create(
            usuario=self.user, disciplina=self.disc1, titulo="Atividade Dezembro",
            data_entrega=date(2026, 12, 10),
        )
        self.client.login(username="estudante1", password="SenhaForte@2026")

        resp_busca = self.client.get(reverse("atividades:atividade_lista"), {"data": "2026-10-10"})
        self.assertContains(resp_busca, "Atividade Outubro")
        self.assertNotContains(resp_busca, "Atividade Dezembro")

        resp_rel = self.client.get(
            reverse("atividades:relatorio"),
            {"data_inicio": "2026-12-01", "data_fim": "2026-12-31"},
        )
        self.assertEqual(resp_rel.context["total_geral"], 1)
        self.assertNotContains(resp_rel, "Atividade Outubro")

    def test_csv_neutraliza_formula_injection_e_pdf_valido(self):
        Atividade.objects.create(
            usuario=self.user,
            disciplina=self.disc1,
            titulo="=CMD|' /C calc'!A0",
            data_entrega=self.hoje,
        )
        self.client.login(username="estudante1", password="SenhaForte@2026")

        resp_csv = self.client.get(reverse("atividades:relatorio_csv"))
        self.assertEqual(resp_csv.status_code, 200)
        conteudo_csv = resp_csv.content.decode("utf-8")
        self.assertIn("'=CMD|", conteudo_csv)

        resp_pdf = self.client.get(reverse("atividades:relatorio_pdf"))
        self.assertEqual(resp_pdf.status_code, 200)
        self.assertEqual(resp_pdf["Content-Type"], "application/pdf")
        self.assertTrue(resp_pdf.content.startswith(b"%PDF-1.4"))

    def test_api_token_auth_paginacao_e_bloqueio_nao_autenticado(self):
        api_anon = APIClient()
        resp_403 = api_anon.get("/api/v1/atividades/")
        self.assertIn(resp_403.status_code, (status.HTTP_401_UNAUTHORIZED, status.HTTP_403_FORBIDDEN))

        resp_token = api_anon.post(
            "/api/v1/auth/token/",
            {"username": "estudante1", "password": "SenhaForte@2026"},
            format="json",
        )
        self.assertEqual(resp_token.status_code, status.HTTP_200_OK)
        token = resp_token.data["token"]

        api_auth = APIClient()
        api_auth.credentials(HTTP_AUTHORIZATION=f"Token {token}")

        resp_invalida = api_auth.post(
            "/api/v1/atividades/",
            {
                "disciplina": self.disc1.id,
                "titulo": "Horas Negativas API",
                "data_entrega": "2026-11-10",
                "horas_estimadas": "-5.0",
            },
            format="json",
        )
        self.assertEqual(resp_invalida.status_code, status.HTTP_400_BAD_REQUEST)

        resp_lista = api_auth.get("/api/v1/atividades/")
        self.assertEqual(resp_lista.status_code, status.HTTP_200_OK)
        self.assertIn("count", resp_lista.data)
        self.assertIn("results", resp_lista.data)

    def test_documentacao_swagger_e_redoc_disponiveis(self):
        resp_docs = self.client.get("/api/v1/docs/")
        resp_redoc = self.client.get("/api/v1/redoc/")
        self.assertEqual(resp_docs.status_code, 200)
        self.assertEqual(resp_redoc.status_code, 200)

    def test_cache_feriado_local(self):
        FeriadoCache.objects.create(data=date(2026, 12, 25), nome="Natal", ano=2026)
        from .services import verificar_feriado_nacional
        res = verificar_feriado_nacional(date(2026, 12, 25))
        self.assertTrue(res["eh_feriado"])
        self.assertEqual(res["nome_feriado"], "Natal")
