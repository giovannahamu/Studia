import logging
from datetime import date, datetime
import requests
from .models import FeriadoCache

logger = logging.getLogger(__name__)

BRASILAPI_FERIADOS_URL = "https://brasilapi.com.br/api/feriados/v1/{ano}"
REQUEST_TIMEOUT_SECONDS = 5


def sincronizar_feriados_ano(ano: int) -> bool:
    """
    Busca os feriados nacionais do ano na BrasilAPI e salva em FeriadoCache.
    Retorna True se o cache estiver disponível (já existente ou sincronizado agora),
    ou False caso a API externa falhe e não haja cache local.
    """
    if FeriadoCache.objects.filter(ano=ano).exists():
        return True

    url = BRASILAPI_FERIADOS_URL.format(ano=ano)
    try:
        response = requests.get(url, timeout=REQUEST_TIMEOUT_SECONDS)
        response.raise_for_status()
        dados = response.json()

        if not isinstance(dados, list):
            logger.warning("Resposta inesperada da BrasilAPI para o ano %s: %s", ano, dados)
            return False

        for item in dados:
            data_str = item.get("date")
            nome = item.get("name", "").strip()
            tipo = item.get("type", "national").strip()
            if not data_str or not nome:
                continue

            data_obj = datetime.strptime(data_str, "%Y-%m-%d").date()
            FeriadoCache.objects.update_or_create(
                data=data_obj,
                defaults={
                    "nome": nome[:120],
                    "tipo": tipo[:30],
                    "ano": data_obj.year,
                },
            )
        return True

    except requests.RequestException as exc:
        logger.warning(
            "Falha ao consultar BrasilAPI para o ano %s (fallback ativado): %s",
            ano,
            exc,
        )
        return False
    except (ValueError, KeyError) as exc:
        logger.warning(
            "Erro ao processar JSON da BrasilAPI para o ano %s: %s",
            ano,
            exc,
        )
        return False


def verificar_feriado_nacional(data_entrega: date) -> dict:
    """
    Verifica se `data_entrega` cai em um feriado nacional brasileiro.
    Retorna um dicionário padronizado:
    {
        "eh_feriado": bool,
        "nome_feriado": str,
        "api_disponivel": bool,
    }
    """
    if not data_entrega:
        return {"eh_feriado": False, "nome_feriado": "", "api_disponivel": True}

    api_ok = sincronizar_feriados_ano(data_entrega.year)
    feriado = FeriadoCache.objects.filter(data=data_entrega).first()

    if feriado:
        return {
            "eh_feriado": True,
            "nome_feriado": feriado.nome,
            "api_disponivel": api_ok,
        }

    return {
        "eh_feriado": False,
        "nome_feriado": "",
        "api_disponivel": api_ok,
    }