# Roteiro da atualização automática do painel

Este roteiro é seguido pela tarefa agendada no Claude. Todo o resto do painel (regras, telas, histórico) está no `README.md`.

## Como a atualização começa

Não tem horário fixo: o notebook pode estar desligado. A pasta `aviso_windows/` instala no Windows uma pergunta que aparece **1 vez por dia, ao entrar ou desbloquear o notebook**: *"Quer atualizar o painel agora?"*. Se o Leonardo responder **Sim**, o app do Claude abre e ele dispara a tarefa agendada **"Atualizar painel de compromissos de segurança"** (botão *Executar agora*, ou pedindo no chat). A tarefa fica sem agendamento automático.

## Quando atualizar cada coisa

| Dado | Arquivo | Quando |
|---|---|---|
| DTO | `acadia_raw.txt` → `dto_acadia.json` (Acadia) | todo dia |
| Monitoramento da semana atual | `semana_il.json` | todo dia |
| Monitoramento das semanas passadas | `mon_pbi.json` e `mon_pessoa.json` | **segunda** (o Power BI só atualiza no começo da semana) e no 1º dia útil do mês |
| Ações abertas há mais de 80 dias | `acoes.json` | todo dia |
| Guardian | `guardian.json` | todo dia |

**Virada de mês:** no primeiro dia útil do mês, atualizar **tudo**, inclusive DTO, monitoramento e `mon_pessoa.json`, já filtrando o mês novo.

Ações com status *Requested to close* (fechamento solicitado) **contam como abertas** (decisão do Leonardo em 16/12/2026).

Ações da reunião **Farol RET 1** **não entram** no painel (decisão do Leonardo em 17/12/2026). Pode continuar gravando tudo no `acoes.json`: o `atualizar.py` ignora essa reunião (lista `REUNIOES_IGNORADAS`).

## Pessoas

A lista oficial fica em `pessoas.json`: 47 pessoas, com a área de cada uma (ENG. PACK, RET 1, RET 2, OWC, REFRI). Para mudar alguém de área ou incluir/remover pessoas, altere só esse arquivo.

Nos arquivos de dados, os nomes ficam em **MAIÚSCULO e sem acento**. Normalize sempre assim, porque alguns nomes no Guardian usam espaços "invisíveis" (caractere 160):

```js
const N = s => s.replace(/\s+/g,' ').trim().toUpperCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
```

## Navegador

- Usar o **navegador do Claude no computador do Leonardo** (built-in browser). Ele já fica logado no Power BI e no Interaction Log.
- **Se aparecer tela de login**, não digitar senha: parar a atualização e avisar o Leonardo para entrar de novo. Não publicar nada parcial.
- Nunca clicar em botões que alterem dados no Interaction Log (criar, editar, fechar ação, enviar formulário). Só leitura.

### Tabelas do Power BI são virtualizadas

As tabelas só mostram as linhas visíveis. Para ler a tabela inteira, role o `.mid-viewport` em passos e dispare o evento de scroll. Faça 2 passadas e junte os resultados, porque uma passada sozinha perde linhas.

```js
// v = o visual da tabela; chave(t, c) devolve [id, objeto] ou null; parar(t) opcional
async function varrer(v, chave, maxIt = 900, parar) {
  const mv = v.querySelector('.mid-viewport'), M = new Map();
  for (let p = 0; p < 2; p++) {
    mv.scrollTop = 0; mv.dispatchEvent(new Event('scroll')); await new Promise(r => setTimeout(r, 900));
    let parado = 0, fim = false;
    for (let i = 0; i < maxIt && !fim; i++) {
      v.querySelectorAll('[role=row]').forEach(r => {
        const c = [...r.querySelectorAll('[role=gridcell],[role=rowheader]')];
        const t = c.map(x => x.innerText.replace(/\s+/g, ' ').trim());
        if (parar && parar(t)) fim = true;
        const k = chave(t, c); if (k) M.set(k[0], k[1]);
      });
      const b = mv.scrollTop; mv.scrollTop += mv.clientHeight * 0.5; mv.dispatchEvent(new Event('scroll'));
      await new Promise(r => setTimeout(r, 700));
      if (mv.scrollTop === b) { if (++parado > 3) break; } else parado = 0;
    }
  }
  return [...M.values()];
}
const tabelas = () => [...document.querySelectorAll('visual-container, .visual-container')].filter(v => v.querySelector('.mid-viewport'));
```

Varreduras longas passam do limite de 45 s da ferramenta de JavaScript. Rode em segundo plano (`window.__R = null; (async()=>{ ... window.__R = resultado })()`) e consulte `window.__R` em chamadas seguintes.

**Filtros (segmentações):** abrir o dropdown, digitar na busca do filtro e clicar no item. Ctrl+clique seleciona vários. Se o filtro voltar para HUARI/Sep/26 (padrão do relatório), refaça os filtros. No fim, deixe os relatórios com **F. RIO JANEIRO e o mês atual**, porque o Power BI guarda os filtros do Leonardo.

