# Studia — Gestao Academica e Organizacao de Estudos

Aplicacao web full-stack desenvolvida em **Python / Django** para organizacao de disciplinas, prazos academicos e relatorios de estudo, com interface responsiva em **Bootstrap 5**, API REST documentada com **OpenAPI / Swagger** e integracao resiliente com a **BrasilAPI** para deteccao automatica de feriados nacionais.

## Links da Aplicacao Publicada (Producao HTTPS)

- **Aplicacao Web:** https://studia-web.onrender.com/
- **Documentacao da API (Swagger UI):** https://studia-web.onrender.com/api/docs/
- **Documentacao da API (Redoc):** https://studia-web.onrender.com/api/redoc/
- **Situacao Atual:** Fase 2 concluida, publicada em HTTPS e auditada (SAST + DAST).

### Conta de Demonstracao para Avaliacao

- **Usuario:** avaliador
- **Senha:** StudiaAvaliacao2026!

## Problema Atendido e Publico-Alvo

- **Problema:** Estudantes universitarios dispersam datas de entregas, provas e trabalhos entre anotacoes avulsas, dificultando a priorizacao e a identificacao de conflitos com feriados nacionais.
- **Publico-Alvo:** Estudantes de graduacao e pos-graduacao que precisam centralizar disciplinas, acompanhar prazos por prioridade/status e exportar relatorios academicos.

## Funcionalidades Principais

- **Autenticacao e Perfil Academico (contas):** Cadastro, login/logout, criacao automatica de perfil via signals e edicao de curso, instituicao e semestre.
- **Gestao de Disciplinas e Atividades (atividades):** CRUD completo com busca e filtros por status, prioridade e disciplina, alem de conclusao rapida.
- **Consumo de API Externa (BrasilAPI + FeriadoCache):** Alerta automatico quando a data de entrega cai em feriado nacional, com cache local em banco e fallback resiliente.
- **Exportacao de Relatorios:** Download de planilha CSV (UTF-8) com as atividades filtradas do estudante.
- **API REST Propria (/api/v1/):** Endpoints RESTful autenticados com respostas JSON e documentacao interativa OpenAPI/Swagger.

## Integrantes do Grupo

- Giovanna Hamu (@giovannahamu)
- Heleno Júnior (@HelenoJr05)
- Gabriel Takeuchi (@bielstak07)

## Tecnologias Empregadas

- **Backend:** Python 3.13, Django 6.1, Django REST Framework, drf-spectacular, Gunicorn, WhiteNoise
- **Frontend:** HTML5, CSS3 customizado, Bootstrap 5.3, Bootstrap Icons
- **Banco de Dados:** SQLite
- **Integracao Externa:** BrasilAPI (https://brasilapi.com.br/api/feriados/v1/{ano})
- **Testes e Seguranca:** unittest / APIClient, Bandit 1.9.4 (SAST), Auditoria Dinamica HTTPS (DAST)

## Documentacao e Evidencias

- [Diagrama de Arquitetura](docs/arquitetura/arquitetura.png)
- [Modelo Entidade-Relacionamento (ER)](docs/banco-de-dados/modelo_er.png)
- [Relatorio de Seguranca SAST e DAST](docs/seguranca/relatorio-seguranca.md)

## Variaveis de Ambiente Necessarias

| Variavel | Obrigatoria | Descricao | Exemplo |
| :--- | :---: | :--- | :--- |
| SECRET_KEY | Sim (prod) | Chave criptografica do Django (gerada via secrets em DEBUG=True) | gerada-via-secrets |
| DEBUG | Nao | Ativa (True) ou desativa (False) modo de depuracao | False |
| ALLOWED_HOSTS | Sim (prod) | Dominios autorizados separados por virgula | .onrender.com |
| CSRF_TRUSTED_ORIGINS | Sim (prod) | Origens HTTPS confiaveis para protecao CSRF | https://*.onrender.com |
| DEMO_USER | Nao | Usuario criado pelo comando seed_demo | avaliador |
| DEMO_PASSWORD | Nao | Senha do usuario de demonstracao no seed_demo | definida no painel |

## Como Executar Localmente

1. python -m venv .venv
2. .\.venv\Scripts\Activate.ps1
3. pip install -r requirements.txt
4. cd src/backend
5. python manage.py migrate
6. python manage.py seed_demo
7. python manage.py runserver

## Testes e Auditoria SAST

- python manage.py test -v 2
- python -m bandit -r . -x ./.venv,./**/migrations,./**/tests.py
