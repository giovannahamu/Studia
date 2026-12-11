[README.md](https://github.com/user-attachments/files/36192834/README.md)
# Studia — Gestão Acadêmica e Organização de Estudos

Aplicação web full-stack desenvolvida em **Python / Django** para organização de disciplinas, prazos acadêmicos e relatórios de estudo, com interface responsiva em **Bootstrap 5**, API REST documentada com **OpenAPI / Swagger** e integração resiliente com a **BrasilAPI** para detecção automática de feriados nacionais.

**Instituição:** CEUB · **Disciplina:** Desenvolvimento Web · **Professor:** Felippe Pires Ferreira

## Links da Aplicação Publicada (Produção HTTPS)

* **Aplicação Web:** https://studia-web.onrender.com/
* **Documentação da API (Swagger UI):** https://studia-web.onrender.com/api/v1/docs/
* **Situação Atual:** Fase 1 (documentação e arquitetura) e Fase 2 (implementação, publicação e segurança) concluídas; aplicação publicada em HTTPS e auditada (SAST + DAST).

> A aplicação roda em plano gratuito de hospedagem: a primeira requisição após um período sem uso pode demorar alguns segundos.

### Conta de Demonstração para Avaliação

* **Usuário:** avaliador
* **Senha:** definida via variável de ambiente `DEMO_PASSWORD` (informada ao professor na entrega)

## Problema Atendido e Público-Alvo

* **Problema:** estudantes universitários dispersam datas de entregas, provas e trabalhos entre anotações avulsas, dificultando a priorização e a identificação de conflitos com feriados nacionais.
* **Público-alvo:** estudantes de graduação e pós-graduação que precisam centralizar disciplinas, acompanhar prazos por prioridade/status e exportar relatórios acadêmicos.

## Funcionalidades Principais

* **Autenticação e Perfil Acadêmico (`contas`):** cadastro, login/logout, criação automática de perfil via signals e edição de curso, instituição e semestre.
* **Gestão de Disciplinas e Atividades (`atividades`):** CRUD completo com busca e filtros por status, prioridade e disciplina, além de conclusão rápida.
* **Consumo de API Externa (BrasilAPI + FeriadoCache):** alerta automático quando a data de entrega cai em feriado nacional, com cache local em banco e fallback resiliente.
* **Relatórios:** relatório consolidado com exportação em CSV (UTF-8) e em PDF das atividades filtradas do estudante.
* **API REST Própria (`/api/v1/`):** endpoints RESTful autenticados com respostas JSON e documentação interativa OpenAPI/Swagger.

## Integrantes do Grupo

* Giovanna Hamu (@giovannahamu)
* Heleno Júnior (@HelenoJr05)
* Gabriel Takeuchi (@gabrielstak)

## Tecnologias Empregadas

* **Backend:** Python 3.13, Django 6.1, Django REST Framework, drf-spectacular, Gunicorn, WhiteNoise
* **Frontend:** HTML5, CSS3 customizado, Bootstrap 5.3, Bootstrap Icons
* **Banco de Dados:** SQLite (desenvolvimento local) e PostgreSQL (produção)
* **Integração Externa:** BrasilAPI (https://brasilapi.com.br/)
* **Testes e Segurança:** unittest / APIClient, Bandit (SAST), auditoria dinâmica HTTPS (DAST)
* **Hospedagem:** Render (HTTPS)

## Documentação e Evidências

**Fase 1 — Documentação e arquitetura**

* [Documento de Visão](docs/visao/visao.md)
* [Casos de uso (especificação)](docs/casos-de-uso/casos_de_uso.md) · [Diagrama UML](docs/casos-de-uso/diagrama_casos_de_uso.png) · [Fonte editável](docs/casos-de-uso/diagrama_casos_de_uso.puml)
* [Arquitetura (texto)](docs/arquitetura/arquitetura.md) · [Diagrama](docs/arquitetura/arquitetura.png) · [Fonte editável](docs/arquitetura/arquitetura.puml)
* [Modelo de dados e dicionário](docs/banco-de-dados/dicionario_dados.md) · [Diagrama ER](docs/banco-de-dados/modelo_er.png) · [Fonte editável](docs/banco-de-dados/modelo_er.puml)
* [Contrato da API REST](docs/api/contrato_api.md)
* [Plano de integração com a API externa (BrasilAPI)](docs/api/integracao_externa.md)
* [Identidade visual e protótipos](docs/prototipos/identidade_e_prototipos.md)
* [Planejamento](docs/planejamento/planejamento.md)

**Fase 2 — Segurança**

* [Relatório de Segurança SAST e DAST](docs/seguranca/relatorio-seguranca.md)

## Variáveis de Ambiente Necessárias

| Variável | Obrigatória | Descrição | Exemplo |
|---|:-:|---|---|
| `SECRET_KEY` | Sim (prod) | Chave criptográfica do Django (gerada automaticamente em DEBUG=True) | `gerada-via-secrets` |
| `DEBUG` | Não | Ativa (`True`) ou desativa (`False`) o modo de depuração | `False` |
| `ALLOWED_HOSTS` | Sim (prod) | Domínios autorizados, separados por vírgula | `.onrender.com` |
| `CSRF_TRUSTED_ORIGINS` | Sim (prod) | Origens HTTPS confiáveis para proteção CSRF | `https://*.onrender.com` |
| `DATABASE_URL` | Sim (prod) | Conexão com o banco (vazio = SQLite local) | `postgresql://...` |
| `DEMO_USER` | Não | Usuário criado pelo comando `seed_demo` | `avaliador` |
| `DEMO_PASSWORD` | Não | Senha do usuário de demonstração no `seed_demo` | definida no painel |

Nenhum valor secreto é versionado; use o modelo `.env.example`.

## Como Executar Localmente (Windows / PowerShell)

1. `python -m venv .venv`
2. `.\.venv\Scripts\Activate.ps1`
3. `pip install -r requirements.txt`
4. `copy .env.example .env`
5. `cd src/backend`
6. `python manage.py migrate`
7. `python manage.py seed_demo`
8. `python manage.py runserver`

Acesso local: http://127.0.0.1:8000/

## Testes e Auditoria SAST

* Testes: `python manage.py test -v 2` (dentro de `src/backend`)
* SAST: `python -m bandit -r . -x ./.venv,./**/migrations,./**/tests.py`
* Relatórios e evidências em [`docs/seguranca/`](docs/seguranca/)

## Uso de Inteligência Artificial

Este repositório segue a política de uso de IA da disciplina (semáforo pedagógico).

* **Houve uso de IA neste projeto?** Sim.
* **Ferramenta utilizada:** Claude (Anthropic).
* **Finalidade:** montagem da base do projeto Django (configuração por variáveis de ambiente, dependências e script de análise estática), organização do repositório, explicação de conceitos e apoio à organização da documentação.
* **O que NÃO foi delegado à IA:** [O GRUPO DEVE PREENCHER, por exemplo: definição do problema, decisões de modelagem, revisão e validação dos documentos, testes finais]

## Licença

Uso exclusivamente acadêmico.
