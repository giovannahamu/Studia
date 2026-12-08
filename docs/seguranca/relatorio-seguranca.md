# Relatorio de Analise de Seguranca (SAST e DAST) - Studia

## 1. Identificacao da Avaliacao

- **Aplicacao:** Studia - Gestao Academica e Organizacao de Estudos
- **Repositorio:** https://github.com/giovannahamu/Studia
- **Ambiente Publicado (Alvo DAST):** https://studia-web.onrender.com
- **Data da Execucao:** 08/12/2026
- **Escopo:** Codigo-fonte backend Python/Django (src/backend, 1.340 linhas) e aplicacao publicada em HTTPS.
- **Evidencias Brutas:** docs/seguranca/sast_bandit.txt e docs/seguranca/dast_resultado.json

## 2. Analise Estatica de Seguranca (SAST)

- **Ferramenta:** Bandit 1.9.4
- **Comando:** python -m bandit -r . -x ./.venv,./**/migrations,./**/tests.py
- **Achado inicial (B105 - Low / CWE-259):** Fallback estatico de SECRET_KEY em modo DEBUG em config/settings.py.
- **Correcao:** Substituido por geracao dinamica via secrets.token_urlsafe(50) quando DEBUG=True.
- **Nova Verificacao:** No issues identified (0 High, 0 Medium, 0 Low) em 1.340 linhas analisadas.

## 3. Analise Dinamica de Seguranca (DAST)

- **Alvo Autorizado:** https://studia-web.onrender.com
- **Resultados em Producao:**
  - [PASS] Conexao HTTPS e HTTP 200 na pagina de login
  - [PASS] X-Frame-Options: DENY
  - [PASS] X-Content-Type-Options: nosniff
  - [PASS] Referrer-Policy: same-origin
  - [PASS] Emissao de cookie csrftoken
  - [PASS] Bloqueio de POST sem CSRF token (HTTP 403)
  - [PASS] Bloqueio da API /api/v1/atividades/ sem autenticacao (HTTP 403)
  - [PASS] API /api/v1/atividades/ autenticada com usuario avaliador (HTTP 200, 4 itens isolados)
  - [PASS] DEBUG=False em paginas 404 (sem traceback tecnico)
  - [PASS] Bloqueio de /.env, /.git/config e /db.sqlite3 (HTTP 404)
