import csv
from datetime import timedelta

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q, Sum
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from contas.models import PerfilEstudante
from .forms import AtividadeForm, DisciplinaForm
from .models import Atividade, Disciplina
from .services import verificar_feriado_nacional


def home_view(request):
    if request.user.is_authenticated:
        return redirect("atividades:dashboard")
    return render(request, "atividades/home.html")


@login_required
def dashboard_view(request):
    hoje = timezone.localdate()
    limite_7_dias = hoje + timedelta(days=7)

    atividades_usuario = Atividade.objects.filter(usuario=request.user).select_related("disciplina")
    disciplinas_usuario = Disciplina.objects.filter(usuario=request.user)
    perfil, _ = PerfilEstudante.objects.get_or_create(usuario=request.user)

    total_atividades = atividades_usuario.count()
    concluidas = atividades_usuario.filter(status=Atividade.Status.CONCLUIDA).count()
    pendentes = atividades_usuario.exclude(status=Atividade.Status.CONCLUIDA).count()
    atrasadas = atividades_usuario.filter(
        data_entrega__lt=hoje
    ).exclude(status=Atividade.Status.CONCLUIDA).count()

    taxa_conclusao = round((concluidas / total_atividades) * 100) if total_atividades > 0 else 0

    proximas_entregas = atividades_usuario.filter(
        data_entrega__gte=hoje,
        data_entrega__lte=limite_7_dias,
    ).exclude(status=Atividade.Status.CONCLUIDA)[:6]

    entregas_atrasadas = atividades_usuario.filter(
        data_entrega__lt=hoje
    ).exclude(status=Atividade.Status.CONCLUIDA)[:5]

    horas_planejadas = (
        atividades_usuario.exclude(status=Atividade.Status.CONCLUIDA).aggregate(
            total=Sum("horas_estimadas")
        )["total"]
        or 0
    )

    contexto = {
        "hoje": hoje,
        "perfil": perfil,
        "total_disciplinas": disciplinas_usuario.count(),
        "total_atividades": total_atividades,
        "concluidas": concluidas,
        "pendentes": pendentes,
        "atrasadas": atrasadas,
        "taxa_conclusao": taxa_conclusao,
        "horas_planejadas": horas_planejadas,
        "proximas_entregas": proximas_entregas,
        "entregas_atrasadas": entregas_atrasadas,
    }
    return render(request, "atividades/dashboard.html", contexto)


# --- CRUD DISCIPLINAS ---

@login_required
def disciplina_lista_view(request):
    disciplinas = Disciplina.objects.filter(usuario=request.user).annotate(
        total_atividades=Count("atividades"),
        pendentes_count=Count(
            "atividades",
            filter=~Q(atividades__status=Atividade.Status.CONCLUIDA),
        ),
    )
    return render(request, "atividades/disciplinas_lista.html", {"disciplinas": disciplinas})


@login_required
def disciplina_criar_view(request):
    if request.method == "POST":
        form = DisciplinaForm(request.POST, usuario=request.user)
        if form.is_valid():
            disciplina = form.save(commit=False)
            disciplina.usuario = request.user
            disciplina.save()
            messages.success(request, f"Disciplina '{disciplina.nome}' cadastrada com sucesso!")
            return redirect("atividades:disciplina_lista")
    else:
        form = DisciplinaForm(usuario=request.user)

    return render(
        request,
        "atividades/disciplina_form.html",
        {"form": form, "titulo_pagina": "Nova Disciplina"},
    )


@login_required
def disciplina_editar_view(request, pk):
    disciplina = get_object_or_404(Disciplina, pk=pk, usuario=request.user)
    if request.method == "POST":
        form = DisciplinaForm(request.POST, instance=disciplina, usuario=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, f"Disciplina '{disciplina.nome}' atualizada!")
            return redirect("atividades:disciplina_lista")
    else:
        form = DisciplinaForm(instance=disciplina, usuario=request.user)

    return render(
        request,
        "atividades/disciplina_form.html",
        {"form": form, "titulo_pagina": f"Editar: {disciplina.nome}"},
    )


