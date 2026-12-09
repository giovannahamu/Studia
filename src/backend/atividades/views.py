import csv
from datetime import datetime, timedelta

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


def _parse_data_flexivel(valor):
    texto = (valor or "").strip()
    if not texto:
        return None
    for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(texto, fmt).date()
        except ValueError:
            continue
    return None


def sanitizar_celula_csv(valor):
    """Neutraliza CSV/Formula Injection prefixando celulas iniciadas por caracteres perigosos."""
    texto = "" if valor is None else str(valor)
    if texto and texto[0] in ("=", "+", "-", "@", "\t", "\r"):
        return f"'{texto}"
    return texto


def _filtrar_atividades_periodo(qs, request):
    data_inicio = _parse_data_flexivel(request.GET.get("data_inicio"))
    data_fim = _parse_data_flexivel(request.GET.get("data_fim"))
    if data_inicio:
        qs = qs.filter(data_entrega__gte=data_inicio)
    if data_fim:
        qs = qs.filter(data_entrega__lte=data_fim)
    return qs, data_inicio, data_fim


def _gerar_pdf_simples(linhas_texto):
    """Gera um documento PDF 1.4 valido sem dependencias nativas externas."""
    def esc(s):
        s_latin = s.encode("latin-1", "replace").decode("latin-1")
        return s_latin.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")

    comandos = ["BT", "/F1 10 Tf", "40 800 Td", "14 TL"]
    for idx, linha in enumerate(linhas_texto[:50]):
        if idx == 0:
            comandos.append(f"({esc(linha)}) Tj")
        else:
            comandos.append(f"T* ({esc(linha)}) Tj")
    comandos.append("ET")
    stream = "\n".join(comandos).encode("latin-1")

    objetos = [
        b"1 0 obj << /Type /Catalog /Pages 2 0 R >> endobj\n",
        b"2 0 obj << /Type /Pages /Kids [3 0 R] /Count 1 >> endobj\n",
        b"3 0 obj << /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >> endobj\n",
        f"4 0 obj << /Length {len(stream)} >> stream\n".encode("latin-1") + stream + b"\nendstream endobj\n",
        b"5 0 obj << /Type /Font /Subtype /Type1 /BaseFont /Helvetica >> endobj\n",
    ]

    pdf = bytearray(b"%PDF-1.4\n")
    offsets = [0]
    for obj in objetos:
        offsets.append(len(pdf))
        pdf.extend(obj)

    xref_pos = len(pdf)
    pdf.extend(f"xref\n0 {len(offsets)}\n".encode("latin-1"))
    pdf.extend(b"0000000000 65535 f \n")
    for off in offsets[1:]:
        pdf.extend(f"{off:010d} 00000 n \n".encode("latin-1"))

    pdf.extend(
        f"trailer << /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{xref_pos}\n%%EOF\n".encode("latin-1")
    )
    return bytes(pdf)


def home_view(request):
    if request.user.is_authenticated:
        return redirect("atividades:dashboard")
    return render(request, "atividades/home.html")


