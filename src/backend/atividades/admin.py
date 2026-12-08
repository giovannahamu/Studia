from django.contrib import admin

from .models import Atividade, Disciplina

admin.site.register(Disciplina)
admin.site.register(Atividade)