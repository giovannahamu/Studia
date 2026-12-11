# Contrato Inicial da API REST — Studia

**Versão da API:** `v1`  
**URL-Base (Local):** `http://127.0.0.1:8000/api/v1/`  
**URL-Base (Produção):** `https://studia-web.onrender.com/api/v1/`  
**Formato de Dados:** `application/json` (UTF-8)  
**Autenticação:** Sessão Django (`SessionAuthentication`) ou Basic/Token Auth (`IsAuthenticated` obrigatório por padrão).  

---

## 1. Visão Geral dos Recursos Expostos

A API REST do **Studia** permite que clientes autorizados consultem e gerenciem disciplinas, atividades acadêmicas e indicadores consolidados de desempenho do estudante autenticado, garantindo que cada usuário acesse exclusivamente seus próprios registros.

| Recurso | Endpoint | Métodos HTTP | Descrição |
| --- | --- | --- | --- |
| **Disciplinas** | `/api/v1/disciplinas/` | `GET`, `POST` | Lista as disciplinas do estudante ou cadastra uma nova. |
| **Detalhe da Disciplina** | `/api/v1/disciplinas/{id}/` | `GET`, `PUT`, `PATCH`, `DELETE` | Consulta, atualiza ou remove uma disciplina específica. |
| **Atividades** | `/api/v1/atividades/` | `GET`, `POST` | Lista atividades (com suporte a filtros) ou cria uma nova atividade. |
| **Detalhe da Atividade** | `/api/v1/atividades/{id}/` | `GET`, `PUT`, `PATCH`, `DELETE` | Consulta, atualiza ou exclui uma atividade específica. |
| **Resumo de Desempenho** | `/api/v1/resumo/` | `GET` | Retorna indicadores consolidados (totais, concluídas, atrasadas, horas). |

---

## 2. Detalhamento dos Endpoints Principais

### 2.1 Listar e Filtrar Atividades
* **Endpoint:** `GET /api/v1/atividades/`
* **Autenticação:** Obrigatória
* **Parâmetros de Consulta (Query Params — Opcionais):**
  * `disciplina` (int): Filtra pelo ID da disciplina.
  * `status` (string): `PENDENTE`, `EM_ANDAMENTO` ou `CONCLUIDA`.
  * `prioridade` (string): `BAIXA`, `MEDIA` ou `ALTA`.
  * `search` (string): Busca textual no título ou descrição.
* **Resposta de Sucesso (`200 OK`):**
```json
[
  {
    "id": 12,
    "disciplina": 3,
    "disciplina_nome": "Desenvolvimento Web",
    "titulo": "Entrega da Fase 1",
    "descricao": "Documentação completa e diagramas no GitHub",
    "tipo": "TRABALHO",
    "status": "EM_ANDAMENTO",
    "prioridade": "ALTA",
    "data_entrega": "2026-12-15",
    "horas_estimadas": "6.00",
    "horas_realizadas": "3.50",
    "eh_feriado": false,
    "nome_feriado": null
  }
]
```

### 2.2 Criar Nova Atividade
* **Endpoint:** `POST /api/v1/atividades/`
* **Autenticação:** Obrigatória
* **Corpo da Requisição (`application/json`):**

```json
{
  "disciplina": 3,
  "titulo": "Revisão para Prova P1",
  "descricao": "Revisar arquitetura MVT e API REST",
  "tipo": "REVISAO",
  "status": "PENDENTE",
  "prioridade": "MEDIA",
  "data_entrega": "2026-12-25",
  "horas_estimadas": "4.00"
}
```

* **Resposta de Sucesso (`201 Created`):**

```json
{
  "id": 13,
  "disciplina": 3,
  "disciplina_nome": "Desenvolvimento Web",
  "titulo": "Revisão para Prova P1",
  "descricao": "Revisar arquitetura MVT e API REST",
  "tipo": "REVISAO",
  "status": "PENDENTE",
  "prioridade": "MEDIA",
  "data_entrega": "2026-12-25",
  "horas_estimadas": "4.00",
  "horas_realizadas": "0.00",
  "eh_feriado": true,
  "nome_feriado": "Natal"
}
```

### 2.3 Consultar Resumo Consolidado
* **Endpoint:** `GET /api/v1/resumo/`
* **Autenticação:** Obrigatória
* **Resposta de Sucesso (`200 OK`):**

```json
{
  "total_atividades": 10,
  "concluidas": 6,
  "em_andamento": 2,
  "pendentes": 2,
  "atrasadas": 1,
  "percentual_conclusao": 60.0,
  "horas_estimadas_total": "32.50",
  "horas_realizadas_total": "21.00"
}
```

---

## 3. Códigos de Status HTTP e Tratamento de Erros

| Código HTTP | Significado | Exemplo de Retorno JSON |
| --- | --- | --- |
| `200 OK` | Consulta ou atualização realizada com sucesso. | Objeto ou lista JSON solicitada. |
| `201 Created` | Novo registro criado com sucesso. | Objeto criado com `id` gerado. |
| `204 No Content` | Registro excluído com sucesso. | Corpo vazio. |
| `400 Bad Request` | Erro de validação nos dados enviados. | `{"titulo": ["Este campo é obrigatório."]}` |
| `401 Unauthorized` / `403 Forbidden` | Usuário não autenticado ou sem permissão. | `{"detail": "As credenciais de autenticação não foram fornecidas."}` |
| `404 Not Found` | Recurso inexistente ou pertence a outro usuário. | `{"detail": "Não encontrado."}` |
