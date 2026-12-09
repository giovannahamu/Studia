import os
from datetime import date, timedelta

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand, CommandError

from atividades.models import Atividade, Disciplina


class Command(BaseCommand):
    help = "Cria conta de demonstracao (nao administradora) e dados de exemplo."

    def add_arguments(self, parser):
        parser.add_argument(
            "--password",
            dest="password",
            default=None,
            help="Senha da conta de demonstracao (ou defina DEMO_PASSWORD no ambiente).",
        )

    def handle(self, *args, **options):
        username = os.environ.get("DEMO_USER", "avaliador").strip()
        password = (options.get("password") or os.environ.get("DEMO_PASSWORD") or "").strip()

        if not password:
            raise CommandError(
                "Defina a variavel de ambiente DEMO_PASSWORD ou passe --password '<senha>'."
            )

        user, _ = User.objects.get_or_create(
            username=username,
            defaults={
                "email": "avaliador@studia.example.com",
                "first_name": "Avaliador",
                "last_name": "Demo",
                "is_staff": False,
                "is_superuser": False,
            },
        )
        user.is_staff = False
        user.is_superuser = False
        user.set_password(password)
        user.save()

        if hasattr(user, "perfil"):
            user.perfil.curso = "Sistemas de Informacao"
            user.perfil.instituicao = "Instituto Federal de Tecnologia"
            user.perfil.save()

        if Disciplina.objects.filter(usuario=user).exists():
            self.stdout.write(self.style.SUCCESS(f"Conta '{username}' atualizada; dados ja existem."))
            return

        d_web = Disciplina.objects.create(
            usuario=user,
            nome="Desenvolvimento Web Full-Stack",
            codigo="WEB-301",
            professor="Profa. Marina Costa",
            cor_hex="#1E3A8A",
        )
        d_bd = Disciplina.objects.create(
            usuario=user,
            nome="Banco de Dados Relacionais",
            codigo="BDD-204",
            professor="Prof. Ricardo Alves",
            cor_hex="#0F766E",
        )
        d_seg = Disciplina.objects.create(
            usuario=user,
            nome="Seguranca de Aplicacoes Web",
            codigo="SEG-402",
            professor="Profa. Helena Souza",
            cor_hex="#B45309",
        )

        hoje = date.today()
        exemplos = [
            (d_web, "Publicacao da Aplicacao Django + Swagger", "Validar HTTPS, PostgreSQL e endpoints REST v1.", hoje + timedelta(days=2), "ALTA", "PENDENTE", 4.0),
            (d_seg, "Auditoria SAST e DAST", "Consolidar evidencias e retestes apos correcoes.", hoje + timedelta(days=4), "ALTA", "EM_ANDAMENTO", 3.5),
            (d_bd, "Modelagem Relacional e Dicionario de Dados", "Revisar integridade referencial e indices.", hoje - timedelta(days=2), "MEDIA", "CONCLUIDA", 2.5),
            (d_web, "Entrega no Feriado Nacional (Natal)", "Validar alerta automatico via BrasilAPI.", date(2026, 12, 25), "BAIXA", "PENDENTE", 1.5),
        ]
        for disc, titulo, desc, dt, prio, st, horas in exemplos:
            Atividade.objects.create(
                usuario=user,
                disciplina=disc,
                titulo=titulo,
                descricao=desc,
                data_entrega=dt,
                prioridade=prio,
                status=st,
                horas_estimadas=horas,
            )

        self.stdout.write(self.style.SUCCESS(f"Conta demo '{username}' (nao admin) e atividades criadas!"))
