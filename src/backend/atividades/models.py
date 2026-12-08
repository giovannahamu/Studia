from django.conf import settings
from django.db import models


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
        verbose_name="Código",
    )
    professor = models.CharField(
        max_length=120,
        blank=True,
        verbose_name="Professor(a)",
    )
    cor_hex = models.CharField(
        max_length=7,
        default="#1E3A8A",
        verbose_name="Cor de identificação (HEX)",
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


class Atividade(models.Model):
    class Tipo(models.TextChoices):
        PROVA = "PROVA", "Prova"
        TRABALHO = "TRABALHO", "Trabalho"
        LISTA = "LISTA", "Lista de Exercícios"
        LEITURA = "LEITURA", "Leitura / Revisão"
        PROJETO = "PROJETO", "Projeto"
        OUTRO = "OUTRO", "Outro"

    class Prioridade(models.TextChoices):
        BAIXA = "BAIXA", "Baixa"
        MEDIA = "MEDIA", "Média"
        ALTA = "ALTA", "Alta"

    class Status(models.TextChoices):
        PENDENTE = "PENDENTE", "Pendente"
        EM_ANDAMENTO = "EM_ANDAMENTO", "Em Andamento"
        CONCLUIDA = "CONCLUIDA", "Concluída"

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
    titulo = models.CharField(max_length=150, verbose_name="Título")
    descricao = models.TextField(blank=True, verbose_name="Descrição / Observações")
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
        default=1.0,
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
        verbose_name="Concluída em",
    )
    criado_em = models.DateTimeField(auto_now_add=True, verbose_name="Criado em")
    atualizado_em = models.DateTimeField(auto_now=True, verbose_name="Atualizado em")

    class Meta:
        verbose_name = "Atividade"
        verbose_name_plural = "Atividades"
        ordering = ["data_entrega", "-prioridade", "titulo"]

    def __str__(self):
        return f"{self.titulo} — {self.disciplina.nome}"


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