@login_required
def disciplina_excluir_view(request, pk):
    disciplina = get_object_or_404(Disciplina, pk=pk, usuario=request.user)
    if request.method == "POST":
        nome = disciplina.nome
        disciplina.delete()
        messages.success(request, f"Disciplina '{nome}' removida.")
        return redirect("atividades:disciplina_lista")

    return render(
        request,
        "atividades/confirmar_exclusao.html",
        {
            "objeto": disciplina.nome,
            "tipo_objeto": "disciplina (e todas as atividades vinculadas a ela)",
            "url_cancelar": "atividades:disciplina_lista",
        },
    )


# --- CRUD ATIVIDADES + BUSCA E FILTROS ---

@login_required
def atividade_lista_view(request):
    hoje = timezone.localdate()
    atividades = Atividade.objects.filter(usuario=request.user).select_related("disciplina")
    disciplinas = Disciplina.objects.filter(usuario=request.user)

    busca = request.GET.get("q", "").strip()
    disciplina_id = request.GET.get("disciplina", "").strip()
    status_filtro = request.GET.get("status", "").strip()
    prioridade_filtro = request.GET.get("prioridade", "").strip()

    if busca:
        atividades = atividades.filter(
            Q(titulo__icontains=busca)
            | Q(descricao__icontains=busca)
            | Q(disciplina__nome__icontains=busca)
            | Q(nome_feriado__icontains=busca)
        )
    if disciplina_id:
        atividades = atividades.filter(disciplina_id=disciplina_id)
    if status_filtro:
        atividades = atividades.filter(status=status_filtro)
    if prioridade_filtro:
        atividades = atividades.filter(prioridade=prioridade_filtro)

    contexto = {
        "atividades": atividades,
        "disciplinas": disciplinas,
        "hoje": hoje,
        "busca": busca,
        "disciplina_id": disciplina_id,
        "status_filtro": status_filtro,
        "prioridade_filtro": prioridade_filtro,
        "status_choices": Atividade.Status.choices,
        "prioridade_choices": Atividade.Prioridade.choices,
    }
    return render(request, "atividades/atividades_lista.html", contexto)


@login_required
def atividade_criar_view(request):
    if not Disciplina.objects.filter(usuario=request.user).exists():
        messages.info(request, "Cadastre pelo menos uma disciplina antes de criar uma atividade.")
        return redirect("atividades:disciplina_criar")

    if request.method == "POST":
        form = AtividadeForm(request.POST, usuario=request.user)
        if form.is_valid():
            atividade = form.save(commit=False)
            atividade.usuario = request.user

            info_feriado = verificar_feriado_nacional(atividade.data_entrega)
            atividade.eh_feriado = info_feriado["eh_feriado"]
            atividade.nome_feriado = info_feriado["nome_feriado"]

            if atividade.status == Atividade.Status.CONCLUIDA:
                atividade.concluida_em = timezone.now()

            atividade.save()

            if atividade.eh_feriado:
                messages.warning(
                    request,
                    f"Atividade salva! Atenção: a data de entrega cai no feriado nacional '{atividade.nome_feriado}'.",
                )
            elif not info_feriado["api_disponivel"]:
                messages.info(
                    request,
                    "Atividade salva! Não foi possível consultar a BrasilAPI no momento (modo offline).",
                )
            else:
                messages.success(request, f"Atividade '{atividade.titulo}' cadastrada com sucesso!")

            return redirect("atividades:atividade_lista")
    else:
        form = AtividadeForm(usuario=request.user)

    return render(
        request,
        "atividades/atividade_form.html",
        {"form": form, "titulo_pagina": "Nova Atividade"},
    )


@login_required
def atividade_editar_view(request, pk):
    atividade = get_object_or_404(Atividade, pk=pk, usuario=request.user)
    if request.method == "POST":
        form = AtividadeForm(request.POST, instance=atividade, usuario=request.user)
        if form.is_valid():
            atividade = form.save(commit=False)

            info_feriado = verificar_feriado_nacional(atividade.data_entrega)
            atividade.eh_feriado = info_feriado["eh_feriado"]
            atividade.nome_feriado = info_feriado["nome_feriado"]

            if atividade.status == Atividade.Status.CONCLUIDA and not atividade.concluida_em:
                atividade.concluida_em = timezone.now()
            elif atividade.status != Atividade.Status.CONCLUIDA:
                atividade.concluida_em = None

            atividade.save()

            if atividade.eh_feriado:
                messages.warning(
                    request,
                    f"Atividade atualizada! Atenção: a entrega cai no feriado '{atividade.nome_feriado}'.",
                )
            else:
                messages.success(request, f"Atividade '{atividade.titulo}' atualizada!")

            return redirect("atividades:atividade_lista")
    else:
        form = AtividadeForm(instance=atividade, usuario=request.user)

    return render(
        request,
        "atividades/atividade_form.html",
        {"form": form, "titulo_pagina": f"Editar: {atividade.titulo}"},
    )


