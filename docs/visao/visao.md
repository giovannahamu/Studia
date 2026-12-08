# Documento de Visão — Studia

**Versão:** 1.0  
**Data:** 2026-12-08  
**Responsável:** Giovanna Hamú Borba de Carvalho  

---

## 1. Contexto e Problema

Estudantes universitários e de cursos técnicos lidam diariamente com múltiplas disciplinas, prazos de entrega, provas, listas de exercícios e metas de revisão distribuídos em diferentes plataformas (avisos em sala, ambientes virtuais, anotações soltas). A falta de centralização e de visibilidade sobre prazos e feriados acadêmicos frequentemente resulta em acúmulo de tarefas, perda de datas importantes e dificuldade para acompanhar o próprio progresso ao longo do semestre.

O **Studia** surge para resolver esse problema oferecendo um ambiente web centralizado, simples e acessível para organização da rotina acadêmica, acompanhamento de atividades e análise de desempenho individual.

## 2. Justificativa

Ferramentas genéricas de produtividade costumam ser excessivamente complexas ou desconectadas do calendário acadêmico brasileiro. Uma aplicação web focada especificamente no fluxo de estudo — integrando disciplinas, prazos, status de execução, relatórios de progresso e consulta automática a feriados nacionais — reduz a sobrecarga cognitiva do estudante e facilita o planejamento realista de entregas e sessões de estudo.

## 3. Objetivos

### 3.1 Objetivo Geral
Desenvolver e publicar uma aplicação web segura em Python e Django para gerenciamento de disciplinas, atividades acadêmicas e acompanhamento de produtividade estudantil, expondo uma API REST própria e integrando uma API pública de feriados.

### 3.2 Objetivos Específicos
* Permitir o cadastro, consulta, edição e exclusão (CRUD) de disciplinas e atividades de estudo por usuário autenticado.
* Disponibilizar busca e filtragem rápida de atividades por título, disciplina, status, prioridade e prazo.
* Gerar relatórios consolidados de desempenho (atividades concluídas, pendentes, atrasadas e horas dedicadas) com opção de visualização e exportação/impressão.
* Alertar o estudante quando a data de entrega ou estudo planejada coincidir com um feriado nacional, por meio de integração com API externa.
* Disponibilizar endpoints REST documentados em JSON para consulta estruturada dos dados.

## 4. Público-Alvo e Stakeholders

| Perfil / Stakeholder | Descrição e Interesse |
| --- | --- |
| **Estudantes (Usuário Final)** | Alunos de graduação, ensino técnico ou preparatórios que precisam organizar disciplinas, prazos e metas de estudo. |
| **Aplicações / Clientes de API** | Sistemas externos ou scripts autorizados que consomem os dados resumidos de atividades via API REST. |
| **Equipe de Desenvolvimento** | Giovanna, Gabriel e Heleno — responsáveis pela concepção, implementação, testes, segurança e hospedagem. |
| **Professor Avaliador** | Prof. Felippe Pires Ferreira — responsável pela avaliação da arquitetura, código, documentação, publicação e segurança. |

## 5. Escopo do Projeto

### 5.1 Funcionalidades Incluídas (Dentro do Escopo)
1. **Gestão de Contas (`contas`):** Cadastro de estudantes, login, logout e isolamento dos dados por usuário autenticado.
2. **Cadastro de Disciplinas e Atividades (`atividades`):** Criação, visualização, edição e exclusão de matérias e tarefas (com título, descrição, tipo, data de entrega, prioridade, horas estimadas/realizadas e status).
3. **Busca e Filtros:** Pesquisa textual e filtros combinados por disciplina, status (pendente, em andamento, concluída) e período.
4. **Relatórios de Desempenho:** Painel consolidado com indicadores de conclusão por disciplina e período, permitindo impressão ou exportação (CSV/PDF).
5. **Integração com API Externa (Feriados):** Consulta automática à API de feriados nacionais (ex.: BrasilAPI) ao cadastrar ou editar datas de atividades, sinalizando feriados e armazenando cache local para resiliência.
6. **API REST Própria:** Endpoints em JSON (Django REST Framework) com autenticação, códigos HTTP adequados e documentação OpenAPI/Swagger.

### 5.2 Itens Fora do Escopo
* Aplicativo mobile nativo (Android/iOS) — o sistema será web responsivo.
* Compartilhamento colaborativo de tarefas em tempo real entre múltiplos estudantes.
* Integração direta com sistemas acadêmicos institucionais (SIGAA, Canvas, Moodle).
* Notificações push ou envio automatizado de e-mails/SMS.

## 6. Restrições e Premissas

### 6.1 Restrições
* **Tecnológicas:** Backend obrigatoriamente desenvolvido em Python e Django, com API REST em Django REST Framework e banco de dados relacional.
* **Segurança:** Nenhum segredo, chave ou arquivo `.env` pode ser versionado no GitHub; aplicação em produção deve operar com `DEBUG=False` e HTTPS.
* **Prazo e Equipe:** Desenvolvimento dividido em duas fases acadêmicas por equipe de 3 integrantes.

### 6.2 Premissas
* Os usuários possuem acesso à Internet e navegador web atualizado em computador ou dispositivo móvel.
* A API pública de feriados utilizada permanecerá acessível gratuitamente durante o desenvolvimento e avaliação (com fallback local previsto em caso de falha).

## 7. Riscos Iniciais

* **Indisponibilidade da API externa de feriados:** Mitigado com configuração de timeout, tratamento de exceções e persistência em cache local no banco de dados.
* **Concentração de tarefas em um único membro:** Mitigado pela divisão explícita de entregas no `planejamento.md` e acompanhamento semanal de commits.
* **Falhas de configuração em produção:** Mitigado pela padronização via variáveis de ambiente (`dj-database-url`, `WhiteNoise`, `ALLOWED_HOSTS`) e testes antecipados de deploy.

## 8. Critérios de Sucesso

* Todos os entregáveis documentais da Fase 1 versionados no GitHub com rastreabilidade entre si.
* Funcionalidades essenciais (CRUD, busca, relatório, API REST e integração com feriados) operando sem erros na URL pública HTTPS.
* Relatórios de análise estática (SAST) e dinâmica (DAST) executados, interpretados e documentados em `/docs/seguranca` com evidência de correção dos achados críticos/altos.