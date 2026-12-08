# Studia — Gerenciador de Rotina e Atividades Acadêmicas

Aplicação web desenvolvida em **Python e Django** para centralizar disciplinas, atividades acadêmicas, metas de estudo e relatórios de desempenho, contando com **API REST própria** e **integração com a BrasilAPI** para detecção automática de feriados nacionais nas datas de entrega.

---

## 1. Problema Atendido, Público-Alvo e Funcionalidades

* **Problema:** Estudantes universitários e técnicos frequentemente perdem prazos ou acumulam tarefas devido à dispersão de atividades entre múltiplas disciplinas e à falta de visibilidade sobre feriados do calendário nacional.
* **Público-Alvo:** Estudantes de graduação, ensino técnico e cursos preparatórios.
* **Principais Funcionalidades:**
  * Autenticação e isolamento de dados por estudante (`contas`).
  * Cadastro, edição, consulta e exclusão (CRUD) de disciplinas e atividades (`atividades`).
  * Busca textual e filtros combinados por disciplina, status, prioridade e data.
  * Relatório consolidado de desempenho com exportação em CSV e modo de impressão.
  * Consulta automática à BrasilAPI (`/api/feriados/v1/{ano}`) com cache local e tratamento de falhas.
  * API REST própria em JSON (`/api/v1/`) com documentação interativa.

---

## 2. Integrantes do Grupo

| Integrante | Usuário GitHub | Papel Principal |
| --- | --- | --- |
| Giovanna Hamú Borba de Carvalho | [@giovannahamu](https://github.com/giovannahamu) | Coordenação, documentação, segurança e publicação |
| Gabriel | — | Casos de uso, modelo de dados e API |
| Heleno | — | Arquitetura, integração externa e interface |

---

## 3. Tecnologias Empregadas

* **Linguagem e Framework:** Python 3, Django 6.1, Django REST Framework
* **Banco de Dados:** SQLite (desenvolvimento) e PostgreSQL via `dj-database-url` (produção)
* **Frontend:** HTML5, CSS3, Templates Django, WhiteNoise
* **Integração Externa:** BrasilAPI (Feriados Nacionais) via biblioteca `requests`
* **Segurança e Qualidade:** Bandit / Semgrep (SAST), OWASP ZAP (DAST)

---

## 4. Documentação do Projeto (Fase 1)

* [Documento de Visão](docs/visao/visao.md)
* [Casos de Uso (Especificação Textual)](docs/casos-de-uso/casos_de_uso.md) e [Diagrama UML (.puml)](docs/casos-de-uso/diagrama_casos_de_uso.puml)
* [Arquitetura da Aplicação](docs/arquitetura/arquitetura.md) e [Diagrama UML (.puml)](docs/arquitetura/arquitetura.puml)
* [Modelo e Dicionário de Dados](docs/banco-de-dados/dicionario_dados.md) e [Diagrama ER (.puml)](docs/banco-de-dados/modelo_er.puml)
* [Contrato Inicial da API REST](docs/api/contrato_api.md)
* [Plano de Integração com API Externa](docs/api/integracao_externa.md)
* [Identidade Visual e Protótipos](docs/prototipos/identidade_e_prototipos.md)
* [Planejamento e Backlog](docs/planejamento/planejamento.md)

---

## 5. Como Executar Localmente

1. **Clone o repositório e acesse a pasta:**

```bash
git clone https://github.com/giovannahamu/Studia.git
cd Studia
```

2. **Crie e ative o ambiente virtual:**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

3. **Instale as dependências:**

```bash
pip install -r requirements.txt
```

4. **Configure as variáveis de ambiente:**
Copie `.env.example` para `.env` na raiz do projeto e preencha os valores locais (nunca versione o `.env`):

| Variável | Obrigatória | Descrição | Exemplo Local |
| --- | --- | --- | --- |
| `DEBUG` | Não | Ativa modo de depuração (`True` apenas local) | `True` |
| `SECRET_KEY` | Sim | Chave criptográfica do Django | `gerar-chave-aleatoria-local` |
| `ALLOWED_HOSTS` | Não | Hosts permitidos separados por vírgula | `localhost,127.0.0.1` |
| `DATABASE_URL` | Não | URL do banco (padrão: SQLite local) | `sqlite:///db.sqlite3` |

5. **Aplique as migrações e inicie o servidor:**

```bash
cd src/backend
python manage.py migrate
python manage.py runserver
```

Acesse `http://127.0.0.1:8000/`.

---

## 6. Situação Atual do Projeto

* **Fase 1 (Documentação e Arquitetura):** Concluída e versionada em `/docs`.
* **Fase 2 (Implementação, Publicação e Segurança):** Em desenvolvimento.
* **URL da Aplicação Publicada:** *A definir na Fase 2*
* **URL da Documentação da API:** *A definir na Fase 2*