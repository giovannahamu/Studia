# Arquitetura da Aplicação — Studia

**Versão:** 1.0  
**Data:** 2026-12-08  
**Diagrama UML:** `arquitetura.puml` / `arquitetura.png`  

---

## 1. Visão Geral da Arquitetura

O **Studia** adota uma arquitetura web monolítica modular baseada no padrão **MVT (Model-View-Template)** do framework **Django**, estendida com uma camada de serviços **RESTful (Django REST Framework)** e um módulo isolado de integração externa.

Essa escolha garante coesão entre a interface web responsiva e a API JSON própria, mantendo o código-fonte único entre os ambientes de desenvolvimento local e produção na nuvem por meio da injeção de variáveis de ambiente.

---

## 2. Camadas e Responsabilidades

| Camada / Componente | Tecnologias | Responsabilidade Principal |
| --- | --- | --- |
| **Apresentação (Frontend Web)** | HTML5, CSS3, Templates Django, WhiteNoise | Renderização de telas responsivas para cadastro, busca, relatórios imprimíveis/exportáveis e proteção contra CSRF/XSS. |
| **Camada de API REST** | Django REST Framework (DRF) | Exposição de recursos em JSON (`/api/v1/`), serialização de dados, validação, controle de permissão (`IsAuthenticated`) e documentação OpenAPI. |
| **Camada de Domínio / Negócio** | Python 3, Apps `contas` e `atividades` | Regras de negócio: isolamento de dados por estudante, cálculo de indicadores de relatórios, filtros de busca e autenticação. |
| **Serviço de Integração Externa** | Biblioteca `requests` + Cache em Banco | Comunicação HTTP com a BrasilAPI para consulta de feriados nacionais, aplicando timeout, tratamento de falhas e persistência local (`FeriadoCache`). |
| **Persistência (Dados)** | Django ORM, SQLite (local), PostgreSQL (produção) | Mapeamento objeto-relacional, integridade referencial, migrations versionadas e armazenamento seguro de credenciais com hash PBKDF2. |

---

## 3. Fluxo de Dados Principal

1. **Requisição do Cliente:** O usuário acessa a aplicação via navegador (HTTPS) ou um cliente externo envia uma requisição JSON para `/api/v1/`.
2. **Roteamento e Segurança:** O núcleo `config` aplica middlewares de segurança (`SecurityMiddleware`, `CsrfViewMiddleware`, `AuthenticationMiddleware`) e encaminha a requisição para `contas`, `atividades` ou `api/v1`.
3. **Processamento e Integração Externa:** Ao criar ou editar uma atividade com data de entrega, a camada de negócio aciona o serviço de feriados, que verifica primeiro o cache local no banco; caso o ano ainda não tenha sido consultado, realiza uma chamada GET à BrasilAPI.
4. **Persistência e Resposta:** Os dados são validados e gravados via Django ORM no banco relacional. O servidor retorna uma página HTML renderizada (fluxo Web) ou uma resposta JSON padronizada com código de status HTTP adequado (fluxo API).

---

## 4. Estratégia de Implantação e Ambientes

* **Desenvolvimento Local:** Execução via servidor WSGI do Django (`manage.py runserver`), banco SQLite (`db.sqlite3`), `DEBUG=True` e variáveis carregadas via arquivo `.env` local (ignorado pelo Git).
* **Produção (Hospedagem PaaS com HTTPS):** Execução com `DEBUG=False`, banco PostgreSQL injetado via `DATABASE_URL`, arquivos estáticos comprimidos e servidos pelo `WhiteNoise`, e cabeçalhos de segurança HTTPS (`SECURE_SSL_REDIRECT`, `HSTS`, cookies `Secure`).