from django.conf import settings
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver


class PerfilEstudante(models.Model):
    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="perfil",
        verbose_name="Usuário",
    )
    curso = models.CharField(
        max_length=120,
        blank=True,
        verbose_name="Curso",
    )
    instituicao = models.CharField(
        max_length=120,
        blank=True,
        verbose_name="Instituição",
    )
    meta_semanal_horas = models.PositiveIntegerField(
        default=10,
        verbose_name="Meta semanal de estudo (horas)",
    )
    criado_em = models.DateTimeField(auto_now_add=True, verbose_name="Criado em")
    atualizado_em = models.DateTimeField(auto_now=True, verbose_name="Atualizado em")

    class Meta:
        verbose_name = "Perfil do Estudante"
        verbose_name_plural = "Perfis dos Estudantes"

    def __str__(self):
        return f"Perfil de {self.usuario.username}"


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def criar_ou_atualizar_perfil_estudante(sender, instance, created, **kwargs):
    if created:
        PerfilEstudante.objects.create(usuario=instance)