## 1. Interaction Log – monitoramento da semana atual (todo dia)

- Endereço: https://interactionlog.ab-inbev.com/my-forms → aba **Formulários** → **Formulários da Unidade**.
- O filtro "Usuário" já está salvo com as 47 pessoas (49 selecionados). Confira se continua assim.
- Para cada formulário de **Monitoramento de Segurança Liderança** feito entre a segunda-feira da semana atual e hoje, registre o nome de quem fez e a data.
- Gravar em `semana_il.json`: `{"NOME": "aaaa-mm-dd"}`, uma entrada por pessoa (a data mais recente da semana).

## 2. Power BI – Monitoreos de Seguridad SAZ

Relatório: https://app.powerbi.com/groups/me/apps/a6b2adcf-d95d-4afc-ba1b-8b62a83232ee/reports/e9977fea-252b-4a40-b88f-5fcdc12c3fd1/0b606bebe9b4defbc22e?ctid=cef04b19-7776-4a94-b89b-375c77a8f936&experience=power-bi

### 2a. Ações abertas há mais de 80 dias (todo dia) → `acoes.json`

- Página **Visión Unidad**, filtros: Planta **F. RIO JANEIRO**, Posición **Todos**, **Año Mes = Selecionar tudo**. Com o mês atual a tabela só traz ações que vencem no mês e perde as antigas.
- Tabela de ações (a de baixo), ordenada por "Días desde que se abrió la acción", do maior para o menor. Colunas: t[1] código, t[4] criador, t[5] responsável, t[6] criação, t[7] vencimento, t[10] reunião, t[12] descrição, t[13] status, t[16] dias. O link é o cadeado da coluna *IAL Link*: `c[14].querySelector('a').href`.
- Pare quando passar de ~40 linhas com 80 dias ou menos.
- Guarde só as ações com **dias > 80**, status **Not started, In progress ou Requested to close**, em que o criador **ou** o responsável está em `pessoas.json`.
- Tire as hashtags do começo da descrição (`#MonitoramentoSegLiderança`, `#MonitoramentoSegGerente` etc.).
- Formato: `{"id","criador","resp","criacao","venc","reuniao","desc","status","dias","link"}`.

### 2b. Pessoas (segunda e 1º dia útil do mês) → `mon_pessoa.json`

- Mesma página, **Año Mes = mês atual** (ex.: Ene/27).
- Tabela de pessoas (a de cima): t[4] nome, t[7] esperados, t[8] realizados, t[11] monitoramentos com ação, t[12] total de ações criadas, t[18] ações abertas há mais de 90 dias.
- Formato: `[{"n":"NOME","esp":"2","real":"2","comAc":2,"tot":3,"a90":0}]`, só para as pessoas de `pessoas.json`.
- Depois de atualizar, ajuste `const MON_ACAO_ATE` no `index.html` para o último domingo coberto pelo Power BI.
- Dica: com Año Mes = Todos, a tabela de pessoas tem a coluna Mes Año; dá para filtrar as linhas `Dic/26` sem mexer no filtro (mas a varredura é lenta, ~5 min).

### 2c. Detalles por persona (segunda e 1º dia útil do mês) → `mon_pbi.json`

- Página **Detalles por persona**: https://app.powerbi.com/groups/me/apps/a6b2adcf-d95d-4afc-ba1b-8b62a83232ee/reports/e9977fea-252b-4a40-b88f-5fcdc12c3fd1/8b318a6a71cb23059e8b?ctid=cef04b19-7776-4a94-b89b-375c77a8f936&experience=power-bi
- Filtros: Planta **F. RIO JANEIRO**, Año Mes **mês atual**. Lista dos monitoramentos com status **Done**.
- Formato: `[["NOME","dd/mm/aaaa"], ...]`, só para as pessoas de `pessoas.json`.
- Alternativa (validada em 16/12 e 21/12): Interaction Log, Formulários Unidade, do dia 1 até o domingo anterior, 100 por página. Na página Detalles por persona, o filtro Planta às vezes volta para LA PAZ e a busca não funciona.

## 3. DTO – Acadia (todo dia) → `acadia_raw.txt` → `dto_acadia.json`

Desde 17/12/2026 a base de DTO é o **Acadia** (atualiza na hora; o Power BI só 2x por semana). **Não entrar mais no relatório de DTO do Power BI** (decisão do Leonardo em 17/12/2026). O `dto.json` do Power BI fica guardado só como histórico.

