from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import PerfilEstudante


class ContasTestCase(TestCase):
    def test_signal_cria_perfil_automaticamente(self):
        user = User.objects.create_user(username="ana", password="SenhaForte123!")
        self.assertTrue(PerfilEstudante.objects.filter(usuario=user).exists())

    def test_cadastro_e_login_fluxo_completo(self):
        response = self.client.post(
            reverse("contas:cadastro"),
            {
                "username": "carlos_dev",
                "first_name": "Carlos",
                "last_name": "Silva",
                "email": "carlos@exemplo.com",
                "curso": "Engenharia de Software",
                "instituicao": "UnB",
                "semestre_atual": 4,
                "meta_semanal_horas": 18,
                "password1": "Studia@2026!",
                "password2": "Studia@2026!",
            },
        )
        self.assertRedirects(response, reverse("atividades:dashboard"))
        self.assertTrue(User.objects.filter(username="carlos_dev").exists())

    def test_acesso_perfil_exige_autenticacao(self):
        response = self.client.get(reverse("contas:perfil"))
        self.assertEqual(response.status_code, 302)
