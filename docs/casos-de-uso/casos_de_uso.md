# Especificação de Casos de Uso — Studia

**Versão:** 1.0  
**Data:** 2026-12-08  
**Diagrama UML:** `diagrama_casos_de_uso.puml` / `diagrama_casos_de_uso.png`  

---

## 1. Atores do Sistema

| Ator | Tipo | Descrição |
| --- | --- | --- |
| **Estudante** | Primário (Humano) | Usuário autenticado que cadastra disciplinas, gerencia atividades, realiza buscas e gera relatórios de estudo. |
| **Cliente API** | Primário (Sistema) | Aplicação ou script autorizado que consome os endpoints JSON da API REST própria do Studia. |
| **API Externa de Feriados** | Secundário (Sistema Externo) | Serviço público (BrasilAPI) consultado pelo Studia para verificar se a data de entrega/estudo coincide com feriado nacional. |

---

## 2. Especificação Textual dos Casos de Uso

### UC01 — Gerenciar Conta de Estudante (Cadastro e Autenticação)
* **Atores:** Estudante
* **Objetivo:** Permitir que o estudante crie uma conta própria, autentique-se no sistema e encerre sua sessão com segurança.
* **Precondições:** O usuário acessa a aplicação web do Studia.
* **Pós-condições:** Conta criada no banco de dados e/ou sessão autenticada iniciada, isolando os dados do estudante.
* **Fluxo Principal (Login):**
  1. O estudante acessa a tela de login e informa nome de usuário e senha.
  2. O sistema valida as credenciais informadas.
  3. O sistema autentica o usuário e redireciona para o painel principal de atividades.
* **Fluxos Alternativos:**
  * **FA01 — Novo Cadastro:** O usuário seleciona "Criar conta", preenche nome de usuário, e-mail e senha válida conforme regras do Django, e o sistema cria o perfil e realiza o login automático.
  * **FA02 — Logout:** O usuário autenticado aciona "Sair" e o sistema encerra a sessão, redirecionando para a tela de login.
* **Exceções:**
  * **EX01 — Credenciais Inválidas:** O sistema exibe mensagem informando usuário ou senha incorretos sem revelar qual campo falhou.
  * **EX02 — Senha Fraca ou Usuário Existente:** O sistema bloqueia o cadastro e exibe os critérios mínimos de senha ou alerta de duplicidade.

---

### UC02 — Gerenciar Disciplinas
* **Atores:** Estudante
* **Objetivo:** Permitir incluir, consultar, editar e excluir disciplinas cursadas pelo estudante.
* **Precondições:** O estudante está autenticado no sistema.
* **Pós-condições:** Disciplina criada, atualizada ou removida da base de dados vinculada ao estudante.
* **Fluxo Principal (Cadastro):**
  1. O estudante acessa a seção "Disciplinas" e seleciona "Nova Disciplina".
  2. O estudante informa nome da disciplina, código/sigla (opcional), semestre/período e cor de identificação.
  3. O sistema valida os campos obrigatórios e salva a disciplina vinculada ao usuário logado.
  4. O sistema exibe mensagem de confirmação e atualiza a listagem.
* **Fluxos Alternativos:**
  * **FA01 — Editar Disciplina:** O estudante seleciona uma disciplina existente, altera seus dados e salva.
  * **FA02 — Excluir Disciplina:** O estudante solicita a exclusão de uma disciplina e confirma a ação na tela de confirmação.
* **Exceções:**
  * **EX01 — Campos Obrigatórios Vazios ou Nome Duplicado:** O sistema impede o salvamento e destaca os campos inválidos.

---

### UC03 — Gerenciar Atividades de Estudo
* **Atores:** Estudante
* **Objetivo:** Permitir cadastrar, visualizar, editar, concluir e excluir atividades acadêmicas (tarefas, provas, trabalhos, revisões), incluindo automaticamente a verificação de feriado (`UC04`).
* **Precondições:** O estudante está autenticado e possui ao menos uma disciplina cadastrada.
* **Pós-condições:** Atividade salva/atualizada no banco de dados com indicador visual caso a data de entrega coincida com um feriado nacional.
* **Fluxo Principal (Cadastro):**
  1. O estudante seleciona "Nova Atividade".
  2. O estudante preenche título, descrição, disciplina, tipo (prova, trabalho, exercício, revisão), data de entrega, prioridade, horas estimadas e status inicial.
  3. O sistema valida os dados de entrada.
  4. O sistema executa `UC04` para verificar se a data de entrega é um feriado nacional.
  5. O sistema persiste a atividade, exibe mensagem de sucesso (e alerta de feriado, se aplicável) e retorna à listagem.
