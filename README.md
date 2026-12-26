# Painel de Compromissos de Segurança – Packaging RJ

Painel em HTML (feito para celular) com os compromissos de segurança individuais e gerenciais da liderança de **Packaging – Cervejaria Rio de Janeiro (F. RIO JANEIRO)**.

- **Site:** https://leeogois.github.io/compromisso-seguranca/
- **Arquivo do painel:** `index.html`. É um arquivo único, sem dependências, e abre offline.
- **Dados:** foto do dia em que foram extraídos do Power BI. Eles não se atualizam sozinhos.

> Este documento guarda tudo o que foi definido na construção. As próximas **regras de atualização** devem ser escritas na seção "Regras de atualização", no fim.

---

## 1. Pessoas acompanhadas (47) e filtro de Área

O painel tem um **filtro de Área** no topo: **Packaging** (todas) · **ENG Pack** · **Retornáveis** (com sub-filtro **RET 1 / RET 2**) · **OWC** · **Refri**.
- Se uma área ficar sem pessoas, o painel mostra um aviso.
- **Para incluir ou mudar alguém de área:** altere o campo `subarea` da pessoa no `index.html`, com um destes valores: `ENG. PACK`, `RET 1`, `RET 2`, `OWC` ou `REFRI`.

**ENG. PACK** (12): Adriano Franciscao De Ananias, Anderson Miranda Dos Santos, Cauan Zeviani Honorio, Davi De Souza Dias, Francisco Anderson Moraes Gomes, Lisandro Da Silva Rocha, Mariana De Souza Pinto, Renan De Oliveira Dos Santos, Renan Dos Santos Cavalleiro, Renato Mangia Da Silva, Robert Leonardo Carreiro De Barros, Vinicius Lourenco Bardi

**RET 1** (8): Anderson Carvalho Marins, Denilton Bahiense De Souza, Edson De Barros Pereira, Luis Claudio Batista De Carvalho, Luiz Ricardo Medeiros, Pamella Cristina Gonzaga Nascimento Nazareth, Renato Paulinha Machado Assis, Thais Wilhelm Caldas

**RET 2** (9): Alessandro Araujo De Lima, Bruno De Oliveira Dias, Caique Bortoluci Bastos, Carlos Alberto Lucio Da Rocha, Joao Rafael Moura Sarte, Laercio Da Silva, Paulo Cesar Santos De Almeida, Ravardier Vargas Antunes Junior, Rodrigo De Oliveira Silva

**OWC** (13): Adriano De Freitas Pessoa, Anderson Carlos Da Silva Rezende, Carlos Felipe Duarte Coelho, Carol Cristine Da Silva, Guilherme Sabino Da Silva Vieira, Gustavo Rodrigues Da Costa, Ian Olivier Kusakawa Shiba, Jessica Gomes Da Silva, Jonathan Da Silva Santana, Leonardo Henrique Da Silva Alarcao, Luis Antonio Goncalves Da Silva Filho, Paulo Francisco Nascimento, Susan Melo Da Rocha

**REFRI** (5): Claudio Jose Da Silva Alvarez, Fabiano Lemos De Melo, Higor Sampaio Rodrigues, Leandro Leite Ferraz, Marcelo Lazari Alves

**Observações de cadastro:**
- **Não encontrado no Guardian (F. Rio Janeiro):** Renato Mangia. Pamella e Robert Leonardo passaram a aparecer em 26/12/2026.
- **No Guardian, várias pessoas não são do tipo Supervisor:**
  - Analista: Carlos Alberto, Carol Cristine, Davi e Higor;
  - Punta Estrella: Laercio e Paulo Francisco;
  - Operación Tercero: Jonathan Santana e Lisandro;
  - Operación/Téc. Área: Anderson Miranda e Mariana.
  - Por isso, use sempre **Tipo de usuario = Todos**.
- **Sem base de DTO de Packaging:** Renan de Oliveira dos Santos.
- **Sem rotina de monitoramento em dez/26:** Leonardo Alarcão, Renato Mangia e Paulo Cesar.
- **Filtro "Usuário" do Interaction Log:** tem as 47 pessoas (49 selecionados no total).

---|---|
| Alessandro Araujo de Lima | |
| Anderson Carvalho Marins | |
| Bruno de Oliveira Dias | |
| Caique Bortoluci Bastos | DTO e Monitoramento com "BORTOLUCI" (um L só) |
| Carlos Alberto Lucio da Rocha | No Guardian é tipo **Analista**, e o nome usa espaços "invisíveis" (caractere 160) |
| Denilton Bahiense de Souza | |
| Edson de Barros Pereira | |
| João Rafael Moura Sarte | Nas bases aparece sem acento: "JOAO" |
| Laercio da Silva | No Guardian é tipo **Punta Estrella** |
| Luis Claudio Batista de Carvalho | |
| Luiz Ricardo Medeiros | |
| Pamella Cristina Gonzaga Nascimento Nazareth | **Não encontrada no Guardian** de F. Rio Janeiro |
| Paulo Cesar Santos de Almeida | Sem rotina de monitoramento em 12/26 |
| Ravardier Vargas Antunes Junior | |
| Renato Paulinha Machado Assis | |
| Rodrigo de Oliveira Silva | |
| Thais Wilhelm Caldas | |

