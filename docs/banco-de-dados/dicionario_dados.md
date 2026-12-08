# Modelo de Dados e Dicionário de Dados — Studia

**Versão:** 1.0  
**Data:** 2026-12-08  
**Diagrama ER:** `modelo_er.puml` / `modelo_er.png`  
**SGBD:** SQLite (desenvolvimento local) e PostgreSQL (produção)  

---

## 1. Visão Geral e Relacionamentos

O banco de dados relacional do **Studia** foi modelado na Terceira Forma Normal (3FN) para garantir integridade referencial, isolamento total entre contas de estudantes e suporte ao cache de feriados da integração externa:

* **`auth_user` (1) — (1) `contas_perfilestudante`:** Cada estudante cadastrado possui um registro único de perfil acadêmico associado à sua conta de autenticação.
* **`auth_user` (1) — (N) `atividades_disciplina`:** Um estudante pode cadastrar várias disciplinas; cada disciplina pertence a um único estudante.
* **`auth_user` (1) — (N) `atividades_atividade`:** Cada atividade pertence diretamente a um estudante (facilitando consultas de segurança e filtragem por dono).
* **`atividades_disciplina` (1) — (N) `atividades_atividade`:** Uma disciplina agrupa diversas atividades; ao excluir uma disciplina, suas atividades vinculadas são removidas em cascata (`ON DELETE CASCADE`).
* **`atividades_feriadocache` (independente):** Tabela auxiliar de cache local para armazenar feriados nacionais retornados pela BrasilAPI por ano, evitando chamadas redundantes e garantindo resiliência offline.

---

## 2. Dicionário de Dados

### 2.1 Tabela `auth_user` (App `contas` — Django Auth)
Armazena as credenciais e dados básicos de autenticação do estudante.

| Campo | Tipo | Nulo | Chave / Restrição | Descrição |
| --- | --- | --- | --- | --- |
| `id` | `BIGINT` | Não | PK, Auto-incremento | Identificador único do usuário. |
| `username` | `VARCHAR(150)` | Não | UNIQUE | Nome de usuário para login. |
| `email` | `VARCHAR(254)` | Não | — | Endereço de e-mail do estudante. |
| `password` | `VARCHAR(128)` | Não | — | Hash criptográfico da senha (PBKDF2). |
| `first_name` | `VARCHAR(150)` | Sim | — | Primeiro nome do estudante. |
| `last_name` | `VARCHAR(150)` | Sim | — | Sobrenome do estudante. |
| `is_active` | `BOOLEAN` | Não | Default: `True` | Indica se a conta está ativa. |
| `date_joined` | `DATETIME` | Não | Auto | Data e hora de criação da conta. |

---

### 2.2 Tabela `contas_perfilestudante` (App `contas`)
Armazena informações acadêmicas complementares do estudante.

| Campo | Tipo | Nulo | Chave / Restrição | Descrição |
| --- | --- | --- | --- | --- |
| `id` | `BIGINT` | Não | PK, Auto-incremento | Identificador único do perfil. |
| `usuario_id` | `BIGINT` | Não | FK (`auth_user.id`), UNIQUE | Vínculo 1:1 com o usuário autenticado. |
| `curso` | `VARCHAR(120)` | Sim | — | Nome do curso (ex.: Engenharia de Software). |
| `instituicao` | `VARCHAR(120)` | Sim | — | Nome da instituição de ensino. |
| `meta_horas_semanais` | `DECIMAL(5,2)` | Não | Default: `10.00`, `>= 0` | Meta semanal de horas de estudo do estudante. |
| `criado_em` | `DATETIME` | Não | Auto | Data de criação do perfil. |

---

### 2.3 Tabela `atividades_disciplina` (App `atividades`)
Representa as matérias cursadas pelo estudante.

