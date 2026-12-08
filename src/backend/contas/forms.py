from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import PerfilEstudante


class CadastroEstudanteForm(UserCreationForm):
    first_name = forms.CharField(
        max_length=80,
        required=True,
        label="Nome",
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Seu primeiro nome"}),
    )
    last_name = forms.CharField(
        max_length=80,
        required=False,
        label="Sobrenome",
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Seu sobrenome"}),
    )
    email = forms.EmailField(
        required=True,
        label="E-mail institucional ou pessoal",
        widget=forms.EmailInput(attrs={"class": "form-control", "placeholder": "voce@exemplo.com"}),
    )
    curso = forms.CharField(
        max_length=120,
        required=False,
        label="Curso",
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Ex.: Engenharia de Software"}),
    )
    instituicao = forms.CharField(
        max_length=120,
        required=False,
        label="Instituição",
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Ex.: UniCEUB"}),
    )

    class Meta:
        model = User
        fields = ("username", "first_name", "last_name", "email", "password1", "password2")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name in ("username", "password1", "password2"):
            self.fields[field_name].widget.attrs.update({"class": "form-control"})

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Este e-mail já está cadastrado.")
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.first_name = self.cleaned_data["first_name"].strip()
        user.last_name = self.cleaned_data["last_name"].strip()
        user.email = self.cleaned_data["email"].strip().lower()
        if commit:
            user.save()
            perfil, _ = PerfilEstudante.objects.get_or_create(usuario=user)
            perfil.curso = self.cleaned_data.get("curso", "").strip()
            perfil.instituicao = self.cleaned_data.get("instituicao", "").strip()
            perfil.save()
        return user


class PerfilEstudanteForm(forms.ModelForm):
    first_name = forms.CharField(
        max_length=80,
        required=True,
        label="Nome",
        widget=forms.TextInput(attrs={"class": "form-control"}),
    )
    last_name = forms.CharField(
        max_length=80,
        required=False,
        label="Sobrenome",
        widget=forms.TextInput(attrs={"class": "form-control"}),
    )
    email = forms.EmailField(
        required=True,
        label="E-mail",
        widget=forms.EmailInput(attrs={"class": "form-control"}),
    )

    class Meta:
        model = PerfilEstudante
        fields = ("curso", "instituicao", "meta_semanal_horas")
        widgets = {
            "curso": forms.TextInput(attrs={"class": "form-control"}),
            "instituicao": forms.TextInput(attrs={"class": "form-control"}),
            "meta_semanal_horas": forms.NumberInput(attrs={"class": "form-control", "min": 1, "max": 100}),
        }

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop("user")
        super().__init__(*args, **kwargs)
        self.fields["first_name"].initial = self.user.first_name
        self.fields["last_name"].initial = self.user.last_name
        self.fields["email"].initial = self.user.email

    def save(self, commit=True):
        perfil = super().save(commit=False)
        self.user.first_name = self.cleaned_data["first_name"].strip()
        self.user.last_name = self.cleaned_data["last_name"].strip()
        self.user.email = self.cleaned_data["email"].strip().lower()
        if commit:
            self.user.save()
            perfil.save()
        return perfil