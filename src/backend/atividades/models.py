from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone


class Disciplina(models.Model):
    nome = models.CharField(max_length=100)
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    def __str__(self):
        return self.nome


class Atividade(models.Model):
    class Tipo(models.TextChoices):
        TAREFA = "tarefa", "Tarefa"
        TRABALHO = "trabalho", "Trabalho"
        PROVA = "prova", "Prova"
        COMPROMISSO = "compromisso", "Compromisso"

    class Prioridade(models.IntegerChoices):
        BAIXA = 1, "Baixa"
        MEDIA = 2, "Média"
        ALTA = 3, "Alta"

    titulo = models.CharField("título", max_length=150)
    descricao = models.TextField("descrição", blank=True)
    tipo = models.CharField(max_length=20, choices=Tipo.choices, default=Tipo.TAREFA)
    prazo = models.DateField()
    prioridade = models.IntegerField(choices=Prioridade.choices, default=Prioridade.MEDIA)
    concluida = models.BooleanField("concluída", default=False)
    disciplina = models.ForeignKey(Disciplina, on_delete=models.SET_NULL, null=True, blank=True)
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    def __str__(self):
        return self.titulo

    @property
    def atrasada(self):
        return not self.concluida and self.prazo < timezone.localdate()

    def clean(self):
        # Impede usar a disciplina de outro usuário.
        if self.disciplina and self.usuario_id and self.usuario_id != self.disciplina.usuario_id:
            raise ValidationError("Essa disciplina pertence a outro usuário.")