Pessoas que saíram da lista: Leonardo Gois Lascane, que estava na lista inicial, e Renan de Oliveira dos Santos, que não aparece na base de DTO de Packaging.

---

## 2. Compromissos e regras atuais

### 2.1 DTO de Segurança (OWD)
- **Meta:** 2 DTOs no mês. **DTO 1 até o dia 10** e **DTO 2 até o dia 20**. No início os prazos eram os dias 07 e 15 e depois foram alterados.
- O DTO 1 é o primeiro DTO concluído no mês. O DTO 2 é o segundo.
- **Status possíveis:**
  - realizado no prazo;
  - realizado com atraso;
  - vence hoje;
  - faltam X dias;
  - vencido;
  - não encontrado (n/e).
- O painel também mostra OWD previstos, executados, com saída e com ação IAL.
- **Saída** é a coluna "# OWD Saída": OWD que gerou saída, ou seja, um desvio.

### 2.2 Monitoramento de Segurança
- **Meta:** 1 monitoramento por semana (segunda a domingo), com **pelo menos 1 ação criada**.
- **Semanas de dez/26:**
  - S1: 01 a 06/12
  - S2: 07 a 13/12
  - S3: 14 a 20/12
  - S4: 21 a 27/12
  - S5: 28 a 31/12
- **A semana ATUAL vem do Interaction Log.** O Power BI de monitoramento só atualiza no começo da semana. Por isso:
  - o **Interaction Log** (Formulários Unidade) mostra quem já fez o monitoramento **na semana atual**;
  - o **Power BI** continua sendo usado para as semanas passadas, para o "com ação criada" e para as **ações em atraso**.
  - **O "com ação criada" da semana atual só é confirmado depois que o Power BI atualiza.** Até lá, o painel mostra esse monitoramento como "confirma na segunda" e não o marca como sem ação.
  - **Validação feita em 16/12:** na semana de 07 a 13/12, o Interaction Log trouxe as mesmas pessoas e datas do Power BI.
- **Ranking na segunda-feira:** vale a semana anterior (S-1), porque a semana nova acabou de abrir e ninguém deve perder a pontuação do monitoramento (decisão de 21/12/2026). De terça a domingo vale a semana atual. No Individual aparece "S-1 ✓ (vale no ranking hoje)".
- **`MON_ACAO_ATE`** (no `index.html`): último dia coberto pelo "com ação" do Power BI (`mon_pessoa.json`). Monitoramentos depois dessa data aparecem como "ainda sem confirmação no Power BI", e não como sem ação. Atualize essa data sempre que atualizar o `mon_pessoa.json`.
- Um monitoramento sem ação criada **não conta** como semana cumprida. A base usada é "Monitoreos con Acciones Creadas", em comparação com os realizados.
- **Ações abertas há mais de 80 dias:** entram as ações em que a pessoa é **responsável** ou **criadora**. Conta como aberta o status Not started, In progress ou Requested to close. **Para as ações, use Año Mes = Selecionar tudo** (com o mês atual a tabela só traz ações que vencem no mês). O link de cada ação é o cadeado da coluna *IAL Link* (vai direto para a ação no Interaction Log).
  - **🔴 Crítica:** aberta há **mais de 90 dias**. Fica em destaque, com fundo vermelho escuro, e é a prioridade máxima.
  - **⚠️ Atenção:** de 81 a 90 dias. Fica em laranja; com 90 dias aparece o aviso "vira crítica amanhã".
  - **Ações da reunião Farol RET 1 não entram** (decisão de 17/12/2026; lista `REUNIOES_IGNORADAS` no `coleta/atualizar.py`).
  - **O painel não mostra o código da ação.** Mostra a **reunião** em que ela está, a descrição, o status e o botão **"Abrir ação no Interaction Log"**. O link vem da coluna "IAL Link" da tabela de ações.
  - **Ações do indicador:** se o indicador "Acciones Abiertas más de 90 días" (tabela por pessoa) mostrar ações que não aparecem na tabela de ações, elas entram como crítica só pelo número, com link para o Power BI. Caso atual: o Edson, com 4.

### 2.3 Guardian
- **Meta:** **2 atos inseguros + 2 reconhecimentos** no mês.
- Relatos acima da meta contam como cumprido, sem bônus.

