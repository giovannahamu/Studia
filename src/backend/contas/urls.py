from django.urls import path
from . import views

app_name = "contas"

urlpatterns = [
    path("login/", views.StudiaLoginView.as_view(), name="login"),
    path("logout/", views.StudiaLogoutView.as_view(), name="logout"),
    path("cadastro/", views.cadastro_view, name="cadastro"),
    path("perfil/", views.perfil_view, name="perfil"),
]