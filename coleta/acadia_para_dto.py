"""Converte coleta/acadia_raw.txt (coleta do Acadia) em coleta/dto_acadia.json, que o atualizar.py usa como base de DTO.

Regras (decisão do Leonardo em 17/12/2026):
- Conta para o compromisso: avaliação CONCLUÍDA (passed/failed), com DATA LIMITE no mês atual e KPI Safety Commitment
  (TRI + cTRI ou SIF). O KPI é o metadado f2ba2dce0328465674c26a76d33915f0 da avaliação (GET /api/v1/evaluations/<id>).
- Alerta "kpi": concluída com data limite no mês, mas o KPI não é de segurança -> não conta.
- Alerta "fora": concluída no mês atual (KPI de segurança), mas com data limite de outro mês -> não conta.
- Alerta "nf": avaliação não finalizada (incomplete), KPI de segurança ou ainda sem KPI, data limite nos últimos 3 meses.

Uso:  python3 coleta/acadia_para_dto.py 2026-12
"""
import json, os, sys

C = os.path.dirname(os.path.abspath(__file__))
mes = sys.argv[1] if len(sys.argv) > 1 else '2026-12'
ano, mm = mes.split('-')
P = json.load(open(os.path.join(C, 'pessoas.json'), encoding='utf-8'))
R = [l.rstrip('\n').split('|') for l in open(os.path.join(C, 'acadia_raw.txt'), encoding='utf-8') if l[:1].isdigit()]

iso = lambda m: f"{ano}-{m[:2]}-{m[2:]}" if m else ''
docf = lambda d: d if '-' in d else 'CRJ-' + d
ST = {'p': 'passed', 'f': 'failed', 'i': 'incomplete'}

out = {}
for i, p in enumerate(P):
    L = [r for r in R if int(r[0]) == i]
    seg = lambda r: r[10] == 'Safety Commitment'
    conta = sorted([r for r in L if r[5].startswith(mm) and r[7] in 'pf' and seg(r)], key=lambda r: r[6])
    dtos = [dict(data=iso(r[6]), limite=iso(r[5]), doc=docf(r[1]), nomeDoc=r[2].strip(), kpi=r[10], status=ST[r[7]],
                 nota=float(r[8] or 0), acoes=0, exec=r[4].title(), link=r[9]) for r in conta]
    al = []
    for r in L:
        if r[7] in 'pf' and r[5].startswith(mm) and not seg(r):
            t = 'kpi'
        elif r[7] in 'pf' and r[6].startswith(mm) and not r[5].startswith(mm) and seg(r):
            t = 'fora'
        elif r[7] == 'i' and r[10] in ('', 'Safety Commitment'):
            t = 'nf'
        else:
            continue
        al.append(dict(tipo=t, doc=docf(r[1]), nome=r[2].strip(), due=iso(r[5]), comp=iso(r[6]), status=ST[r[7]],
                       nota=r[8], exec=r[4].title(), link=r[9], kpi=r[10]))
    al.sort(key=lambda a: (a['tipo'], a['due']))
    out[p['nome']] = dict(owd=dict(previstos=2, executado=len(conta), saidas=sum(1 for r in conta if r[7] == 'f'), acoesIAL=0),
                          dtos=dtos, alertas=al)

json.dump(out, open(os.path.join(C, 'dto_acadia.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f"{len(out)} pessoas · {sum(len(v['dtos']) for v in out.values())} DTOs válidos · "
      f"{sum(1 for v in out.values() for a in v['alertas'] if a['tipo']=='kpi')} KPI não é segurança · "
      f"{sum(1 for v in out.values() for a in v['alertas'] if a['tipo']=='fora')} fora do mês · "
      f"{sum(1 for v in out.values() for a in v['alertas'] if a['tipo']=='nf')} não finalizados")
