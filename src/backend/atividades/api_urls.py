from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.routers import DefaultRouter

from .api_views import AtividadeViewSet, DisciplinaViewSet, VerificarFeriadoAPIView

router = DefaultRouter()
router.register(r"disciplinas", DisciplinaViewSet, basename="api-disciplina")
router.register(r"atividades", AtividadeViewSet, basename="api-atividade")

urlpatterns = [
    path("", include(router.urls)),
    path("auth/token/", obtain_auth_token, name="api-auth-token"),
    path("feriados/verificar/", VerificarFeriadoAPIView.as_view(), name="api-verificar-feriado"),
    path("schema/", SpectacularAPIView.as_view(), name="api-schema"),
    path("docs/", SpectacularSwaggerView.as_view(url_name="api-schema"), name="api-docs"),
    path("redoc/", SpectacularRedocView.as_view(url_name="api-schema"), name="api-redoc"),
]
