"""Monta o painel (index.html) a partir dos arquivos desta pasta.

Uso:  python3 coleta/atualizar.py "2026-12-17 06:40"      (data/hora da coleta, horário de Brasília)

Entradas (todas nesta pasta):
  pessoas.json    [{nome (MAIÚSCULO sem acento), nomeExibicao, subarea, cargo}]  – lista oficial (47 pessoas)
  dto.json        {NOME: {owd: {previstos, executado, saidas, acoesIAL} | null, dtos: [{data, doc, nomeDoc, kpi, status, nota, acoes}]}}
  mon_pbi.json    [[NOME, "dd/mm/aaaa"], ...]   monitoramentos feitos (Power BI · Detalles por persona, mês atual)
  semana_il.json  {NOME: "aaaa-mm-dd"}          monitoramento da semana ATUAL (Interaction Log · Formulários Unidade)
  mon_pessoa.json [{n, esp, real, comAc, tot, a90}]  (Power BI · Visión Unidad, tabela de pessoas, mês atual)
  acoes.json      [{id, criador, resp, criacao, venc, reuniao, desc, status, dias, link}]  ações abertas > 80 dias
  guardian.json   {NOME: {atos, recon, tipo}}   (Guardian Reporte by Adoption, mês atual, Tipo de usuario = Todos)
"""
import calendar, datetime as dt, json, os, re, sys, unicodedata

C = os.path.dirname(os.path.abspath(__file__))
IDX_TEMPLATE = os.path.join(C, '..', 'index.html')
IDX = os.path.join(C, '..', os.environ.get('OUT', 'index.html'))
TESTE = os.environ.get('TESTE', '')
J = lambda f: json.load(open(os.path.join(C, f), encoding='utf-8'))

def nz(x):
    return unicodedata.normalize('NFD', re.sub(r'\s+', ' ', x).strip().upper()).encode('ascii', 'ignore').decode()

def iso(d):
    dd, mm, aa = d.split('/'); return f"{aa}-{mm}-{dd}"

agora = dt.datetime.strptime(sys.argv[1], '%Y-%m-%d %H:%M') if len(sys.argv) > 1 else dt.datetime.now()
ano, mes = agora.year, agora.month
MES_PT = ['Jan','Fev','Mar','Abr','Mai','Jun','Jul','Ago','Set','Out','Nov','Dez'][mes-1]
MES_ES = ['Ene','Feb','Mar','Abr','May','Jun','Jul','Ago','Sep','Oct','Nov','Dic'][mes-1]
mes_iso = f"{ano}-{mes:02d}"

# Semanas do mês (segunda a domingo, cortadas no início/fim do mês), como no Power BI
ult = calendar.monthrange(ano, mes)[1]
semanas, ini = [], dt.date(ano, mes, 1)
while ini.month == mes:
    fim = min(ini + dt.timedelta(days=6 - ini.weekday()), dt.date(ano, mes, ult))
    semanas.append((len(semanas) + 1, ini.isoformat(), fim.isoformat()))
    ini = fim + dt.timedelta(days=1)

pessoas = J('pessoas.json'); dto = J(os.environ.get('DTO_FILE', 'dto.json')); mon_pbi = J('mon_pbi.json'); semana = J('semana_il.json')
mon_pessoa = {x['n']: x for x in J('mon_pessoa.json')}; acoes = J('acoes.json'); guardian = J('guardian.json')

feitos = {}
for n, d in mon_pbi:
    if iso(d).startswith(mes_iso): feitos.setdefault(nz(n), set()).add(iso(d))
for n, d in semana.items():
    if d.startswith(mes_iso): feitos.setdefault(nz(n), set()).add(d)

ST = {'Not started': 'Não iniciada', 'In progress': 'Em andamento', 'Requested to close': 'Fechamento solicitado'}
PARTS = {'de', 'da', 'dos', 'das', 'do', 'e'}
bonito = lambda n: ' '.join(w.lower() if w.lower() in PARTS else w.capitalize() for w in n.split())

# Reuniões cujas ações NÃO entram no painel (decisão do Leonardo em 17/12/2026)
REUNIOES_IGNORADAS = {'FAROL RET 1'}