* **Fluxos Alternativos:**
  * **FA01 — Editar ou Concluir Atividade:** O estudante altera detalhes da atividade, registra horas estudadas ou marca o status como "Concluída".
  * **FA02 — Excluir Atividade:** O estudante seleciona a opção de excluir e confirma a remoção.
* **Exceções:**
  * **EX01 — Dados Inválidos (ex.: horas negativas ou título vazio):** O sistema rejeita a submissão e exibe mensagem de erro clara.

---

### UC04 — Verificar Feriado na Data da Atividade (Inclusão)
* **Atores:** API Externa de Feriados (BrasilAPI)
* **Objetivo:** Consultar se a data informada na atividade corresponde a um feriado nacional brasileiro.
* **Precondições:** Uma atividade está sendo criada ou editada com uma data de entrega definida.
* **Pós-condições:** Informação de feriado vinculada à atividade (e salva em cache local para consultas futuras).
* **Fluxo Principal:**
  1. O sistema verifica se os feriados do ano correspondente já estão armazenados no cache local do banco de dados.
  2. Caso não estejam, o sistema realiza uma requisição HTTP GET à BrasilAPI (`/api/feriados/v1/{ano}`) com timeout configurado.
  3. O sistema armazena os feriados retornados no cache local e compara com a data da atividade.
  4. Se houver coincidência, marca a atividade com o nome do feriado correspondente.
* **Exceções:**
  * **EX01 — API Externa Indisponível ou Timeout:** O sistema captura o erro de rede/timeout, registra o ocorrido em log e permite que o cadastro da atividade continue normalmente sem interromper o usuário.

---

### UC05 — Buscar e Filtrar Atividades
* **Atores:** Estudante
* **Objetivo:** Localizar rapidamente atividades cadastradas por meio de palavra-chave e filtros combinados.
* **Precondições:** O estudante está autenticado no sistema.
* **Pós-condições:** Lista filtrada exibida na tela conforme os critérios selecionados.
* **Fluxo Principal:**
  1. O estudante acessa a listagem de atividades.
  2. O estudante informa um termo de busca (título/descrição) e/ou seleciona filtros de disciplina, status, prioridade ou intervalo de datas.
  3. O sistema executa a consulta filtrada considerando apenas os registros do estudante logado.
  4. O sistema exibe os resultados correspondentes.
* **Fluxos Alternativos:**
  * **FA01 — Limpar Filtros:** O estudante limpa os critérios e visualiza novamente todas as suas atividades.
* **Exceções:**
  * **EX01 — Nenhum Resultado Encontrado:** O sistema exibe mensagem amigável informando que nenhuma atividade corresponde aos filtros aplicados.

---

### UC06 — Gerar Relatório de Desempenho
* **Atores:** Estudante
* **Objetivo:** Consolidar indicadores de progresso acadêmico por disciplina e período, permitindo visualização na tela e exportação/impressão.
* **Precondições:** O estudante está autenticado no sistema.
* **Pós-condições:** Relatório consolidado exibido e, opcionalmente, exportado em CSV ou impresso.
* **Fluxo Principal:**
  1. O estudante acessa a página "Relatórios".
  2. O estudante seleciona o período desejado e/ou uma disciplina específica.
  3. O sistema calcula o total de atividades, percentual de conclusão, atividades atrasadas e total de horas estimadas versus realizadas por disciplina.
  4. O sistema exibe os indicadores consolidados em formato tabular e visual.
* **Fluxos Alternativos:**
  * **FA01 — Exportar CSV ou Imprimir:** O estudante aciona "Exportar CSV" para baixar o arquivo tabulado ou "Imprimir" para gerar versão formatada de impressão.
* **Exceções:**
  * **EX01 — Sem Dados no Período:** O sistema apresenta indicadores zerados e orienta o cadastro de atividades.

---

### UC07 — Consultar Dados via API REST
* **Atores:** Cliente API
* **Objetivo:** Permitir que clientes autorizados consultem disciplinas, atividades e resumo de desempenho em formato JSON.
* **Precondições:** O cliente possui credenciais válidas para autenticação na API.
* **Pós-condições:** Resposta JSON retornada com código de status HTTP adequado.
* **Fluxo Principal:**
  1. O Cliente API envia uma requisição HTTP GET autenticada para um endpoint `/api/v1/` (ex.: `/api/v1/atividades/` ou `/api/v1/resumo/`).
  2. O sistema valida a autenticação e aplica eventuais filtros passados via query string.
  3. O sistema serializa os dados do usuário autenticado e retorna HTTP `200 OK` com payload JSON.
* **Exceções:**
  * **EX01 — Não Autenticado:** O sistema retorna HTTP `401 Unauthorized` ou `403 Forbidden`.
  * **EX02 — Recurso Inexistente:** O sistema retorna HTTP `404 Not Found`.