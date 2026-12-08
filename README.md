# Studia — Gestão Acadêmica e Organização de Estudos

Aplicação web full-stack desenvolvida em **Python / Django** com interface responsiva em **Bootstrap 5**, API REST documentada com **OpenAPI / Swagger**, exportação de relatórios em **CSV** e integração resiliente com a **BrasilAPI** para verificação automática de feriados nacionais nas datas de entrega.

## Funcionalidades Principais

- **Autenticação e Perfil Acadêmico (contas):** Cadastro, login/logout, criação automática de perfil via signals e edição de dados do estudante.
- **Gestão de Disciplinas e Atividades (tividades):** CRUD completo com filtros por status, prioridade e disciplina, indicadores de prazo e conclusão rápida.
- **Integração BrasilAPI com Cache (FeriadoCache):** Alerta automático caso a data de entrega caia em feriado nacional, com cache local e fallback resiliente.
- **Exportação de Relatórios:** Download de planilha CSV (UTF-8) com as atividades filtradas do estudante.
- **API REST v1 + Documentação Interativa:** Endpoints versionados em /api/v1/ com Swagger UI e Redoc integrados.

## Arquitetura e Banco de Dados

- [Diagrama de Arquitetura](docs/arquitetura/arquitetura.png)
- [Modelo Entidade-Relacionamento (ER)](docs/banco-de-dados/modelo_er.png)

## Como Executar Localmente

`ash
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
cd src/backend
python manage.py migrate
python manage.py runserver
`

- **Aplicação Web:** http://127.0.0.1:8000/
- **Swagger UI (API):** http://127.0.0.1:8000/api/docs/
- **Redoc:** http://127.0.0.1:8000/api/redoc/

## Testes e Auditoria de Segurança

`ash
cd src/backend
python manage.py test -v 2
python -m bandit -r . -x ./.venv,./**/migrations,./**/tests.py
`
