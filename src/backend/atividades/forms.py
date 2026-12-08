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
                raise forms.ValidationError("Você já possui uma disciplina com este nome.")
        return nome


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
                attrs={"class": "form-control", "step": "0.5", "min": "0.5", "max": "100"}
            ),
            "descricao": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                    "placeholder": "Requisitos, links ou observações da entrega...",
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        usuario = kwargs.pop("usuario", None)
        super().__init__(*args, **kwargs)
        if usuario:
            self.fields["disciplina"].queryset = Disciplina.objects.filter(usuario=usuario)