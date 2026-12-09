from datetime import datetime
from django.db.models import Q
from django.utils import timezone
from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Atividade, Disciplina
from .serializers import AtividadeSerializer, DisciplinaSerializer
from .services import verificar_feriado_nacional


def _parse_data_iso(valor):
    try:
        return datetime.strptime(valor.strip(), "%Y-%m-%d").date()
    except (ValueError, AttributeError):
        return None


class DisciplinaViewSet(viewsets.ModelViewSet):
    serializer_class = DisciplinaSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Disciplina.objects.filter(usuario=self.request.user)

    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)


class AtividadeViewSet(viewsets.ModelViewSet):
    serializer_class = AtividadeSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        qs = (
            Atividade.objects.filter(usuario=self.request.user)
            .select_related("disciplina")
            .ordenado_por_prioridade()
        )

        busca = self.request.query_params.get("q", "").strip()
        disciplina_id = self.request.query_params.get("disciplina", "").strip()
        status_param = self.request.query_params.get("status", "").strip()
        prioridade = self.request.query_params.get("prioridade", "").strip()
        data_exata = self.request.query_params.get("data", "").strip()
        data_inicio = self.request.query_params.get("data_inicio", "").strip()
        data_fim = self.request.query_params.get("data_fim", "").strip()

        if busca:
            filtro_busca = (
                Q(titulo__icontains=busca)
                | Q(descricao__icontains=busca)
                | Q(disciplina__nome__icontains=busca)
            )
            dt_busca = _parse_data_iso(busca)
            if dt_busca:
                filtro_busca |= Q(data_entrega=dt_busca)
            qs = qs.filter(filtro_busca)

        if disciplina_id:
            if not disciplina_id.isdigit():
                raise ValidationError({"disciplina": "O parametro 'disciplina' deve ser um ID numerico inteiro."})
            qs = qs.filter(disciplina_id=int(disciplina_id))

        if status_param:
            qs = qs.filter(status=status_param)
        if prioridade:
            qs = qs.filter(prioridade=prioridade)

        if data_exata:
            dt = _parse_data_iso(data_exata)
            if not dt:
                raise ValidationError({"data": "Formato de data invalido. Use YYYY-MM-DD."})
            qs = qs.filter(data_entrega=dt)

        if data_inicio:
            dt_ini = _parse_data_iso(data_inicio)
            if not dt_ini:
                raise ValidationError({"data_inicio": "Formato de data invalido. Use YYYY-MM-DD."})
            qs = qs.filter(data_entrega__gte=dt_ini)

        if data_fim:
            dt_f = _parse_data_iso(data_fim)
            if not dt_f:
                raise ValidationError({"data_fim": "Formato de data invalido. Use YYYY-MM-DD."})
            qs = qs.filter(data_entrega__lte=dt_f)

        return qs

    def perform_create(self, serializer):
        instancia = serializer.save(usuario=self.request.user)
        if instancia.status == Atividade.Status.CONCLUIDA and not instancia.concluida_em:
            instancia.concluida_em = timezone.now()
            instancia.save(update_fields=["concluida_em"])

    def perform_update(self, serializer):
        instancia = serializer.save()
        if instancia.status == Atividade.Status.CONCLUIDA and not instancia.concluida_em:
            instancia.concluida_em = timezone.now()
            instancia.save(update_fields=["concluida_em"])
        elif instancia.status != Atividade.Status.CONCLUIDA and instancia.concluida_em:
            instancia.concluida_em = None
            instancia.save(update_fields=["concluida_em"])

    @action(detail=True, methods=["post"])
    def concluir(self, request, pk=None):
        atividade = self.get_object()
        atividade.status = Atividade.Status.CONCLUIDA
        atividade.concluida_em = timezone.now()
        atividade.save(update_fields=["status", "concluida_em", "atualizado_em"])
        return Response(self.get_serializer(atividade).data)


class VerificarFeriadoAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        data_str = request.query_params.get("data", "").strip()
        if not data_str:
            return Response(
                {"erro": "Informe o parametro 'data' no formato YYYY-MM-DD."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        data_obj = _parse_data_iso(data_str)
        if not data_obj:
            return Response(
                {"erro": "Formato de data invalido. Use YYYY-MM-DD."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        resultado = verificar_feriado_nacional(data_obj)
        return Response({"data": data_str, **resultado})
