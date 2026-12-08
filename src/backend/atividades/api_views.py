from datetime import datetime
from django.db.models import Q
from django.utils import timezone
from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Atividade, Disciplina
from .serializers import AtividadeSerializer, DisciplinaSerializer
from .services import verificar_feriado_nacional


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
        qs = Atividade.objects.filter(usuario=self.request.user).select_related("disciplina")

        busca = self.request.query_params.get("q", "").strip()
        disciplina_id = self.request.query_params.get("disciplina")
        status_param = self.request.query_params.get("status")
        prioridade = self.request.query_params.get("prioridade")

        if busca:
            qs = qs.filter(
                Q(titulo__icontains=busca)
                | Q(descricao__icontains=busca)
                | Q(disciplina__nome__icontains=busca)
            )
        if disciplina_id:
            qs = qs.filter(disciplina_id=disciplina_id)
        if status_param:
            qs = qs.filter(status=status_param)
        if prioridade:
            qs = qs.filter(prioridade=prioridade)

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
                {"erro": "Informe o parâmetro 'data' no formato YYYY-MM-DD."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        try:
            data_obj = datetime.strptime(data_str, "%Y-%m-%d").date()
        except ValueError:
            return Response(
                {"erro": "Formato de data inválido. Use YYYY-MM-DD."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        resultado = verificar_feriado_nacional(data_obj)
        return Response({"data": data_str, **resultado})