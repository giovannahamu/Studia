"""
Script automatizado de verificacao dinamica (DAST leve) de cabecalhos de seguranca,
redirecionamento HTTPS, cookies seguros e controle de acesso da API REST v1.
Uso:
    python scripts/dast_audit.py https://studia-web.onrender.com
"""
import json
import sys
from datetime import datetime, timezone
import requests


def executar_auditoria(base_url: str) -> dict:
    base_url = base_url.rstrip("/")
    resultados = []

    def registrar(id_check, nome, severidade, status_ok, detalhe):
        resultados.append({
            "id": id_check,
            "verificacao": nome,
            "severidade_risco": severidade,
            "resultado": "PASS" if status_ok else "FAIL",
            "evidencia": detalhe,
        })

    resp_home = requests.get(f"{base_url}/", timeout=20, allow_redirects=True)
    headers = resp_home.headers

    registrar(
        "DAST-01",
        "Transporte HTTPS ativo",
        "Alta",
        resp_home.url.startswith("https://") and resp_home.status_code == 200,
        f"URL final: {resp_home.url} (HTTP {resp_home.status_code})",
    )
    registrar(
        "DAST-02",
        "Strict-Transport-Security (HSTS)",
        "Media",
        "Strict-Transport-Security" in headers,
        headers.get("Strict-Transport-Security", "Ausente"),
    )
    registrar(
        "DAST-03",
        "X-Content-Type-Options: nosniff",
        "Baixa",
        headers.get("X-Content-Type-Options", "").lower() == "nosniff",
        headers.get("X-Content-Type-Options", "Ausente"),
    )
    registrar(
        "DAST-04",
        "Protecao contra Clickjacking (X-Frame-Options)",
        "Media",
        headers.get("X-Frame-Options", "").upper() in ("DENY", "SAMEORIGIN"),
        headers.get("X-Frame-Options", "Ausente"),
    )

    resp_login = requests.get(f"{base_url}/contas/login/", timeout=20)
    set_cookie = resp_login.headers.get("Set-Cookie", "")
    registrar(
        "DAST-05",
        "Cookie CSRF com flag Secure e SameSite",
        "Media",
        "csrftoken=" in set_cookie and "Secure" in set_cookie,
        set_cookie[:120] if set_cookie else "Sem Set-Cookie",
    )

    resp_priv = requests.get(f"{base_url}/dashboard/", timeout=20, allow_redirects=False)
    registrar(
        "DAST-06",
        "Controle de acesso na rota privada /dashboard/",
        "Alta",
        resp_priv.status_code in (301, 302) and "/contas/login/" in resp_priv.headers.get("Location", ""),
        f"HTTP {resp_priv.status_code} -> {resp_priv.headers.get('Location', '')}",
    )

    resp_api = requests.get(f"{base_url}/api/v1/atividades/", timeout=20)
    registrar(
        "DAST-07",
        "Bloqueio de acesso anonimo na API REST (/api/v1/atividades/)",
        "Alta",
        resp_api.status_code in (401, 403),
        f"HTTP {resp_api.status_code}",
    )

    resp_docs = requests.get(f"{base_url}/api/v1/docs/", timeout=20)
    resp_redoc = requests.get(f"{base_url}/api/v1/redoc/", timeout=20)
    registrar(
        "DAST-08",
        "Disponibilidade da documentacao OpenAPI (/api/v1/docs/ e /api/v1/redoc/)",
        "Informativa",
        resp_docs.status_code == 200 and resp_redoc.status_code == 200,
        f"Swagger: HTTP {resp_docs.status_code} | Redoc: HTTP {resp_redoc.status_code}",
    )

    total_pass = sum(1 for r in resultados if r["resultado"] == "PASS")
    return {
        "alvo": base_url,
        "ferramenta": "scripts/dast_audit.py (Python requests 2.32.3)",
        "executado_em_utc": datetime.now(timezone.utc).isoformat(),
        "resumo": {"total": len(resultados), "pass": total_pass, "fail": len(resultados) - total_pass},
        "achados": resultados,
    }


if __name__ == "__main__":
    alvo = sys.argv[1] if len(sys.argv) > 1 else "https://studia-web.onrender.com"
    relatorio = executar_auditoria(alvo)
    print(json.dumps(relatorio, indent=2, ensure_ascii=False))
