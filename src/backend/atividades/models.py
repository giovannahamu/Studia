from decimal import Decimal
from django.conf import settings
from django.core.validators import MinValueValidator, RegexValidator
from django.db import models
from django.db.models import Case, IntegerField, Value, When

HEX_COLOR_VALIDATOR = RegexValidator(
    regex=r"^#[0-9A-Fa-f]{6}$",
    message="Informe uma cor hexadecimal valida no formato #RRGGBB (ex.: #1E3A8A).",
)


class Disciplina(models.Model):
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="disciplinas",
        verbose_name="Estudante",
    )
    nome = models.CharField(max_length=100, verbose_name="Nome da Disciplina")
    codigo = models.CharField(
        max_length=20,
        blank=True,
        verbose_name="Codigo",
    )
    professor = models.CharField(
        max_length=120,
        blank=True,
        verbose_name="Professor(a)",
    )
    cor_hex = models.CharField(
        max_length=7,
        default="#1E3A8A",
        validators=[HEX_COLOR_VALIDATOR],
        verbose_name="Cor de identificacao (HEX)",
    )
    criado_em = models.DateTimeField(auto_now_add=True, verbose_name="Criado em")

    class Meta:
        verbose_name = "Disciplina"
        verbose_name_plural = "Disciplinas"
        ordering = ["nome"]
        constraints = [
            models.UniqueConstraint(
                fields=["usuario", "nome"],
                name="unique_disciplina_por_usuario",
            )
        ]

    def __str__(self):
        return f"{self.nome} ({self.codigo})" if self.codigo else self.nome


class AtividadeQuerySet(models.QuerySet):
    def ordenado_por_prioridade(self):
        return self.annotate(
            prioridade_peso=Case(
                When(prioridade="ALTA", then=Value(1)),
                When(prioridade="MEDIA", then=Value(2)),
                When(prioridade="BAIXA", then=Value(3)),
                default=Value(4),
                output_field=IntegerField(),
            )
        ).order_by("data_entrega", "prioridade_peso", "titulo")


class Atividade(models.Model):
    class Tipo(models.TextChoices):
        PROVA = "PROVA", "Prova"
        TRABALHO = "TRABALHO", "Trabalho"
        LISTA = "LISTA", "Lista de Exercicios"
        LEITURA = "LEITURA", "Leitura / Revisao"
        PROJETO = "PROJETO", "Projeto"
        OUTRO = "OUTRO", "Outro"

    class Prioridade(models.TextChoices):
        BAIXA = "BAIXA", "Baixa"
        MEDIA = "MEDIA", "Media"
        ALTA = "ALTA", "Alta"

    class Status(models.TextChoices):
        PENDENTE = "PENDENTE", "Pendente"
        EM_ANDAMENTO = "EM_ANDAMENTO", "Em Andamento"
        CONCLUIDA = "CONCLUIDA", "Concluida"

    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="atividades",
        verbose_name="Estudante",
    )
    disciplina = models.ForeignKey(
        Disciplina,
        on_delete=models.CASCADE,
        related_name="atividades",
        verbose_name="Disciplina",
    )
    titulo = models.CharField(max_length=150, verbose_name="Titulo")
    descricao = models.TextField(blank=True, verbose_name="Descricao / Observacoes")
    tipo = models.CharField(
        max_length=15,
        choices=Tipo.choices,
        default=Tipo.TRABALHO,
        verbose_name="Tipo",
    )
    prioridade = models.CharField(
        max_length=10,
        choices=Prioridade.choices,
        default=Prioridade.MEDIA,
        verbose_name="Prioridade",
    )
    status = models.CharField(
        max_length=15,
        choices=Status.choices,
        default=Status.PENDENTE,
        verbose_name="Status",
    )
    data_entrega = models.DateField(verbose_name="Data de Entrega")
    horas_estimadas = models.DecimalField(
        max_digits=4,
        decimal_places=1,
        default=Decimal("1.0"),
        validators=[MinValueValidator(Decimal("0.1"), message="As horas estimadas devem ser maiores que zero.")],
        verbose_name="Horas Estimadas",
    )
    eh_feriado = models.BooleanField(
        default=False,
        verbose_name="Cai em Feriado Nacional",
    )
    nome_feriado = models.CharField(
        max_length=120,
        blank=True,
        verbose_name="Nome do Feriado",
    )
    concluida_em = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name="Concluida em",
    )
    criado_em = models.DateTimeField(auto_now_add=True, verbose_name="Criado em")
    atualizado_em = models.DateTimeField(auto_now=True, verbose_name="Atualizado em")

    objects = AtividadeQuerySet.as_manager()

    class Meta:
        verbose_name = "Atividade"
        verbose_name_plural = "Atividades"
        ordering = ["data_entrega", "titulo"]

    def __str__(self):
        return f"{self.titulo} - {self.disciplina.nome}"


class FeriadoCache(models.Model):
    data = models.DateField(unique=True, verbose_name="Data do Feriado")
    nome = models.CharField(max_length=120, verbose_name="Nome do Feriado")
    tipo = models.CharField(
        max_length=30,
        default="national",
        verbose_name="Tipo",
    )
    ano = models.PositiveIntegerField(db_index=True, verbose_name="Ano")
    consultado_em = models.DateTimeField(auto_now=True, verbose_name="Consultado em")

    class Meta:
        verbose_name = "Feriado em Cache"
        verbose_name_plural = "Feriados em Cache"
        ordering = ["data"]

    def __str__(self):
        return f"{self.data} - {self.nome}"
