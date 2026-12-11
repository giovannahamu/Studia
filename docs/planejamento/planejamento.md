# Planejamento do Studia

Última atualização: 2026-12-10.

## Integrantes e responsabilidades gerais

| Integrante | Usuário no GitHub | Responsabilidade principal |
| --- | --- | --- |
| Giovanna Hamú Borba de Carvalho | giovannahamu | Coordenação, documentação, segurança e publicação |
| Gabriel Takeuchi | gabrielstak | Casos de uso, modelo de dados e API |
| Heleno Júnior | HelenoJr05 | Arquitetura, integração externa e interface |

## Backlog (lista de tarefas)

| # | Tarefa | Fase | Responsável | Status |
| --- | --- | --- | --- | --- |
| 1 | Repositório, colaboradores e README inicial | 1 | Giovanna | Concluído |
| 2 | Documento de Visão | 1 | Giovanna | Concluído |
| 3 | Casos de uso (diagrama UML e especificação textual) | 1 | Gabriel | Concluído |
| 4 | Arquitetura (diagrama UML e texto) | 1 | Heleno | Concluído |
| 5 | Modelo de dados (diagrama ER e dicionário) | 1 | Gabriel | Concluído |
| 6 | Contrato inicial da API REST própria | 1 | Gabriel | Concluído |
| 7 | Plano de integração com a API externa | 1 | Heleno | Concluído |
| 8 | Identidade visual e protótipos das telas | 1 | Heleno | Concluído |
| 9 | Planejamento (este documento) | 1 | Giovanna | Concluído |
| 10 | Implementação: cadastro, busca e relatório | 2 | Gabriel | Concluído |
| 11 | API REST própria e documentação (Swagger) | 2 | Gabriel | Concluído |
| 12 | Consumo da API externa (BrasilAPI) | 2 | Heleno | Concluído |
| 13 | Testes | 2 | Giovanna | Concluído |
| 14 | SAST (análise estática) | 2 | Giovanna | Concluído |
| 15 | Publicação com HTTPS | 2 | Giovanna | Concluído |
| 16 | DAST (análise dinâmica) | 2 | Giovanna | Concluído |
| 17 | Correções e relatório de segurança | 2 | Giovanna | Concluído |
| 18 | Apresentação final | 2 | Todos | Conforme data definida pelo professor |

## Marcos

| Marco | Data | Situação |
| --- | --- | --- |
| Repositório criado e base do projeto enviada | 2026-12-07 | Concluído |
| Documentação da Fase 1 versionada em `docs/` | 2026-12-08 | Concluído |
| Entrega da Fase 1 | 2026-12-10 | Concluído |
| Entrega da Fase 2 (aplicação publicada, SAST e DAST) | Já enviada ao professor | Concluído |
| Aplicação publicada e disponível até o fim da avaliação | Até a data informada pelo professor | Em andamento |

## Riscos

| Risco | Probabilidade | Impacto | O que fazer se acontecer |
| --- | --- | --- | --- |
| Trabalho e commits concentrados em uma só pessoa | Alta | Alto | Dar a cada integrante entregáveis próprios (tabela de responsabilidades) e conferir o histórico do GitHub com frequência |
| Segredos ou dados pessoais expostos no repositório público | Baixa | Alto | Usar o `.gitignore`, rodar `git status` antes de cada commit, ligar o secret scanning do GitHub e usar só dados fictícios |
| API de feriados indisponível ou com limite de requisições | Média | Médio | Usar timeout, tratar falhas e guardar localmente os feriados já consultados (FeriadoCache) |
| Aplicação fora do ar durante a avaliação | Média | Alto | Acessar a URL pública antes das demonstrações, pois o plano gratuito da hospedagem pode demorar na primeira requisição |
| Documentos da Fase 1 incoerentes entre si ou com o código | Média | Médio | Revisão cruzada entre os integrantes e conferência da documentação contra o sistema publicado |

## Estratégia de execução

A Fase 1 foi feita na ordem em que um documento depende do anterior: Visão, casos de uso, modelo de dados, arquitetura, contrato da API, plano da API externa e, por fim, identidade visual e protótipos. Cada integrante faz os commits dos documentos pelos quais é responsável, e cada documento é revisado por outra pessoa do grupo.

A Fase 2 implementou o que foi documentado: cadastro, busca e relatório, depois a API própria e a integração externa, seguidos de testes, SAST, publicação, DAST, correções e relatório de segurança. Antes de cada entrega, o grupo percorre os checklists das seções 6.4 e 10 do enunciado.