- Entrar em https://ab-inbev.acadia.sysalli.com/report/evaluations pelo navegador do Claude (login da empresa, SSO). Se aparecer **"Você já está conectado em outro local"**, **clicar em Continuar sempre** (derruba a outra sessão; autorizado pelo Leonardo em 17/12/2026).
- Ler pela API do próprio relatório (só leitura), na página do Acadia:
  `GET /api/v1/reports/actions/evaluations?page=N&pagesize=100&filter=status-eql:active,locked+duedate-gte:AAAAMM01000000000+duedate-lte:AAAAMMDD235959999+<filtro>&fields=documentnumber,documentname,templatename,evaluationtype,evaluator_firstname,evaluator_lastname,evaluator_username,executor_firstname,executor_lastname,distributiondate,duedate,completiondate,evaluationstatus,score,url`
  - **Data limite (duedate): de 2 meses para trás até 2 meses para frente** (ex.: dezembro/26 → 01/10/2026 a 28/02/2027). Assim aparece quem fez no mês um DTO com data limite futura (alerta, não conta).
  - **Os filtros são unidos por `%2B`** (o `+` codificado). Com `+` puro o Acadia ignora tudo depois do primeiro filtro e traz a empresa toda (22/12/2026). Conferir `criteria.filter` e `criteria.total` na resposta.
  - `<filtro>`: hoje é `evaluator_lastname-eql:SOBRENOME` (um por pessoa, testando as divisões nome/sobrenome e conferindo o primeiro nome). Dica do Leonardo: dá para filtrar pela **localização Rio de Janeiro** (uuid C227F8D5-185A-4A7B-935669C6229718A0). Na API, `location-eql`, `documentlocation-eql`, `location_id-eql` e `evaluator_location-eql` são ignorados (17/12): descobrir o nome do filtro aplicando-o na tela e olhando a requisição.
  - Sem filtro, o relatório traz a empresa toda (~140 mil linhas): **nunca rodar sem filtro de pessoa/local**.
- Gravar em `acadia_raw.txt` só as linhas relevantes para o mês (data limite no mês, concluída no mês, ou não finalizada com data limite até o fim do mês), datas como AAAAMMDD, no formato descrito no cabeçalho do arquivo (idx da pessoa em `pessoas.json`).
- Rodar `python3 coleta/acadia_para_dto.py AAAA-MM` → gera `dto_acadia.json`.
- **KPI:** para cada avaliação relevante, ler `GET /api/v1/evaluations/<id>` (id = final da coluna url) e pegar o metadado `f2ba2dce0328465674c26a76d33915f0` (títulos em `_embedded.metadata`). **Safety Commitment = "TRI + cTRI" ou "SIF (Severe Incident / Fatality)"** (conferido contra o Power BI em 17/12/2026). Gravar na última coluna do `acadia_raw.txt`.
- **Regras:** conta só avaliação concluída (passed/failed) com **data limite no mês** e **KPI Safety Commitment**. Alertas: 🚫 data limite no mês mas KPI não é de segurança (não conta); ⚠️ feito no mês com data limite de outro mês (não conta); ⏳ não finalizada (incomplete, **todas**, qualquer KPI ou sem KPI — o KPI costuma ser preenchido só durante a avaliação). **Alertas só com data limite no mês vigente ou depois**: data limite anterior ao mês não aparece.

## 4. Guardian (todo dia) → `guardian.json`

- **Guardian Reporte by Adoption**: https://app.powerbi.com/groups/me/apps/a6b2adcf-d95d-4afc-ba1b-8b62a83232ee/reports/7106faa0-cb22-4de0-a8d1-1b659de24281/ReportSection?ctid=cef04b19-7776-4a94-b89b-375c77a8f936&experience=power-bi
- Filtros: F. RIO JANEIRO, mês atual, **Tipo de usuario = Todos**. Várias pessoas não são do tipo Supervisor (Analista, Punta Estrella, Operación etc.).
- Tabela por usuário (a última tabela da página), em ordem alfabética: t[0] nome, t[1] tipo, t[2] atos inseguros, t[5] reconhecimentos.
- Formato: `{"NOME": {"atos":3,"recon":2,"tipo":"Supervisor/Coordinador Área"}}`. Quem não aparece fica de fora, e o painel mostra "n/e". Hoje não aparece: Renato Mangia (Pamella e Robert Leonardo passaram a aparecer em 26/12/2026).
- A tabela tem ~2.400 linhas: confira se a varredura chegou ao fim (última letra do alfabeto).

## 5. Montar, conferir e publicar

1. `python3 coleta/atualizar.py "aaaa-mm-dd hh:mm"`, com a data e hora da coleta (Brasília).
2. Conferir a saída: 47 pessoas, e nenhum dado que caiu do nada para zero (por exemplo, Guardian de todo mundo zerado indica que a coleta falhou). Se algo parecer errado, **não publicar** e avisar.
3. Commit e push em `main` do repositório `Leeogois/compromisso-seguranca`, com a mensagem "Atualização automática dd/mm/aaaa hh:mm".
4. **Não enviar o HTML pela conversa do Claude nem copiar para o Downloads** (29/12/2026): o app tenta abrir a prévia em claude.ai e a rede da empresa gera um alerta. O Leonardo usa só o link do site.
5. Mandar um resumo curto: o que foi atualizado, o que não foi e por quê.
