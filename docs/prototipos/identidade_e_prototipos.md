# Identidade Visual e Protótipos — Studia

**Versão:** 1.0  
**Data:** 2026-12-08  

---

## 1. Identidade Visual

### 1.1 Nome e Conceito
* **Nome:** **Studia** (derivado de *studia*, plural neutro em latim para "estudos, dedicação intelectual").
* **Proposta Visual:** Interface limpa, minimalista e sem distrações, projetada para reduzir a fadiga visual durante longas sessões de planejamento acadêmico.

### 1.2 Paleta de Cores
| Papel | Nome | Código Hex | Aplicação |
| --- | --- | --- | --- |
| **Primária** | Azul Índigo Acadêmico | `#1E3A8A` | Barra de navegação, títulos principais e botões de ação primária. |
| **Secundária / Destaque** | Azul Cobalto | `#2563EB` | Links ativos, bordas de foco e indicadores de progresso. |
| **Fundo Principal** | Cinza Gelo | `#F8FAFC` | Fundo geral das páginas para conforto visual. |
| **Superfície / Cards** | Branco Puro | `#FFFFFF` | Cartões de atividades, formulários e tabelas de relatório. |
| **Texto Principal** | Ardósia Escuro | `#0F172A` | Títulos e textos principais (alto contraste WCAG AAA). |
| **Sucesso / Concluído** | Verde Esmeralda | `#059669` | Status "Concluída" e metas atingidas. |
| **Alerta / Feriado** | Âmbar Dourado | `#D97706` | Destaque visual quando a data coincide com feriado nacional. |
| **Urgente / Atrasado** | Vermelho Carmim | `#DC2626` | Prioridade Alta, atividades atrasadas e exclusão. |

### 1.3 Tipografia
* **Títulos e Marca:** `Plus Jakarta Sans` (ou `Inter` / `Segoe UI` como fallback do sistema), pesos `600` e `700`.
* **Corpo de Texto e Tabelas:** `Inter` (ou `system-ui, -apple-system, sans-serif`), peso `400` e `500`, tamanho base `16px` (`1rem`).
* **Dados Numéricos e Códigos:** `JetBrains Mono` (ou `monospace`) para horas, datas e códigos de disciplina.

### 1.4 Logotipo e Assinatura Visual
* **Marca Textual:** `Studia` em negrito (`#1E3A8A`) acompanhado de ícone vetorial (SVG) de livro aberto com marcador de progresso (`#2563EB`), aplicado no cabeçalho da aplicação e na tela de autenticação.

---

## 2. Protótipos das Telas Essenciais (Wireframes)

### Tela 1 — Login e Cadastro (`/contas/login/` e `/contas/cadastro/`)

```text
+-------------------------------------------------------+
|                   [Ícone] STUDIA                      |
|         Organize suas disciplinas e entregas          |
+-------------------------------------------------------+
|  Usuário:   [_____________________________________]   |
|  Senha:     [_____________________________________]   |
|                                                       |
|             [        Entrar no Studia        ]        |
|                                                       |
|        Não possui conta? Cadastre-se gratuitamente    |
+-------------------------------------------------------+
```
### Tela 2 — Painel Principal, Listagem e Busca (/)
```text
+-----------------------------------------------------------------------+
| [Studia]   Atividades | Disciplinas | Relatórios | API Docs   [Sair]  |
+-----------------------------------------------------------------------+
| Resumo: [ 10 Total ]  [ 6 Concluídas ]  [ 1 Atrasada ]  [ 21h/32h ]   |
+-----------------------------------------------------------------------+
| Buscar: [_______________]  Disciplina: [Todas v]  Status: [Todos v]   |
| [ Filtrar ]  [ Limpar ]                       [ + Nova Atividade ]    |
+-----------------------------------------------------------------------+
| Título                 | Disciplina | Entrega    | Status    | Ações  |
|------------------------|------------|------------|-----------|--------|
| Entrega da Fase 1      | Dev Web    | 15/12/2026 | Andamento | [E][X] |
| Revisão Prova P1       | Dev Web    | 25/12/2026 | Pendente  | [E][X] |
|   └─ [!] Feriado Nacional: Natal (BrasilAPI)                          |
+-----------------------------------------------------------------------+
```
### Tela 3 — Cadastro / Edição de Atividade (/atividades/nova/)
```text
+-----------------------------------------------------------------------+
| [Studia]   Atividades | Disciplinas | Relatórios | API Docs   [Sair]  |
+-----------------------------------------------------------------------+
| Nova Atividade de Estudo                                              |
|-----------------------------------------------------------------------|
| Título *:      [___________________________________________________]  |
| Disciplina *:  [ Desenvolvimento Web (DWEB-01)                  v ]  |
| Tipo:          [ Tarefa v ]    Prioridade: [ Alta v ]                 |
| Data Entrega*: [ 25/12/2026 ]  Horas Estimadas: [ 4.0 ]               |
| Descrição:     [___________________________________________________]  |
|                                                                       |
| [ Salvar Atividade ]   [ Cancelar ]                                   |
+-----------------------------------------------------------------------+
```
### Tela 4 — Relatório Consolidado (/relatorios/)
```text
+-----------------------------------------------------------------------+
| [Studia]   Atividades | Disciplinas | Relatórios | API Docs   [Sair]  |
+-----------------------------------------------------------------------+
| Relatório de Desempenho Acadêmico         [ Exportar CSV ] [ Imprimir ]|
| Filtro Período: [ 01/12/2026 ] até [ 31/12/2026 ]   [ Atualizar ]     |
+-----------------------------------------------------------------------+
| Disciplina       | Total | Concluídas | % Conclusão | Horas Realiz.   |
|------------------|-------|------------|-------------|-----------------|
| Desenvolvimento  |   5   |     4      |     80%     | 14.5h / 18.0h   |
| Banco de Dados   |   5   |     2      |     40%     |  6.5h / 14.5h   |
+-----------------------------------------------------------------------+
```

