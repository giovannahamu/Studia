import re
from decimal import Decimal
from django import forms
from .models import Atividade, Disciplina


class DisciplinaForm(forms.ModelForm):
    class Meta:
        model = Disciplina
        fields = ("nome", "codigo", "professor", "cor_hex")
        widgets = {
            "nome": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Ex.: Desenvolvimento Web"}
            ),
            "codigo": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Ex.: ENG-402"}
            ),
            "professor": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Ex.: Prof. Carlos Silva"}
            ),
            "cor_hex": forms.TextInput(
                attrs={"type": "color", "class": "form-control form-control-color"}
            ),
        }

    def __init__(self, *args, **kwargs):
        self.usuario = kwargs.pop("usuario", None)
        super().__init__(*args, **kwargs)

    def clean_nome(self):
        nome = self.cleaned_data["nome"].strip()
        if self.usuario:
            qs = Disciplina.objects.filter(usuario=self.usuario, nome__iexact=nome)
            if self.instance and self.instance.pk:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise forms.ValidationError("Voce ja possui uma disciplina com este nome.")
        return nome

    def clean_cor_hex(self):
        cor = (self.cleaned_data.get("cor_hex") or "").strip()
        if not re.match(r"^#[0-9A-Fa-f]{6}$", cor):
            raise forms.ValidationError("Informe uma cor hexadecimal valida no formato #RRGGBB.")
        return cor.upper()


class AtividadeForm(forms.ModelForm):
    class Meta:
        model = Atividade
        fields = (
            "disciplina",
            "titulo",
            "tipo",
            "prioridade",
            "status",
            "data_entrega",
            "horas_estimadas",
            "descricao",
        )
        widgets = {
            "disciplina": forms.Select(attrs={"class": "form-select"}),
            "titulo": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Ex.: Entrega da API REST"}
            ),
            "tipo": forms.Select(attrs={"class": "form-select"}),
            "prioridade": forms.Select(attrs={"class": "form-select"}),
            "status": forms.Select(attrs={"class": "form-select"}),
            "data_entrega": forms.DateInput(
                format="%Y-%m-%d",
                attrs={"type": "date", "class": "form-control"},
            ),
            "horas_estimadas": forms.NumberInput(
                attrs={"class": "form-control", "step": "0.5", "min": "0.1", "max": "100"}
            ),
            "descricao": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                    "placeholder": "Requisitos, links ou observacoes da entrega...",
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        usuario = kwargs.pop("usuario", None)
        super().__init__(*args, **kwargs)
        if usuario:
            self.fields["disciplina"].queryset = Disciplina.objects.filter(usuario=usuario)

    def clean_horas_estimadas(self):
        horas = self.cleaned_data.get("horas_estimadas")
        if horas is None or horas <= Decimal("0"):
            raise forms.ValidationError("As horas estimadas devem ser maiores que zero.")
        return horas
