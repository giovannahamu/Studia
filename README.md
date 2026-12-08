# studia

> Substitua os trechos entre colchetes `[ ]` pelas informações reais do trabalho. Remova esta nota e as demais orientações em *itálico* antes da entrega.

[![Status](https://img.shields.io/badge/status-[em_desenvolvimento]-yellow)]()
[![Versão](https://img.shields.io/badge/versão-[0.1.0]-blue)]()
[![Licença](https://img.shields.io/badge/licença-[acadêmica]-lightgrey)]()

**Instituição:** CEUB  
**Curso:** Ciência da Computação  
**Disciplina:** Desenvolvimento Web  
**Turma / Semestre:** [Ex.: 2026.2]  
**Professor(a):** Felippe Pires Ferreira  
**Status do projeto:** Em desenvolvimento

---

## Sumário

- [1. Descrição do projeto](#1-descrição-do-projeto)
- [2. Funcionalidades](#2-funcionalidades)
- [3. Demonstração](#3-demonstração)
- [4. Tecnologias utilizadas](#4-tecnologias-utilizadas)
- [5. Arquitetura](#5-arquitetura)
- [6. Organização dos diretórios](#6-organização-dos-diretórios)
- [7. Participantes](#7-participantes)
- [8. Como executar](#8-como-executar)
- [9. Configuração](#9-configuração)
- [10. Testes](#10-testes)
- [11. Uso de inteligência artificial](#11-uso-de-inteligência-artificial)
- [12. Contribuição e fluxo de trabalho](#12-contribuição-e-fluxo-de-trabalho)
- [13. Histórico de versões](#13-histórico-de-versões)
- [14. Limitações e próximos passos](#14-limitações-e-próximos-passos)
- [15. Licença, referências e contato](#15-licença-referências-e-contato)

---

## 1. Descrição do projeto

*Apresente o contexto, o problema e a solução proposta. Use linguagem objetiva (dois a quatro parágrafos).*

[Descreva o que o sistema faz, para quem ele se destina e qual problema ele resolve.]

### Objetivos

*Liste os objetivos gerais e específicos do projeto.*

- **Objetivo geral:** [Ex.: desenvolver uma aplicação web para gerenciar reservas de laboratórios.]
- **Objetivos específicos:**
  - [Ex.: permitir cadastro e autenticação de usuários.]
  - [Ex.: registrar e consultar reservas por data e laboratório.]
  - [Ex.: gerar relatórios de ocupação.]

### Público-alvo

- [Ex.: estudantes da instituição]
- [Ex.: professores responsáveis pelos laboratórios]
- [Ex.: equipe administrativa]

---

## 2. Funcionalidades

*Liste as funções implementadas (ou previstas) no sistema. Marque o status de cada uma.*

| Funcionalidade | Descrição | Status |
| --- | --- | --- |
| [Ex.: Autenticação] | [Ex.: login, logout e recuperação de senha] | [Implementada / Em andamento / Planejada] |
| [Ex.: Cadastro de usuários] | [Ex.: criação e edição de perfis] | [Implementada / Em andamento / Planejada] |
| [Ex.: Relatórios] | [Ex.: exportação em PDF] | [Implementada / Em andamento / Planejada] |

### Requisitos não funcionais

*Informe restrições de qualidade, quando existirem.*

- **Desempenho:** [Ex.: respostas da API em menos de 2 segundos]
- **Segurança:** [Ex.: senhas armazenadas com hash; HTTPS em produção]
- **Usabilidade:** [Ex.: interface responsiva para desktop e celular]
- **Disponibilidade:** [Ex.: uso em ambiente local / laboratório da disciplina]

---

## 3. Demonstração

*Inclua capturas de tela, GIF ou link para vídeo. Coloque as imagens em `images/`.*

![Tela principal](images/[screenshot-principal].png)

| Tela | Descrição |
| --- | --- |
| [Login] | [Acesso ao sistema com e-mail e senha] |
| [Painel] | [Visão geral das reservas do dia] |

**Vídeo / protótipo:** [URL do YouTube, Loom ou Figma]

---

## 4. Tecnologias utilizadas

*Informe as tecnologias de fato usadas no projeto. Remova as linhas que não se aplicarem.*

| Camada | Tecnologia | Versão |
| --- | --- | --- |
| Linguagem | Python | 3.12 ou superior |
| Frontend | HTML, CSS e JavaScript (templates do Django) | — |
| Backend | Django e Django REST Framework | 6.1.4 / 3.18.3 |
| Banco de dados | SQLite (desenvolvimento) | — |
| Infraestrutura | WhiteNoise (arquivos estáticos) e Gunicorn (servidor de produção) | 6.12.0 / 27.0.1 |
| Outras ferramentas | Git, Bandit e pip-audit | — |

---

## 5. Arquitetura

*Explique como o sistema está organizado: camadas, principais componentes e o fluxo entre eles. Inclua um diagrama no PDF de arquitetura ou de classes em `docs/` e descreva-o em texto.*

[Ex.: a solução segue uma arquitetura em camadas (apresentação, aplicação, domínio e persistência). O frontend consome uma API REST. O backend aplica as regras de negócio e persiste os dados no banco.]

```text
[Usuário] → [Interface / Frontend] → [API / Backend] → [Banco de dados]
```

**Decisões relevantes:**

- [Ex.: uso de API REST para separar cliente e servidor.]
- [Ex.: persistência relacional porque os dados possuem relacionamentos bem definidos.]

### Endpoints principais (quando houver API)

| Método | Rota | Descrição |
| --- | --- | --- |
| `POST` | `/api/[recurso]` | [Ex.: criar um registro] |
| `GET` | `/api/[recurso]` | [Ex.: listar registros] |
| `GET` | `/api/[recurso]/{id}` | [Ex.: obter um registro] |
| `PUT` | `/api/[recurso]/{id}` | [Ex.: atualizar um registro] |
| `DELETE` | `/api/[recurso]/{id}` | [Ex.: remover um registro] |

Documentação completa da API: [link para Swagger, Postman ou `docs/api.md`]

---

## 6. Organização dos diretórios

*Mantenha a árvore alinhada à estrutura real do repositório. Ajuste pastas conforme o tipo de projeto.*

```text
.
├── README.md                 # Documentação principal do projeto
├── .env.example              # Modelo de variáveis de ambiente (sem segredos)
├── requirements.txt          # Dependências da aplicação
├── requirements-dev.txt      # Dependências de desenvolvimento e segurança
├── docs/                     # Documentação do projeto
│   ├── visao/                # Documento de Visão
│   ├── casos-de-uso/         # Diagrama UML e especificações textuais
│   ├── arquitetura/          # Diagramas e justificativas arquiteturais
│   ├── banco-de-dados/       # Modelo de dados (editável e exportado)
│   ├── api/                  # Contrato da API própria e da API externa
│   ├── prototipos/           # Identidade visual e protótipos
│   ├── planejamento/         # Backlog, responsabilidades e cronograma
│   ├── diagramas/            # Demais diagramas
│   └── seguranca/            # Relatórios e evidências de SAST e DAST
├── images/                   # Figuras da documentação geral (ex.: política de IA)
├── src/
│   └── backend/              # Projeto Django (manage.py)
│       ├── config/           # Configurações, URLs e WSGI/ASGI
│       ├── templates/        # Templates HTML
│       └── static/           # CSS, JavaScript e imagens da interface
├── tests/                    # Testes automatizados
└── scripts/                  # Scripts auxiliares (ex.: sast.sh)
```

| Diretório / arquivo | Função |
| --- | --- |
| `README.md` | Apresentação do projeto, objetivos, tecnologias e instruções de uso |
| `.env.example` | Lista das variáveis necessárias, sem credenciais reais |
| `requirements*.txt` | Dependências com versões fixas |
| `docs/` | Artefatos de análise, modelagem, API e segurança |
| `docs/seguranca/` | Relatórios brutos e análises SAST/DAST |
| `images/` | Figuras da documentação geral do repositório (não usar para diagramas de modelagem) |
| `src/backend/` | Código-fonte da aplicação Django (a interface fica em `templates/` e `static/`) |
| `tests/` | Casos de teste e evidências de verificação |
| `scripts/` | Automação de ambiente e execução |

---

## 7. Participantes

*Informe nome completo, função no grupo e, se houver, o identificador acadêmico (matrícula).*

| Nome | Matrícula | Função no projeto |
| --- | --- | --- |
| [Nome completo] | [000000] | [Ex.: coordenação / backend / frontend / testes / documentação] |
| [Nome completo] | [000000] | [Ex.: backend] |
| [Nome completo] | [000000] | [Ex.: frontend] |
| [Nome completo] | [000000] | [Ex.: testes e documentação] |

**Professor(a) responsável:** [Nome completo]

---

## 8. Como executar

*Preencha com os comandos reais do projeto para que outra pessoa consiga reproduzir o ambiente.*

### Pré-requisitos

- Git
- Python 3.12 ou superior

### Instalação e execução

```bash
# 1. Clonar o repositório
git clone [URL_DO_REPOSITORIO]
cd [NOME_DA_PASTA]

# 2. Criar e ativar o ambiente virtual
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 3. Instalar dependências
pip install -r requirements-dev.txt

# 4. Configurar variáveis de ambiente
cp .env.example .env             # Windows: copy .env.example .env
# edite o arquivo .env (gere a SECRET_KEY conforme o comentário do arquivo)

# 5. Criar o banco e executar a aplicação
cd src/backend
python manage.py migrate
python manage.py runserver
```

**Acesso local:** http://127.0.0.1:8000/

### Implantação (quando houver)

- **Ambiente:** [Ex.: Render, Railway, Vercel, servidor da instituição]
- **URL de produção:** [https://...]
- **Observações:** [Ex.: é necessário configurar as variáveis de ambiente no painel do provedor]

---

## 9. Configuração

*Liste as variáveis de ambiente usadas pelo sistema. Nunca publique senhas, tokens ou chaves neste arquivo.*

| Variável | Obrigatória | Descrição | Exemplo |
| --- | --- | --- | --- |
| `SECRET_KEY` | Sim | Chave secreta do Django (gerar localmente) | `[gerar localmente]` |
| `DEBUG` | Não | `True` só em desenvolvimento; o padrão é desligado | `True` |
| `ALLOWED_HOSTS` | Em produção | Hosts permitidos, separados por vírgula | `localhost,127.0.0.1` |
| `CSRF_TRUSTED_ORIGINS` | Em produção | Origens HTTPS confiáveis | `https://[dominio]` |
| `DATABASE_URL` | Em produção | Conexão com o banco (vazio = SQLite local) | `postgresql://user:senha@localhost:5432/app` |
| `BEHIND_PROXY` | Não | Ativar se o provedor usa proxy HTTPS na frente do app | `True` |
| `SECURE_HSTS_SECONDS` | Não | Duração do HSTS em segundos (padrão 3600) | `3600` |
| `SECURE_SSL_REDIRECT` | Não | Redirecionar HTTP para HTTPS em produção (padrão ligado) | `True` |

Credenciais reais devem ficar apenas no arquivo `.env` (não versionado).

---

## 10. Testes

*Descreva como executar os testes e o que eles cobrem.*

```bash
cd src/backend
python manage.py test
```

Análise estática de segurança (SAST), com o ambiente virtual ativo, no Git Bash, Linux ou macOS: `bash scripts/sast.sh antes` (e `depois`, após as correções). Os relatórios ficam em `docs/seguranca/sast/`.

| Tipo | Ferramenta | O que verifica |
| --- | --- | --- |
| Unitários | [Ex.: pytest / JUnit / Jest] | [Ex.: regras de negócio isoladas] |
| Integração | [Ex.: ...] | [Ex.: API e banco de dados] |
| Manuais | [Ex.: checklist em `docs/`] | [Ex.: fluxos principais da interface] |

**Cobertura atual:** [Ex.: 70% / não medida]

---

## 11. Uso de inteligência artificial

Este repositório segue a política de uso de IA da disciplina (semáforo pedagógico):

![Política de uso de IA — semáforo](images/semaforo.png)

| Situação | Significado |
| --- | --- |
| **Vermelho — uso proibido** | Atividades de autonomia intelectual (ex.: provas presenciais sem consulta). |
| **Amarelo — uso limitado** | IA pode ser ferramenta auxiliar, desde que haja declaração de uso. |
| **Verde — uso permitido** | Uso livre ao longo da atividade acadêmica. |

### Declaração de uso

*Preencha de forma honesta. Se não houve uso de IA, declare explicitamente.*

- **Houve uso de IA neste projeto?** Sim
- **Ferramentas utilizadas:** Claude (Anthropic)
- **Finalidade:** montagem da base do projeto Django (configuração por variáveis de ambiente, dependências e script de análise estática), organização do repositório e explicação de conceitos.
- **O que NÃO foi delegado à IA:** [Ex.: definição do problema, modelagem, implementação das regras de negócio, testes finais]

---

## 12. Contribuição e fluxo de trabalho

*Padronize o trabalho em equipe. Ajuste as regras ao combinado da disciplina.*

### Branches

- `main` — versão estável para avaliação
- `develop` — integração do grupo *(opcional)*
- `feat/[nome]` — nova funcionalidade
- `fix/[nome]` — correção de defeito
- `docs/[nome]` — alterações só de documentação

### Commits

Use mensagens curtas e no imperativo, por exemplo:

- `feat: adiciona cadastro de reservas`
- `fix: corrige validação de data`
- `docs: atualiza instruções de execução`

### Passos sugeridos

1. Criar uma branch a partir de `main`.
2. Implementar e testar localmente.
3. Abrir um *pull request* / *merge request* para revisão do grupo.
4. Só então integrar à branch principal.

**Issues e quadro de tarefas:** [link do GitHub Projects, Trello ou similar]

---

## 13. Histórico de versões

*Registre entregas relevantes (sprints, checkpoints ou versões avaliadas).*

| Versão | Data | Descrição |
| --- | --- | --- |
| `0.1.0` | [AAAA-MM-DD] | [Ex.: primeira versão executável / MVP] |
| `0.0.1` | [AAAA-MM-DD] | [Ex.: estrutura inicial do repositório] |

---

## 14. Limitações e próximos passos

### Problemas conhecidos

- [Ex.: a recuperação de senha ainda não envia e-mail]
- [Ex.: o layout quebra em telas menores que 360 px]

### Roadmap

- [ ] [Ex.: autenticação com dois fatores]
- [ ] [Ex.: exportação de relatórios em CSV]
- [ ] [Ex.: implantação em ambiente de homologação]

---

## 15. Licença, referências e contato

**Licença:** [Ex.: uso exclusivamente acadêmico / MIT / outro]

Este material destina-se a fins educacionais. Verifique com a disciplina se o código pode ser reutilizado fora do curso.

### Documentação complementar

- Visão: [`docs/visao/`](docs/visao/)
- Casos de uso: [`docs/casos-de-uso/`](docs/casos-de-uso/)
- Arquitetura: [`docs/arquitetura/`](docs/arquitetura/)
- Modelo de dados: [`docs/banco-de-dados/`](docs/banco-de-dados/)
- API (própria e externa): [`docs/api/`](docs/api/)
- Protótipos e identidade visual: [`docs/prototipos/`](docs/prototipos/)
- Planejamento: [`docs/planejamento/`](docs/planejamento/)
- Segurança (SAST e DAST): [`docs/seguranca/`](docs/seguranca/)

### Referências

- [Autor. Título. Ano. URL ou dados bibliográficos.]
- [Documentação oficial da tecnologia X.]

### Contato

Dúvidas sobre o projeto: [e-mail institucional do grupo ou issue no repositório]

**Agradecimentos:** [Ex.: professor(a), monitoria, materiais da disciplina]