| Campo | Tipo | Nulo | Chave / Restrição | Descrição |
| --- | --- | --- | --- | --- |
| `id` | `BIGINT` | Não | PK, Auto-incremento | Identificador único da disciplina. |
| `usuario_id` | `BIGINT` | Não | FK (`auth_user.id`) | Estudante proprietário da disciplina. |
| `nome` | `VARCHAR(100)` | Não | Unique por `(usuario_id, nome)` | Nome da disciplina (ex.: Desenvolvimento Web). |
| `codigo` | `VARCHAR(20)` | Sim | — | Código ou sigla da matéria (ex.: `DWEB-01`). |
| `semestre` | `VARCHAR(20)` | Sim | — | Período letivo (ex.: `2026/2`). |
| `cor_hex` | `VARCHAR(7)` | Não | Default: `#2563EB` | Cor em hexadecimal para identificação visual. |
| `criada_em` | `DATETIME` | Não | Auto | Data de cadastro da disciplina. |

---

### 2.4 Tabela `atividades_atividade` (App `atividades`)
Armazena as tarefas, provas, trabalhos e revisões do estudante.

| Campo | Tipo | Nulo | Chave / Restrição | Descrição |
| --- | --- | --- | --- | --- |
| `id` | `BIGINT` | Não | PK, Auto-incremento | Identificador único da atividade. |
| `usuario_id` | `BIGINT` | Não | FK (`auth_user.id`) | Estudante proprietário da atividade. |
| `disciplina_id` | `BIGINT` | Não | FK (`atividades_disciplina.id`) | Disciplina à qual a atividade pertence. |
| `titulo` | `VARCHAR(150)` | Não | — | Título resumido da atividade. |
| `descricao` | `TEXT` | Sim | — | Detalhes, observações ou tópicos de estudo. |
| `tipo` | `VARCHAR(20)` | Não | Enum: `TAREFA`, `PROVA`, `TRABALHO`, `REVISAO` | Categoria da atividade acadêmica. |
| `status` | `VARCHAR(20)` | Não | Enum: `PENDENTE`, `EM_ANDAMENTO`, `CONCLUIDA` | Situação atual da atividade. |
| `prioridade` | `VARCHAR(10)` | Não | Enum: `BAIXA`, `MEDIA`, `ALTA` | Nível de urgência/prioridade. |
| `data_entrega` | `DATE` | Não | Indexado | Data prevista para entrega ou realização. |
| `horas_estimadas` | `DECIMAL(5,2)` | Não | Default: `1.00`, `>= 0` | Tempo estimado de dedicação (em horas). |
| `horas_realizadas` | `DECIMAL(5,2)` | Não | Default: `0.00`, `>= 0` | Tempo efetivamente estudado (em horas). |
| `eh_feriado` | `BOOLEAN` | Não | Default: `False` | Indica se `data_entrega` coincide com feriado nacional. |
| `nome_feriado` | `VARCHAR(120)` | Sim | — | Nome do feriado retornado pela API externa, se houver. |
| `criada_em` | `DATETIME` | Não | Auto | Data e hora de criação do registro. |
| `atualizada_em` | `DATETIME` | Não | Auto | Data e hora da última alteração. |

---

### 2.5 Tabela `atividades_feriadocache` (App `atividades`)
Cache local de feriados nacionais obtidos da BrasilAPI.

| Campo | Tipo | Nulo | Chave / Restrição | Descrição |
| --- | --- | --- | --- | --- |
| `id` | `BIGINT` | Não | PK, Auto-incremento | Identificador único do registro. |
| `data` | `DATE` | Não | UNIQUE, Indexado | Data do feriado nacional (`YYYY-MM-DD`). |
| `nome` | `VARCHAR(120)` | Não | — | Nome oficial do feriado (ex.: `Independência do Brasil`). |
| `tipo` | `VARCHAR(50)` | Não | Default: `national` | Abrangência do feriado retornada pela API. |
| `ano` | `INTEGER` | Não | Indexado | Ano de referência do feriado (ex.: `2026`). |
| `consultado_em` | `DATETIME` | Não | Auto | Timestamp em que o registro foi obtido da API. |