import re
from decimal import Decimal
from rest_framework import serializers
from .models import Atividade, Disciplina
from .services import verificar_feriado_nacional


class DisciplinaSerializer(serializers.ModelSerializer):
    total_atividades = serializers.IntegerField(source="atividades.count", read_only=True)

    class Meta:
        model = Disciplina
        fields = [
            "id",
            "nome",
            "codigo",
            "professor",
            "cor_hex",
            "total_atividades",
            "criado_em",
        ]
        read_only_fields = ["id", "criado_em", "total_atividades"]

    def validate_nome(self, value):
        usuario = self.context["request"].user
        qs = Disciplina.objects.filter(usuario=usuario, nome__iexact=value.strip())
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError("Voce ja cadastrou uma disciplina com este nome.")
        return value.strip()

    def validate_cor_hex(self, value):
        cor = (value or "").strip()
        if not re.match(r"^#[0-9A-Fa-f]{6}$", cor):
            raise serializers.ValidationError("Informe uma cor hexadecimal valida no formato #RRGGBB.")
        return cor.upper()


class AtividadeSerializer(serializers.ModelSerializer):
    disciplina_nome = serializers.CharField(source="disciplina.nome", read_only=True)
    disciplina_cor = serializers.CharField(source="disciplina.cor_hex", read_only=True)

    class Meta:
        model = Atividade
        fields = [
            "id",
            "disciplina",
            "disciplina_nome",
            "disciplina_cor",
            "titulo",
            "descricao",
            "tipo",
            "prioridade",
            "status",
            "data_entrega",
            "horas_estimadas",
            "eh_feriado",
            "nome_feriado",
            "concluida_em",
            "criado_em",
            "atualizado_em",
        ]
        read_only_fields = [
            "id",
            "disciplina_nome",
            "disciplina_cor",
            "eh_feriado",
            "nome_feriado",
            "criado_em",
            "atualizado_em",
        ]

    def validate_disciplina(self, disciplina):
        usuario = self.context["request"].user
        if disciplina.usuario != usuario:
            raise serializers.ValidationError("Disciplina invalida para o usuario autenticado.")
        return disciplina

    def validate_horas_estimadas(self, value):
        if value is None or value <= Decimal("0"):
            raise serializers.ValidationError("As horas estimadas devem ser maiores que zero.")
        return value

    def _aplicar_feriado(self, validated_data):
        data_entrega = validated_data.get(
            "data_entrega",
            self.instance.data_entrega if self.instance else None,
        )
        if data_entrega:
            info = verificar_feriado_nacional(data_entrega)
            validated_data["eh_feriado"] = info["eh_feriado"]
            validated_data["nome_feriado"] = info["nome_feriado"]
        return validated_data

    def create(self, validated_data):
        validated_data = self._aplicar_feriado(validated_data)
        return super().create(validated_data)

    def update(self, instance, validated_data):
        validated_data = self._aplicar_feriado(validated_data)
        return super().update(instance, validated_data)
