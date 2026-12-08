from django.contrib import admin
from .models import PerfilEstudante


@admin.register(PerfilEstudante)
class PerfilEstudanteAdmin(admin.ModelAdmin):
    list_display = ("usuario", "curso", "instituicao", "meta_semanal_horas", "atualizado_em")
    search_fields = ("usuario__username", "usuario__email", "curso", "instituicao")
