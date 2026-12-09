from django.urls import path
from . import views

app_name = "atividades"

urlpatterns = [
    path("", views.home_view, name="home"),
    path("dashboard/", views.dashboard_view, name="dashboard"),

    # Disciplinas
    path("disciplinas/", views.disciplina_lista_view, name="disciplina_lista"),
    path("disciplinas/nova/", views.disciplina_criar_view, name="disciplina_criar"),
    path("disciplinas/<int:pk>/editar/", views.disciplina_editar_view, name="disciplina_editar"),
    path("disciplinas/<int:pk>/excluir/", views.disciplina_excluir_view, name="disciplina_excluir"),

    # Atividades
    path("atividades/", views.atividade_lista_view, name="atividade_lista"),
    path("atividades/nova/", views.atividade_criar_view, name="atividade_criar"),
    path("atividades/<int:pk>/editar/", views.atividade_editar_view, name="atividade_editar"),
    path("atividades/<int:pk>/concluir/", views.atividade_concluir_view, name="atividade_concluir"),
    path("atividades/<int:pk>/excluir/", views.atividade_excluir_view, name="atividade_excluir"),

    # Relatório e CSV
    path("relatorio/", views.relatorio_view, name="relatorio"),
    path("relatorio/pdf/", views.relatorio_pdf_view, name="relatorio_pdf"),
    path("relatorio/exportar-csv/", views.relatorio_csv_view, name="relatorio_csv"),
]