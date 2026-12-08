# Planejamento do Studia
 
Última atualização: 2026-12-08.
 
## Integrantes e responsabilidades gerais
 
| Integrante | Usuário no GitHub | Responsabilidade principal |
| --- | --- | --- |
| Giovanna Hamú Borba de Carvalho | giovannahamu | Coordenação, documentação, segurança e publicação |
| Gabriel | [a informar] | Casos de uso, modelo de dados e API |
| Heleno | | Arquitetura, integração externa e interface |
 
## Backlog (lista de tarefas)
 
| # | Tarefa | Fase | Responsável | Prazo | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Repositório, colaboradores e README inicial | 1 | Giovanna | a confirmar | Em andamento |
| 2 | Documento de Visão | 1 | Giovanna | a confirmar | A fazer |
| 3 | Casos de uso (diagrama UML e especificação textual) | 1 | Gabriel | a confirmar | A fazer |
| 4 | Arquitetura (diagrama UML e texto) | 1 | Heleno | a confirmar | A fazer |
| 5 | Modelo de dados (diagrama ER e dicionário) | 1 | Gabriel | a confirmar | A fazer |
| 6 | Contrato inicial da API REST própria | 1 | Gabriel | a confirmar | A fazer |
| 7 | Plano de integração com a API externa | 1 | Heleno | a confirmar | A fazer |
| 8 | Identidade visual e protótipos das telas | 1 | Heleno | a confirmar | A fazer |
| 9 | Planejamento (este documento) | 1 | Giovanna | a confirmar | Em andamento |
| 10 | Implementação: cadastro, busca e relatório | 2 | Gabriel | a confirmar | A fazer |
| 11 | API REST própria e documentação | 2 | Gabriel | a confirmar | A fazer |
| 12 | Consumo da API externa | 2 | Heleno | a confirmar | A fazer |
| 13 | Testes | 2 | Giovanna | a confirmar | A fazer |
| 14 | SAST (análise estática) | 2 | Giovanna | a confirmar | A fazer |
| 15 | Publicação com HTTPS | 2 | Giovanna | a confirmar | A fazer |
| 16 | DAST (análise dinâmica) | 2 | Giovanna | a confirmar | A fazer |
| 17 | Correções e relatório de segurança | 2 | Giovanna | a confirmar | A fazer |
| 18 | Apresentação final | 2 | Todos | a confirmar | A fazer |
 
## Marcos
 
| Marco | Data | Situação |
| --- | --- | --- |
| Repositório criado e base do projeto enviada | 2026-12-07 | Concluído |
| Colaboradores adicionados ao repositório | a confirmar | A fazer |
| Entrega da Fase 1 | a confirmar | A fazer |
| Entrega da Fase 2 | a confirmar | A fazer |
| Aplicação publicada e disponível até o fim da avaliação | a confirmar | A fazer |
 
## Riscos
 
| Risco | Probabilidade | Impacto | O que fazer se acontecer |
| --- | --- | --- | --- |
| Trabalho e commits concentrados em uma só pessoa | Alta | Alto | Adicionar os colaboradores, dar a cada integrante entregáveis próprios e conferir o histórico do GitHub com frequência |
| Datas de entrega ainda não confirmadas | Média | Alto | Perguntar ao professor e planejar a partir da data mais próxima |
| Segredos ou dados pessoais expostos no repositório público | Baixa | Alto | Usar o `.gitignore`, rodar `git status` antes de cada commit, ligar o secret scanning do GitHub e usar só dados fictícios |
| API de feriados indisponível ou com limite de requisições | Média | Médio | Usar timeout, tratar falhas e guardar localmente os feriados já consultados, para que o cadastro continue funcionando |
| Aplicação fora do ar durante a avaliação | Média | Alto | Escolher cedo uma hospedagem com HTTPS e banco compatível e testar a publicação bem antes do prazo |
| Documentos da Fase 1 incoerentes entre si | Média | Médio | Montar uma tabela de rastreabilidade (visão, casos de uso, modelo de dados e API) e fazer revisão cruzada entre os integrantes |
 
## Estratégia de execução até a Fase 2
 
A Fase 1 será feita na ordem em que um documento depende do anterior: Visão, casos de uso, modelo de dados, arquitetura, contrato da API, plano da API externa e, por fim, identidade visual e protótipos. Cada integrante faz os commits dos documentos pelos quais é responsável, e cada documento é revisado por outra pessoa do grupo antes da entrega, para manter a coerência entre eles.
 
Antes de começar a trabalhar, cada um roda `git pull`, e um mesmo arquivo é editado por uma pessoa de cada vez, para evitar conflitos.
 
A Fase 2 pós entrega da Fase 1: implementação (cadastro, busca e relatório, depois a API própria e a integração externa), testes, SAST, publicação, DAST, correções e relatório de segurança, e por fim o ensaio da apresentação. Antes de cada entrega, o grupo percorre os checklists das seções 6.4 e 10 do PDF.