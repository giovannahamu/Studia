from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("contas/", include("contas.urls")),
    path("", include("atividades.urls")),
    path("api/v1/", include("atividades.api_urls")),
]