# Studia
 
[![Status](https://img.shields.io/badge/status-em_desenvolvimento-yellow)]()
[![Versão](https://img.shields.io/badge/versão-0.0.1-blue)]()
[![Licença](https://img.shields.io/badge/licença-acadêmica-lightgrey)]()
 
**Instituição:** CEUB  
**Curso:** Ciência da Computação  
**Disciplina:** Desenvolvimento Web  
**Turma / Semestre:** Turma A 4º Semestre  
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
 
O Studia é uma aplicação web de organização acadêmica para estudantes. Ela reúne em um único lugar as atividades, os trabalhos, as provas e os compromissos acadêmicos, com prazos, prioridades e acompanhamento do que já foi concluído.
 
A proposta é ser um sistema simples, intuitivo e visualmente agradável. O estudante cadastra suas disciplinas e atividades, acompanha os prazos em um painel inicial e consulta relatórios do que está pendente, concluído ou atrasado.
 
O sistema também consulta uma API pública de feriados nacionais e avisa o estudante quando ele cadastra uma atividade com prazo em um feriado.
 
### Objetivos
 
- **Objetivo geral:** Desenvolver uma aplicação web que ajude estudantes a organizar suas atividades acadêmicas em um único lugar.
- **Objetivos específicos:**
  - permitir o cadastro de usuários e o acesso individual às próprias atividades;
  - cadastrar, editar, excluir e concluir atividades acadêmicas com prazo e prioridade;
  - pesquisar atividades por título, disciplina ou data;
  - apresentar um painel com o resumo das atividades;
  - gerar relatórios de atividades pendentes, concluídas e atrasadas;
  - avisar quando o prazo de uma atividade cair em um feriado nacional;
  - disponibilizar os dados por meio de uma API REST própria.
 
### Público-alvo
 
- Estudantes que precisam organizar atividades, trabalhos, provas e compromissos acadêmicos.
 
---
 
## 2. Funcionalidades
 
| Funcionalidade | Descrição | Status |
| --- | --- | --- |
| Cadastro de usuários | Criação de conta, login e logout | Planejada |
| Disciplinas | Cadastro das disciplinas do estudante | Planejada |
| Atividades | Cadastro de tarefas, trabalhos, provas e compromissos, com prazo e prioridades | Planejada |
| Conclusão | Marcação de atividades como concluídas | Planejada |
| Edição e exclusão | Alteração e remoção de atividades | Planejada |
| Busca | Pesquisa por título, disciplina ou data | Planejada |
| Painel inicial | Resumo das atividades e dos próximos prazos | Planejada |
| Aviso de feriados | Alerta quando o prazo cai em feriado nacional (API externa) | Planejada |
| API REST própria | Consulta e manutenção dos dados em JSON por terceiros | Planejada |
 
### Requisitos não funcionais
 
- **Segurança:** senhas armazenadas com hash; cada usuário acessa apenas os próprios dados; HTTPS em produção; segredos em variáveis de ambiente.
- **Usabilidade:** interface responsiva para computador e celular.
- **Disponibilidade:** aplicação publicada em URL pública durante o período de avaliação.
- **Resiliência:** se a API de feriados estiver indisponível, o cadastro continua funcionando normalmente.
 
---
 
## 3. Demonstração
 

 
---
 
## 4. Tecnologias utilizadas
 
| Camada | Tecnologia | Versão |
| --- | --- | --- |
| Linguagem | Python | 3.12 ou superior |
| Frontend | HTML, CSS e JavaScript (templates do Django) | — |
| Backend | Django e Django REST Framework | 6.1.4 / 3.18.3 |
| Banco de dados | SQLite (desenvolvimento) e PostgreSQL (produção) | — |
| API externa | BrasilAPI (feriados nacionais) | v1 |
| Infraestrutura | WhiteNoise (arquivos estáticos) e Gunicorn (servidor de produção) | 6.12.0 / 27.0.1 |
| Outras ferramentas | Git, GitHub, Bandit e pip-audit | — |
 
---
 
## 5. Arquitetura
 
O Studia segue o padrão MVT do Django (Model, View, Template). O navegador envia a requisição, as URLs direcionam para a view, a view valida os dados com formulários ou serializers, os models acessam o banco e o template monta a resposta em HTML. A API REST usa o mesmo banco e devolve JSON.
 
A comunicação com a API de feriados fica isolada em um módulo próprio, com timeout, tratamento de falhas e armazenamento local dos feriados já consultados.
 
```text
[Usuário] → [Templates HTML] → [Views Django] → [Models] → [Banco de dados]
[Cliente externo] → [API REST (DRF)] → [Models] → [Banco de dados]
[Views Django] → [Módulo de feriados] → [BrasilAPI]
```
 
**Decisões relevantes:**
 
- Uma única tabela de atividades: tarefas, trabalhos, provas e compromissos ficam na mesma tabela, diferenciados por um campo tipo. Isso evita telas e código repetidos, e a busca e os relatórios funcionam para todos os tipos.
- Status "atrasada" calculado, não armazenado: uma atividade está atrasada quando não foi concluída e o prazo já passou. Calcular na consulta evita dados inconsistentes no banco.
- Dois apps Django: contas (cadastro e acesso) e atividades (disciplinas, atividades, busca, painel, relatórios e API), para manter a estrutura simples e organizada.
- Isolamento por usuário: todas as consultas, nas telas e na API, filtram os dados pelo usuário logado, para que ninguém acesse atividades de outra pessoa.
- Integração externa isolada e tolerante a falhas: a consulta à API de feriados fica em um módulo próprio, com timeout e armazenamento local dos feriados já consultados. Se a API estiver indisponível, a atividade é salva normalmente.
- API REST com Django REST Framework e autenticação por token: permite que outros sistemas consultem os dados sem usar a interface web.
- SQLite em desenvolvimento e PostgreSQL em produção: o SQLite é simples para trabalhar localmente, e o PostgreSQL mantém os dados seguros na hospedagem, onde o disco pode ser apagado a cada publicação.
 
### Endpoints principais
 
Os endpoints serão definidos no contrato da API, em [`docs/api/`](docs/api/).
 
---
 
## 6. Organização dos diretórios
 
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
├── images/                   # Figuras da documentação geral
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
 
| Nome | Matrícula | Função no projeto |
| --- | --- | --- |
| Giovanna Hamú Borba de Carvalho | 22501366 | coordenação / documentação |
| [Nome completo] | [matrícula] | [a definir com o grupo] |
| [Nome completo] | [matrícula] | [a definir com o grupo] |
 
**Professor(a) responsável:** Felippe Pires Ferreira
 
---
 
## 8. Como executar
 
### Pré-requisitos
 
- Git
- Python 3.12 ou superior
 
### Instalação e execução
 
```bash
# 1. Clonar o repositório
git clone https://github.com/giovannahamu/Studia.git
cd Studia
 
# 2. Criar e ativar o ambiente virtual
python -m venv .venv             # Linux/macOS: python3 -m venv .venv
source .venv/bin/activate        # Linux/macOS
# Windows (Git Bash):   source .venv/Scripts/activate
# Windows (PowerShell): .venv\Scripts\Activate.ps1
# Windows (CMD):        .venv\Scripts\activate
 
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
- **Observações:** as variáveis de ambiente devem ser configuradas no painel do provedor de hospedagem.
 
---
 
## 9. Configuração
 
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
 
```bash
cd src/backend
python manage.py test
```
 
Análise estática de segurança (SAST), com o ambiente virtual ativo, no Git Bash, Linux ou macOS: `bash scripts/sast.sh antes` (e `depois`, após as correções). Os relatórios ficam em `docs/seguranca/sast/`.
 
| Tipo | Ferramenta | O que verifica |
| --- | --- | --- |
| Unitários | Testes do Django (`manage.py test`) | Models, regras de negócio, isolamento entre usuários, API e falha da API externa |
| Análise estática (SAST) | Bandit e pip-audit | Código Python e dependências |
| Análise dinâmica (DAST) | OWASP ZAP | Aplicação publicada |
 
**Cobertura atual:** não medida
 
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

- **Houve uso de IA neste projeto?** Sim
- **Ferramentas utilizadas:** Claude 
- **Finalidade:** apoio na resolução de bloqueios e erros no código durante o desenvolvimento, além do esclarecimento de dúvidas técnicas para destravar etapas e manter o fluxo de trabalho.
- **O que NÃO foi delegado à IA:** definição do problema, estruturação e organização do repositório, configuração do projeto, modelagem, implementação das regras de negócio e realização dos testes finais.
 
---
 
## 12. Contribuição e fluxo de trabalho
 
### Branches
 
- `main` — versão estável para avaliação
- `feat/[nome]` — nova funcionalidade
- `fix/[nome]` — correção de defeito
- `docs/[nome]` — alterações só de documentação
 
### Commits
 
Use mensagens curtas e no imperativo, por exemplo:
 
- `feat: adiciona cadastro de atividades`
- `fix: corrige validação de data`
- `docs: atualiza instruções de visão`
 
### Passos sugeridos
 
1. Criar uma branch a partir de `main`.
2. Implementar e testar localmente.
3. Abrir um *pull request* para revisão do grupo.
4. Integrar à branch principal após a revisão.
 
**Issues e quadro de tarefas:** [link do GitHub Projects, Trello ou similar]
 
---
 
## 13. Histórico de versões
 
| Versão | Data | Descrição |
| --- | --- | --- |
| `0.0.1` | 2026-12-07 | Estrutura inicial do repositório e base do projeto Django |
 
---
 
## 14. Limitações e próximos passos
 
### Problemas conhecidos
 
- As funcionalidades ainda não foram implementadas; o projeto está na fase de documentação e arquitetura.
- A identidade visual (logotipo, paleta e tipografia) ainda está em definição.
- A aplicação ainda não está publicada, e a documentação da API ainda não está disponível.
 
### Roadmap
 
- [ ] Implementar cadastro, busca, painel e relatórios
- [ ] Implementar a API REST própria e sua documentação
- [ ] Integrar a API de feriados
- [ ] Publicar a aplicação com HTTPS
- [ ] Executar e documentar as análises SAST e DAST
 
---
 
## 15. Licença, referências e contato
 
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
 
- Documentação do Django: https://docs.djangoproject.com/
- Documentação do Django REST Framework: https://www.django-rest-framework.org/
- BrasilAPI: https://brasilapi.com.br/docs
- Template da disciplina: https://github.com/Felippe-Pires/template_projects
 
### Contato
 
Dúvidas sobre o projeto: giovanna.hamuc@sempreceub.com
 
**Agradecimentos:** Ao professor Felippe Pires Ferreira, pela orientação ao longo da disciplina de Desenvolvimento Web.
