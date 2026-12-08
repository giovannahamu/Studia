# Plano de Integração com API Externa — Studia

**Versão:** 1.0  
**Data:** 2026-12-08  
**API Escolhida:** BrasilAPI — Endpoint de Feriados Nacionais  
**Documentação Oficial:** [https://brasilapi.com.br/docs#tag/Feriados-Nacionais](https://brasilapi.com.br/docs#tag/Feriados-Nacionais)  

---

## 1. Finalidade e Utilidade no Sistema

Ao cadastrar ou editar uma atividade acadêmica com uma data de entrega ou estudo (`data_entrega`), o **Studia** consulta automaticamente os feriados nacionais brasileiros do ano correspondente. Caso a data escolhida coincida com um feriado nacional (ex.: Tiradentes, Independência, Natal), o sistema sinaliza visualmente o registro (`eh_feriado = True` e `nome_feriado`), alertando o estudante sobre possível suspensão de aulas, fechamento de bibliotecas ou oportunidade de revisão.

---

## 2. Especificação Técnica do Consumo

* **URL do Endpoint Consumido:** `GET [https://brasilapi.com.br/api/feriados/v1/](https://brasilapi.com.br/api/feriados/v1/){ano}`
* **Parâmetro de Rota:** `{ano}` — inteiro com 4 dígitos (ex.: `2026`).
* **Autenticação / Chaves:** A BrasilAPI é pública e gratuita para consultas de feriados nacionais, não exigindo chave de API (`API_KEY`) ou token secreto.
* **Dados Utilizados da Resposta JSON:**
  * `date` (`YYYY-MM-DD`): Data do feriado, comparada com `atividade.data_entrega`.
  * `name` (string): Nome oficial do feriado armazenado em `atividade.nome_feriado`.
  * `type` (string): Tipo do feriado (`national`).

### Exemplo de Resposta da BrasilAPI (`200 OK`):

```json
[
  {
    "date": "2026-01-01",
    "name": "Confraternização mundial",
    "type": "national"
  },
  {
    "date": "2026-12-25",
    "name": "Natal",
    "type": "national"
  }
]