@login_required
def dashboard_view(request):
    hoje = timezone.localdate()
    limite_7_dias = hoje + timedelta(days=7)

    atividades_usuario = (
        Atividade.objects.filter(usuario=request.user)
        .select_related("disciplina")
        .ordenado_por_prioridade()
    )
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
    atividades = (
        Atividade.objects.filter(usuario=request.user)
        .select_related("disciplina")
        .ordenado_por_prioridade()
    )
    disciplinas = Disciplina.objects.filter(usuario=request.user)

    busca = request.GET.get("q", "").strip()
    disciplina_id = request.GET.get("disciplina", "").strip()
    status_filtro = request.GET.get("status", "").strip()
    prioridade_filtro = request.GET.get("prioridade", "").strip()
    data_filtro_raw = request.GET.get("data", "").strip()

    if busca:
        filtro_q = (
            Q(titulo__icontains=busca)
            | Q(descricao__icontains=busca)
            | Q(disciplina__nome__icontains=busca)
            | Q(nome_feriado__icontains=busca)
        )
        dt_busca = _parse_data_flexivel(busca)
        if dt_busca:
            filtro_q |= Q(data_entrega=dt_busca)
        atividades = atividades.filter(filtro_q)

    if disciplina_id:
        if disciplina_id.isdigit():
            atividades = atividades.filter(disciplina_id=int(disciplina_id))
        else:
            atividades = atividades.none()

    if status_filtro:
        atividades = atividades.filter(status=status_filtro)
    if prioridade_filtro:
        atividades = atividades.filter(prioridade=prioridade_filtro)

    data_filtro = _parse_data_flexivel(data_filtro_raw)
    if data_filtro:
        atividades = atividades.filter(data_entrega=data_filtro)

    atividades, data_inicio, data_fim = _filtrar_atividades_periodo(atividades, request)

    contexto = {
        "atividades": atividades,
        "disciplinas": disciplinas,
        "hoje": hoje,
        "busca": busca,
        "disciplina_id": disciplina_id,
        "status_filtro": status_filtro,
        "prioridade_filtro": prioridade_filtro,
        "data_filtro": data_filtro.isoformat() if data_filtro else "",
        "data_inicio": data_inicio.isoformat() if data_inicio else "",
        "data_fim": data_fim.isoformat() if data_fim else "",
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
                    f"Atividade salva! Atencao: a data de entrega cai no feriado nacional '{atividade.nome_feriado}'.",
                )
            elif not info_feriado["api_disponivel"]:
                messages.info(
                    request,
                    "Atividade salva! Nao foi possivel consultar a BrasilAPI no momento (modo offline).",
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
                    f"Atividade atualizada! Atencao: a entrega cai no feriado '{atividade.nome_feriado}'.",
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
            messages.success(request, f"Atividade '{atividade.titulo}' concluida!")
        atividade.save(update_fields=["status", "concluida_em", "atualizado_em"])
    return redirect(request.META.get("HTTP_REFERER") or "atividades:atividade_lista")


@login_required
def atividade_excluir_view(request, pk):
    atividade = get_object_or_404(Atividade, pk=pk, usuario=request.user)
    if request.method == "POST":
        titulo = atividade.titulo
        atividade.delete()
        messages.success(request, f"Atividade '{titulo}' excluida.")
        return redirect("atividades:atividade_lista")

    return render(
        request,
        "atividades/confirmar_exclusao.html",
        {
            "objeto": atividade.titulo,
            "tipo_objeto": "atividade academica",
            "url_cancelar": "atividades:atividade_lista",
        },
    )


# --- RELATORIO CONSOLIDADO E EXPORTACOES (CSV + PDF) ---

@login_required
def relatorio_view(request):
    hoje = timezone.localdate()
    atividades_base = (
        Atividade.objects.filter(usuario=request.user)
        .select_related("disciplina")
        .ordenado_por_prioridade()
    )
    atividades, data_inicio, data_fim = _filtrar_atividades_periodo(atividades_base, request)

    filtro_periodo_q = Q(atividades__usuario=request.user)
    if data_inicio:
        filtro_periodo_q &= Q(atividades__data_entrega__gte=data_inicio)
    if data_fim:
        filtro_periodo_q &= Q(atividades__data_entrega__lte=data_fim)

    resumo_disciplinas = (
        Disciplina.objects.filter(usuario=request.user)
        .annotate(
            total=Count("atividades", filter=filtro_periodo_q),
            concluidas=Count(
                "atividades",
                filter=filtro_periodo_q & Q(atividades__status=Atividade.Status.CONCLUIDA),
            ),
            pendentes=Count(
                "atividades",
                filter=filtro_periodo_q & ~Q(atividades__status=Atividade.Status.CONCLUIDA),
            ),
            horas_totais=Sum("atividades__horas_estimadas", filter=filtro_periodo_q),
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
        "data_inicio": data_inicio.isoformat() if data_inicio else "",
        "data_fim": data_fim.isoformat() if data_fim else "",
    }
    return render(request, "atividades/relatorio.html", contexto)


@login_required
def relatorio_csv_view(request):
    atividades_base = (
        Atividade.objects.filter(usuario=request.user)
        .select_related("disciplina")
        .ordenado_por_prioridade()
    )
    atividades, _, _ = _filtrar_atividades_periodo(atividades_base, request)

    response = HttpResponse(content_type="text/csv; charset=utf-8")
    response["Content-Disposition"] = 'attachment; filename="studia_relatorio_atividades.csv"'
    response.write("\ufeff")

    writer = csv.writer(response, delimiter=";")
    writer.writerow([
        "Disciplina",
        "Codigo",
        "Titulo",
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
            sanitizar_celula_csv(item.disciplina.nome),
            sanitizar_celula_csv(item.disciplina.codigo),
            sanitizar_celula_csv(item.titulo),
            sanitizar_celula_csv(item.get_tipo_display()),
            sanitizar_celula_csv(item.get_prioridade_display()),
            sanitizar_celula_csv(item.get_status_display()),
            item.data_entrega.strftime("%d/%m/%Y"),
            str(item.horas_estimadas).replace(".", ","),
            "Sim" if item.eh_feriado else "Nao",
            sanitizar_celula_csv(item.nome_feriado),
        ])

    return response


@login_required
def relatorio_pdf_view(request):
    atividades_base = (
        Atividade.objects.filter(usuario=request.user)
        .select_related("disciplina")
        .ordenado_por_prioridade()
    )
    atividades, data_inicio, data_fim = _filtrar_atividades_periodo(atividades_base, request)

    linhas = [
        f"STUDIA - Relatorio de Atividades Academicas ({request.user.username})",
        f"Periodo: {data_inicio or 'Inicio'} ate {data_fim or 'Atual'} | Total: {atividades.count()} atividade(s)",
        "-" * 85,
    ]
    for item in atividades:
        feriado_txt = f" [Feriado: {item.nome_feriado}]" if item.eh_feriado else ""
        linhas.append(
            f"{item.data_entrega.strftime('%d/%m/%Y')} | {item.prioridade:<5} | {item.status:<12} | "
            f"{item.disciplina.nome[:22]} | {item.titulo[:30]}{feriado_txt}"
        )

    pdf_bytes = _gerar_pdf_simples(linhas)
    response = HttpResponse(pdf_bytes, content_type="application/pdf")
    response["Content-Disposition"] = 'attachment; filename="studia_relatorio_atividades.pdf"'
    return response
