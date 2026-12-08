from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import redirect, render
from django.urls import reverse_lazy

from .forms import CadastroEstudanteForm, PerfilEstudanteForm
from .models import PerfilEstudante


class StudiaLoginView(LoginView):
    template_name = "contas/login.html"
    redirect_authenticated_user = True

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        for field in form.fields.values():
            field.widget.attrs.update({"class": "form-control"})
        return form


class StudiaLogoutView(LogoutView):
    next_page = reverse_lazy("contas:login")


def cadastro_view(request):
    if request.user.is_authenticated:
        return redirect("atividades:dashboard")

    if request.method == "POST":
        form = CadastroEstudanteForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            messages.success(request, f"Bem-vindo(a) ao Studia, {usuario.first_name or usuario.username}!")
            return redirect("atividades:dashboard")
    else:
        form = CadastroEstudanteForm()

    return render(request, "contas/cadastro.html", {"form": form})


@login_required
def perfil_view(request):
    perfil, _ = PerfilEstudante.objects.get_or_create(usuario=request.user)
    if request.method == "POST":
        form = PerfilEstudanteForm(request.POST, instance=perfil, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Perfil atualizado com sucesso.")
            return redirect("contas:perfil")
    else:
        form = PerfilEstudanteForm(instance=perfil, user=request.user)

    return render(request, "contas/perfil.html", {"form": form, "perfil": perfil})