### 2.4 Aderência geral
- É a média de DTO, Monitoramento e Guardian.
- Um bloco "não encontrado" (n/e) fica fora da média.

---

## 3. Fontes (Power BI – app SAZ)

| Bloco | Relatório e página | Filtros |
|---|---|---|
| DTO (até 17/12/2026) | G&G - DTO - Relatório → **Plant Level** (`reports/7fa258ba-4b1e-4de2-83c4-409dff98b696/e0ab0e7eb15a3acd4653`) | Unidade **Rio de Janeiro** · Departamento & Area **PACKAGING** · Data Programada **mês atual (ex.: 202612)** · botão **Safety Commitment** |
| Monitoramento – visão geral | Monitoreos de Seguridad SAZ → **Visión Unidad** (`reports/e9977fea-252b-4a40-b88f-5fcdc12c3fd1/0b606bebe9b4defbc22e`) | Planta **F. RIO JANEIRO** · Posición **todas** · Año Mes **mês atual (ex.: Dic/26)** · Nome: **Selecionar tudo** |
| Monitoramento – semanas passadas | Monitoreos de Seguridad SAZ → **Detalles por persona** (`.../8b318a6a71cb23059e8b`) | Planta **F. RIO JANEIRO** · Año Mes **mês atual** |
| **Monitoramento – semana ATUAL** | **Interaction Log** → Formulários → **Formulários Unidade** (https://interactionlog.ab-inbev.com/my-forms) | Zona SAZ · Região Brasil · Unidade **PLANT F. RIO JANEIRO** · Data de início/fim = **segunda a domingo da semana atual** · Nome Formulário = Monitoramento Segurança Gerente + Liderança · Usuário = as 17 pessoas · 100 itens por página |
| Ações abertas | Tabela de ações da página Visión Unidad (colunas Nombre Creador, Nombre Responsable, Nombre de la Reunión, Descripción, Estado, **IAL Link**, Días desde que se abrió la acción) | Dias maior que 80; o criador ou o responsável é a pessoa. Conferir também a coluna "Acciones Abiertas más de 90 días" da tabela por pessoa |
| Guardian | Guardian Reporte by Adoption → **página Adoption / Todos** (`reports/7106faa0-cb22-4de0-a8d1-1b659de24281/ReportSection`) | Unidade **F. RIO JANEIRO** · Tipo de usuario **Todos** · Mes/Año **mês atual** |

Link base do app: `https://app.powerbi.com/groups/me/apps/a6b2adcf-d95d-4afc-ba1b-8b62a83232ee/...?ctid=cef04b19-7776-4a94-b89b-375c77a8f936&experience=power-bi`

### Cuidados na extração (erros já encontrados)
- **Compare nomes sem acento, em maiúsculas e trocando qualquer tipo de espaço por espaço comum.** O caso do Carlos Alberto no Guardian quebrava a busca por causa do espaço "invisível".
- **Use Tipo de usuario = Todos no Guardian.** Algumas pessoas não são Supervisor/Coordenador: o Carlos Alberto é Analista e o Laercio é Punta Estrella.
- **Leia as tabelas do Power BI até o fim.** Elas são "virtualizadas": é preciso rolar a tabela inteira para ler todas as linhas.
- **No relatório de Monitoramento, confira o filtro "Seleccione un nombre".** Ele pode vir com nomes pré-selecionados.
- **No Interaction Log, o filtro Usuário vem com 19 pessoas salvas.** Faltava a **Thais Wilhelm Caldas**, que foi adicionada (agora são 20). Ficam a mais: Cauan, Leonardo Gois Lascane e Gabriella, que não são do painel e é só ignorar. Ao clicar numa linha, o formulário abre; é só usar o voltar do navegador.
- **A data de atualização de cada base aparece no topo do relatório.** Exemplo: DTO atualizado em 14/12 12:00, Guardian em 15/12.

---

## 4. Estrutura do painel (`index.html`)

- **Abas:**
  - **Individual:** filtro por nome;
  - **Gerencial:** blocos, listas de pendências e alertas;
  - **Ranking.**
- **Filtros fixos:** Unidade (Cervejaria Rio de Janeiro), Área (Packaging), Mês e Pilar (Safety Commitment).
- **Dados:** ficam no bloco `const DADOS = [...]`, um objeto por pessoa, com estes campos:
  - `owd`: previstos, executado, saídas e ações IAL;
  - `dtos[]`: data, documento, nome do documento, KPI, status, nota e ações;
  - `mon`: monitoramentos feitos (datas), quantos tiveram ação e o total de ações;
  - `guardian`: atos e reconhecimentos, ou `null` quando não encontrado;
  - `acoes80[]`: ações abertas há mais de 80 dias.
- **Parâmetros no topo do script:**
  - `HOJE`: data de referência;
  - `PRAZOS`: prazos do DTO 1 e do DTO 2;
  - `LIMITE_DIAS_ACAO`: 80;
  - `META_GUARDIAN`: atos e reconhecimentos;
  - `SEMANAS`: semanas do mês.

---

## 5. Histórico

| Data | O que mudou |
|---|---|
| 15/12/2026 | Primeira versão (5 pessoas): DTO, Monitoramento e Guardian |
| 15/12/2026 | Ampliado para 18 pessoas; Guardian trocado para a base Adoption; botões de WhatsApp |
| 15/12/2026 | Publicado no GitHub Pages |
| 16/12/2026 | Novo visual: aba Ranking, Gerencial por blocos, DTO até 10/20, sem Renan, sem WhatsApp |
| 16/12/2026 | Guardian corrigido: Carlos Alberto 3/3 (Analista, espaço invisível no nome) e João Rafael 6/2 |
| 16/12/2026 | **Packaging todo (43 pessoas)** com filtro de Área (ENG Pack, Retornáveis RET 1/RET 2, OWC, Refri). Guardian, monitoramento e ações atualizados em 16/12 |
| 16/12/2026 | **Lista revisada (47 pessoas):** entram 5 de Refri (Claudio Jose, Fabiano, Higor, Leandro Ferraz, Marcelo Lazari); Renan de Oliveira vai para ENG. PACK; sai Jonathan Gomes Ferreira de Andrade |
| 16/12/2026 | **Ações > 80 dias com link direto do Interaction Log (cadeado/IAL Link):** a busca agora usa *Año Mes = todos* na tabela de ações do Visión Unidad (com Dic/26 só apareciam ações com vencimento em dezembro). Saiu o bloco "Ver no Power BI"; 43 ações listadas, cada uma com seu link |
| 16/12/2026 | **Botão "📲 Gerar WhatsApp"** na aba Ranking: monta a mensagem com o ranking do critério escolhido (Geral, DTO, Monitoramento ou Guardian), respeitando o filtro de Área/subárea, só com posição, nome e %. Dá para editar, copiar ou abrir direto no WhatsApp |
| 16/12/2026 | **Atualização automática preparada:** dados e scripts na pasta `coleta/` (`atualizar.py` monta o painel; `ROTEIRO.md` explica a coleta). DTO segunda e quinta; o resto todo dia. Ações com fechamento solicitado contam como abertas |
| 16/12/2026 | Monitoramento da semana atual passa a vir do Interaction Log (Formulários Unidade); semana 14–20/12: Alessandro e Edson feitos em 16/12 |
| 17/12/2026 | **DTO passa a vir do Acadia no painel oficial** (menos atraso que o Power BI). Alertas no Individual e no Gerencial; roteiro em `coleta/ROTEIRO.md` (seção 3); conversão em `coleta/acadia_para_dto.py`. Página de teste removida |
| 17/12/2026 | **🧪 Teste DTO pelo Acadia** (`teste-acadia.html`): DTO lido do relatório de avaliações do Acadia (API `/api/v1/reports/actions/evaluations`, filtro data limite 01/10–31/12, avaliador = nome + sobrenome). Conta só avaliação concluída com **data limite no mês**. Alertas: feito no mês com data limite de outro mês (não conta) e DTO não finalizado. Sem filtro de KPI. Dados em `coleta/acadia_raw.txt` e `coleta/dto_acadia.json`; gerar com `OUT=teste-acadia.html DTO_FILE=dto_acadia.json TESTE='...' python3 coleta/atualizar.py`. Para voltar: o painel oficial (`index.html`) não foi alterado; versão anterior = commit `5a9082e` |
| 17/12/2026 | **Gerencial – bloco "⏰ Ações atrasadas"**: totais (críticas, atenção, pessoas, mais antiga), barra por tempo (>180, 121–180, 91–120, 81–90 dias), "Quem mais deve" (top 5) e "Por reunião" (top 5). A lista abre em 3 visões: por pessoa, por reunião e por tempo, cada ação com link do Interaction Log |
| 17/12/2026 | Regra nova: ações da reunião **Farol RET 1** deixam de entrar no painel a partir da próxima atualização |
| 21/12/2026 | **Segunda-feira vale a S-1 no ranking de monitoramento**; `MON_ACAO_ATE` evita marcar como "sem ação" o que o Power BI ainda não confirmou; semanas passadas de dezembro conferidas pelo Interaction Log |
| 16/12/2026 | Ações: crítica com mais de 90 dias em destaque, atenção de 81 a 90 dias, sem código, com reunião e link do Interaction Log; dias atualizados em 16/12 |

---

## 6. Regras de atualização

Ver `coleta/ROTEIRO.md`.


_(a definir)_

- Frequência:
- Quem atualiza:
- Passo a passo:
