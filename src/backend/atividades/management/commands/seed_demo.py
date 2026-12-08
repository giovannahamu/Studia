import os
from datetime import date, timedelta

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from atividades.models import Atividade, Disciplina


class Command(BaseCommand):
    help = "Cria conta de demonstração e dados fictícios para avaliação."

    def handle(self, *args, **options):
        username = os.environ.get("DEMO_USER", "avaliador")
        password = os.environ.get("DEMO_PASSWORD", "StudiaAvaliacao2026!")

        user, created = User.objects.get_or_create(
            username=username,
            defaults={
                "email": "avaliador@studia.edu.br",
                "first_name": "Avaliador",
                "last_name": "Studia",
            },
        )
        if created:
            user.set_password(password)
            user.save()

        if hasattr(user, "perfil"):
            user.perfil.curso = "Engenharia de Software"
            user.perfil.instituicao = "Universidade de Brasília (UnB)"
            user.perfil.semestre = 6
            user.perfil.save()

        if Disciplina.objects.filter(usuario=user).exists():
            self.stdout.write(self.style.SUCCESS("Dados de demonstração já existem."))
            return

        d_web = Disciplina.objects.create(
            usuario=user,
            nome="Desenvolvimento Web com Python",
            codigo="CIC0205",
            professor="Prof. Felippe Pires",
            cor="#2563eb",
        )
        d_bd = Disciplina.objects.create(
            usuario=user,
            nome="Banco de Dados",
            codigo="CIC0097",
            professor="Profa. Marina Costa",
            cor="#059669",
        )
        d_seg = Disciplina.objects.create(
            usuario=user,
            nome="Segurança Computacional",
            codigo="CIC0201",
            professor="Prof. Rafael Mendes",
            cor="#d97706",
        )

        hoje = date.today()
        exemplos = [
            (d_web, "Publicação da Aplicação Django + Swagger", "Validar HTTPS, ALLOWED_HOSTS e endpoints REST v1.", hoje + timedelta(days=2), "ALTA", "PENDENTE"),
            (d_seg, "Relatório SAST (Bandit) e DAST (OWASP ZAP)", "Consolidar evidências e retestes após correções.", hoje + timedelta(days=4), "ALTA", "EM_ANDAMENTO"),
            (d_bd, "Normalização e Diagrama Entidade-Relacionamento", "Entregar modelo físico e dicionário de dados.", hoje - timedelta(days=2), "MEDIA", "CONCLUIDA"),
            (d_web, "Entrega no Feriado Nacional (Natal)", "Teste de alerta automático via BrasilAPI.", date(2026, 12, 25), "BAIXA", "PENDENTE"),
        ]
        for disc, titulo, desc, dt, prio, st in exemplos:
            Atividade.objects.create(
                usuario=user,
                disciplina=disc,
                titulo=titulo,
                descricao=desc,
                data_entrega=dt,
                prioridade=prio,
                status=st,
            )

        self.stdout.write(self.style.SUCCESS(f"Conta demo '{username}' e atividades criadas!"))