def acoes_de(n):
    L = []
    for a in acoes:
        if nz(a['reuniao']) in REUNIOES_IGNORADAS: continue
        ic, ir = nz(a['criador']) == n, nz(a['resp']) == n
        if not (ic or ir) or a['dias'] <= 80: continue
        papel = 'Criador e responsável' if ic and ir else ('Criador' if ic else 'Responsável')
        outro = '—' if ic and ir else (bonito(a['resp']) + ' (responsável)' if ic else bonito(a['criador']) + ' (criou)')
        L.append(dict(papel=papel, outro=outro, criacao=a['criacao'], venc=a['venc'], dias=a['dias'],
                      status=ST.get(a['status'], a['status']), desc=a['desc'], reuniao=a['reuniao'], link=a['link']))
    return sorted(L, key=lambda a: -a['dias'])

out = []
for p in pessoas:
    N = p['nome']; t = dto.get(N) or {'owd': None, 'dtos': []}
    mp = mon_pessoa.get(N, {}); g = guardian.get(N)
    out.append(dict(nome=p['nomeExibicao'], cargo=p['cargo'], unidade='Cervejaria Rio de Janeiro', area='Packaging',
                    mes=mes_iso, owd=t['owd'], dtos=t['dtos'],
                    subarea=p['subarea'],
                    mon=dict(feitos=sorted(feitos.get(N, [])), comAcoes=mp.get('comAc', 0) or 0, totalAcoes=mp.get('tot'),
                             rotina='Monitoramento Segurança Liderança'),
                    guardian={'atos': g['atos'], 'recon': g['recon']} if g else None,
                    acoes80=acoes_de(N), acoes90Ind=0))
    if t.get('alertas'): out[-1]['dtoAlertas'] = t['alertas']
out.sort(key=lambda d: d['nome'])

s = open(IDX_TEMPLATE, encoding='utf-8').read()
def sub(pat, rep, flags=0):
    global s
    s2, k = re.subn(pat, rep, s, count=1, flags=flags)
    assert k == 1, 'não achei: ' + pat
    s = s2
m = re.search(r"const DADOS = (\[.*?\n\]);\n", s, re.S)
s = s[:m.start(1)] + json.dumps(out, ensure_ascii=False, indent=1) + s[m.end(1):]
hm = agora.strftime('%d/%m/%Y %H:%M')
sub(r"const HOJE = new Date\([^)]*\);", f"const HOJE = new Date({ano},{mes-1},{agora.day});")
sub(r"const ATUALIZADO = '[^']*';", f"const ATUALIZADO = '{hm}';")
sub(r"const TESTE = '[^']*';", "const TESTE = '" + TESTE.replace("'", "\\'") + "';")
sub(r"const FONTE_SEMANA = '[^']*';", f"const FONTE_SEMANA = 'Interaction Log · {agora.strftime('%d/%m %H:%M')}';")
sub(r"const SEMANAS = \[.*?\n\];", "const SEMANAS = [\n" + ''.join(
    f'  {{n:{n}, ini:"{i}", fim:"{f}"}},\n' for n, i, f in semanas) + "];", re.S)
sub(r'<select id="fMes" onchange="render\(\)">.*?</select>',
    f'<select id="fMes" onchange="render()"><option value="{mes_iso}">{MES_PT}/{ano}</option></select>')
sub(r"Packaging · \d{6} · Safety Commitment", f"Packaging · {ano}{mes:02d} · Safety Commitment")
sub(r"F\. Rio Janeiro · [A-Z][a-z]{2}/\d{2}\)", f"F. Rio Janeiro · {MES_ES}/{str(ano)[2:]})")
sub(r"Adoption · F\. Rio Janeiro · \d{2}/\d{2}", f"Adoption · F. Rio Janeiro · {mes:02d}/{str(ano)[2:]}")
open(IDX, 'w', encoding='utf-8').write(s)

print(f"{len(out)} pessoas · atualizado {hm} · semanas {[(n, i[8:], f[8:]) for n, i, f in semanas]}")
for d in out:
    print(f"{d['subarea']:9} {d['nome'][:34]:34} DTO={'n/e' if d['owd'] is None else len(d['dtos'])} "
          f"mon={len(d['mon']['feitos'])}/{d['mon']['comAcoes']} G={d['guardian'] and (d['guardian']['atos'], d['guardian']['recon'])} a80={len(d['acoes80'])}")
