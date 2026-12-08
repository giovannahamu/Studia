from django.contrib import admin
from .models import Atividade, Disciplina, FeriadoCache


@admin.register(Disciplina)
class DisciplinaAdmin(admin.ModelAdmin):
    list_display = ("nome", "codigo", "professor", "usuario", "cor_hex", "criado_em")
    list_filter = ("usuario",)
    search_fields = ("nome", "codigo", "professor")


@admin.register(Atividade)
class AtividadeAdmin(admin.ModelAdmin):
    list_display = (
        "titulo",
        "disciplina",
        "usuario",
        "tipo",
        "prioridade",
        "status",
        "data_entrega",
        "eh_feriado",
    )
    list_filter = ("status", "prioridade", "tipo", "eh_feriado", "disciplina")
    search_fields = ("titulo", "descricao", "nome_feriado")
    date_hierarchy = "data_entrega"


@admin.register(FeriadoCache)
class FeriadoCacheAdmin(admin.ModelAdmin):
    list_display = ("data", "nome", "tipo", "ano", "consultado_em")
    list_filter = ("ano", "tipo")
    search_fields = ("nome",)