@login_required
def atividade_concluir_view(request, pk):
    atividade = get_object_or_404(Atividade, pk=pk, usuario=request.user)
    if request.method == "POST":
        if atividade.status == Atividade.Status.CONCLUIDA:
            atividade.status = Atividade.Status.PENDENTE
            atividade.concluida_em = None
            messages.info(request, f"Atividade '{atividade.titulo}' reaberta como pendente.")
        else:
            atividade.status = Atividade.Status.CONCLUIDA
            atividade.concluida_em = timezone.now()
            messages.success(request, f"Atividade '{atividade.titulo}' concluída!")
        atividade.save(update_fields=["status", "concluida_em", "atualizado_em"])
    return redirect(request.META.get("HTTP_REFERER") or "atividades:atividade_lista")


@login_required
def atividade_excluir_view(request, pk):
    atividade = get_object_or_404(Atividade, pk=pk, usuario=request.user)
    if request.method == "POST":
        titulo = atividade.titulo
        atividade.delete()
        messages.success(request, f"Atividade '{titulo}' excluída.")
        return redirect("atividades:atividade_lista")

    return render(
        request,
        "atividades/confirmar_exclusao.html",
        {
            "objeto": atividade.titulo,
            "tipo_objeto": "atividade acadêmica",
            "url_cancelar": "atividades:atividade_lista",
        },
    )


# --- RELATÓRIO CONSOLIDADO E EXPORTAÇÃO CSV ---

@login_required
def relatorio_view(request):
    hoje = timezone.localdate()
    atividades = Atividade.objects.filter(usuario=request.user).select_related("disciplina")

    resumo_disciplinas = (
        Disciplina.objects.filter(usuario=request.user)
        .annotate(
            total=Count("atividades"),
            concluidas=Count(
                "atividades",
                filter=Q(atividades__status=Atividade.Status.CONCLUIDA),
            ),
            pendentes=Count(
                "atividades",
                filter=~Q(atividades__status=Atividade.Status.CONCLUIDA),
            ),
            horas_totais=Sum("atividades__horas_estimadas"),
        )
        .order_by("nome")
    )

    total_geral = atividades.count()
    total_concluidas = atividades.filter(status=Atividade.Status.CONCLUIDA).count()
    total_em_feriado = atividades.filter(eh_feriado=True).count()
    total_horas = atividades.aggregate(total=Sum("horas_estimadas"))["total"] or 0

    contexto = {
        "hoje": hoje,
        "atividades": atividades,
        "resumo_disciplinas": resumo_disciplinas,
        "total_geral": total_geral,
        "total_concluidas": total_concluidas,
        "total_em_feriado": total_em_feriado,
        "total_horas": total_horas,
    }
    return render(request, "atividades/relatorio.html", contexto)


@login_required
def relatorio_csv_view(request):
    atividades = Atividade.objects.filter(usuario=request.user).select_related("disciplina")

    response = HttpResponse(content_type="text/csv; charset=utf-8")
    response["Content-Disposition"] = 'attachment; filename="studia_relatorio_atividades.csv"'
    response.write("\ufeff")  # BOM UTF-8 para abrir com acentos corretos no Excel

    writer = csv.writer(response, delimiter=";")
    writer.writerow([
        "Disciplina",
        "Código",
        "Título",
        "Tipo",
        "Prioridade",
        "Status",
        "Data de Entrega",
        "Horas Estimadas",
        "Cai em Feriado",
        "Nome do Feriado",
    ])

    for item in atividades:
        writer.writerow([
            item.disciplina.nome,
            item.disciplina.codigo,
            item.titulo,
            item.get_tipo_display(),
            item.get_prioridade_display(),
            item.get_status_display(),
            item.data_entrega.strftime("%d/%m/%Y"),
            str(item.horas_estimadas).replace(".", ","),
            "Sim" if item.eh_feriado else "Não",
            item.nome_feriado,
        ])

    return response