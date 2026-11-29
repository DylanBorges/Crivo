#!/usr/bin/env python3
"""Validate a local audit and render an offline HTML report. No network or scanners."""
import argparse, collections, html, json, pathlib, sys
ROOT=pathlib.Path(__file__).resolve().parents[1]
STATUS=('pass','fail','not_tested','blocked','not_applicable')
SEVERITY=('critical','high','medium','low','informational')

def require(condition,message):
    if not condition: raise ValueError(message)

def nonempty(x): return isinstance(x,str) and bool(x.strip())

def evaluate(doc,catalog):
    require(isinstance(doc,dict),'Report must be an object')
    require(nonempty(doc.get('project')),'Missing project')
    require(type(doc.get('demo',False)) is bool,'demo must be boolean')
    scope=doc.get('scope',{})
    require(isinstance(scope,dict) and all(nonempty(scope.get(k)) for k in ('commit','environment','authorization')),'Missing scope metadata')
    require(isinstance(scope.get('limitations'),list) and all(nonempty(v) for v in scope['limitations']),'Invalid scope limitations')
    baseline={c['id']:c for c in catalog}; seen={}
    require(isinstance(doc.get('tests'),list),'Missing tests list')
    for raw in doc['tests']:
        require(isinstance(raw,dict) and nonempty(raw.get('id')),'Missing test ID')
        tid=raw['id']; require(tid not in seen,f'Duplicate test {tid}')
        t={**raw,**baseline.get(tid,{})}
        require(all(nonempty(t.get(k)) for k in ('title','category')),f'{tid}: missing title/category')
        require(all(type(t.get(k)) is bool for k in ('mandatory','runtime_required')),f'{tid}: missing boolean flags')
        s=t.get('status'); require(s in STATUS,f'{tid}: invalid status')
        require(t.get('method') in ('static','runtime','hybrid','other'),f'{tid}: invalid method')
        if s in ('pass','fail'): require(nonempty(t.get('evidence')),f'{tid}: evidence required')
        else: require(nonempty(t.get('reason')),f'{tid}: reason required')
        if s=='pass' and t['runtime_required']: require(t['method'] in ('runtime','hybrid'),f'{tid}: runtime evidence required')
        seen[tid]=t
    require(not (baseline.keys()-seen.keys()),'Missing baseline IDs: '+', '.join(sorted(baseline.keys()-seen.keys())))
    require(isinstance(doc.get('findings'),list),'Missing findings list')
    fids=set(); linked=set(); findings=doc['findings']
    for f in findings:
        require(isinstance(f,dict) and all(nonempty(f.get(k)) for k in ('id','title','evidence','impact','remediation','retest')),'Incomplete finding')
        require(f['id'] not in fids,'Duplicate finding ID'); fids.add(f['id'])
        require(f.get('severity') in SEVERITY,'Invalid severity')
        ids=f.get('test_ids'); require(isinstance(ids,list) and bool(ids) and all(isinstance(i,str) and i in seen and seen[i]['status']=='fail' for i in ids),'Finding must link to failed tests')
        linked.update(ids)
    require(all(t['id'] in linked for t in seen.values() if t['status']=='fail'),'Every failed test needs a finding')
    tests=list(seen.values()); counts=collections.Counter(t['status'] for t in tests)
    app=len(tests)-counts['not_applicable']; executed=counts['pass']+counts['fail']
    severity=collections.Counter(f['severity'] for f in findings)
    blockers=[t['id'] for t in tests if t['mandatory'] and t['status']=='fail']
    blockers += [f['id'] for f in findings if f['severity'] in ('critical','high')]
    gate='NO-GO' if blockers else ('INCOMPLETE' if not app or executed!=app else 'GO')
    pct=lambda a,b: round(100*a/b) if b else None
    return dict(tests=tests,counts=counts,severity=severity,app=app,executed=executed,coverage=pct(executed,app),pass_rate=pct(counts['pass'],executed),readiness=pct(counts['pass'],app),gate=gate,blockers=blockers)

def esc(x): return html.escape(str(x),quote=True)
def percent(x):return 'N/A' if x is None else f'{x}%'
LABEL={'pass':'Passed','fail':'Failed','not_tested':'Not tested','blocked':'Blocked','not_applicable':'N/A'}
CSS='''*{box-sizing:border-box}body{margin:0;background:#0b1220;color:#e8eef7;font:15px/1.55 system-ui,sans-serif}main{max-width:1200px;margin:auto;padding:36px 24px 64px}header{display:flex;justify-content:space-between;gap:24px;align-items:center;flex-wrap:wrap;border-bottom:1px solid #26354a;padding-bottom:24px}h1{font-size:clamp(32px,5vw,54px);line-height:1.1;margin:8px 0}h2{font-size:21px;margin:30px 0 12px}h3{margin:0 0 8px}p{margin:8px 0}.muted,small{color:#a6b5cb}.eyebrow{letter-spacing:.16em;text-transform:uppercase;font-size:12px;color:#83b9fc;font-weight:700}.gate{font-size:26px;font-weight:800;border:1px solid currentColor;border-radius:12px;padding:10px 22px}.NO-GO,.critical,.fail{color:#ff8191}.GO,.pass{color:#6ee7b7}.INCOMPLETE,.high,.blocked{color:#ffc178}.medium{color:#f3d36b}.low{color:#8bbcff}.informational,.not_tested,.not_applicable{color:#a6b5cb}.panel,.metric,article{background:#131f31;border:1px solid #26354a;border-radius:14px;padding:20px}.metrics{display:grid;grid-template-columns:repeat(auto-fit,minmax(165px,1fr));gap:12px;margin-top:24px}.number{font-size:38px;font-weight:800;line-height:1.3;font-variant-numeric:tabular-nums}.split{display:grid;grid-template-columns:1.4fr 1fr;gap:14px}.bar{height:9px;background:#28374c;border-radius:10px;overflow:hidden;display:flex;margin:7px 0 13px}.bar span{display:block;height:100%}.bar .pass{background:#56d6aa}.bar .fail{background:#fa7183}.bar .blocked{background:#f7b56b}.bar .not_tested{background:#64748b}.bar .critical{background:#fa7183}.bar .high{background:#f7b56b}.bar .medium{background:#e9c451}.bar .low{background:#70a5ed}.bar .informational{background:#64748b}.line{display:flex;justify-content:space-between;gap:10px;font-size:13px}.legend{display:flex;gap:16px;flex-wrap:wrap;font-size:13px}.legend span:before{content:"● ";font-size:13px}.finding{margin:12px 0;overflow-wrap:anywhere}.chip{font-weight:700;text-transform:uppercase;font-size:12px;letter-spacing:.05em}.demo{border:1px solid #f7b56b;color:#ffc178;padding:12px;border-radius:8px;margin:16px 0}details{margin:10px 0}summary{cursor:pointer;font-weight:700;padding:8px 0}.scroll{overflow:auto}table{border-collapse:collapse;width:100%;font-size:13px}th,td{padding:10px;text-align:left;border-bottom:1px solid #26354a;vertical-align:top}td{overflow-wrap:anywhere}th{color:#a6b5cb}footer{margin-top:32px;color:#a6b5cb;font-size:12px} @media(max-width:720px){.split{grid-template-columns:1fr}main{padding:20px 14px}.metric,.panel,article{padding:14px}} @media print{body{background:white;color:#111}.panel,.metric,article{background:white;border-color:#ccc}.muted,small,footer,th{color:#444}details{display:block}}'''

def render(doc,r):
    c=r['counts']; sc=doc['scope']; groups=collections.defaultdict(list)
    for t in r['tests']: groups[t['category']].append(t)
    out=['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Crivo | Security report</title><style>'+CSS+'</style><body><main>']
    out.append(f'<header><div><div class="eyebrow">Crivo / Release security review</div><h1>{esc(doc["project"])}</h1><p class="muted">{esc(sc["environment"])} · Commit {esc(sc["commit"])}</p></div><div class="gate {r["gate"]}">{r["gate"]}</div></header>')
    if doc.get('demo'):out.append('<div class="demo">DEMO — synthetic results for illustration only. No actual project was audited.</div>')
    out.append('<div class="metrics">')
    for name,val,sub in [('Readiness',percent(r['readiness']),'Passed / applicable'),('Coverage',percent(r['coverage']),'Executed / applicable'),('Verified pass rate',percent(r['pass_rate']),'Passed / executed'),('Open findings',len(doc['findings']),f'{r["severity"]["critical"]} critical · {r["severity"]["high"]} high')]:
        out.append(f'<div class="metric"><div class="muted">{name}</div><div class="number">{val}</div><small>{sub}</small></div>')
    out.append('</div><h2>Risk & coverage</h2><div class="split"><section class="panel"><h3>Control coverage by domain</h3><div class="legend">'+''.join(f'<span class="{s}">{LABEL[s]}</span>' for s in STATUS[:-1])+'</div>')
    for name,ts in groups.items():
        cc=collections.Counter(t['status'] for t in ts); n=len(ts)-cc['not_applicable']; bars=''.join(f'<span class="{s}" style="width:{100*cc[s]/n:.3f}%"></span>' for s in STATUS[:-1]) if n else ''
        out.append(f'<div class="line"><span>{esc(name)}</span><span>{cc["pass"]}/{n} passed · {cc["not_applicable"]} N/A</span></div><div class="bar">{bars}</div>')
    out.append('</section><section class="panel"><h3>Findings by severity</h3>')
    for sev in SEVERITY:
        n=r['severity'][sev]; width=100*n/max(1,len(doc['findings']));out.append(f'<div class="line"><span class="{sev}">{sev.title()}</span><strong>{n}</strong></div><div class="bar"><span class="{sev}" style="width:{width:.3f}%"></span></div>')
    out.append(f'<h3>Execution status</h3><p>{r["executed"]} / {r["app"]} applicable executed</p>'+''.join(f'<div class="line"><span class="{s}">{LABEL[s]}</span><b>{c[s]}</b></div>' for s in STATUS)+f'<h3 style="margin-top:22px">Gate blockers</h3><p>{esc(", ".join(r["blockers"]) or "None confirmed")}</p><small>Incomplete applicable controls also prevent GO. A score is not a probability of safety.</small></section></div>')
    out.append('<h2>Remediation priorities — proposals only</h2><p>No changes are authorized by this report. Review the numbered change plan in the agent conversation and approve specific items before implementation.</p>')
    for f in sorted(doc['findings'],key=lambda f:SEVERITY.index(f['severity'])):
        out.append(f'<article class="finding"><span class="chip {f["severity"]}">{esc(f["severity"])} · {esc(f["id"])}</span><h3>{esc(f["title"])}</h3>'+''.join(f'<p><b>{label}:</b> {esc(f[key])}</p>' for key,label in [('impact','Impact'),('evidence','Evidence'),('remediation','Remediation'),('retest','Retest')])+f'<small>Controls: {esc(", ".join(f["test_ids"]))}</small></article>')
    if not doc['findings']:out.append('<p class="muted">No confirmed findings recorded. Review coverage before interpreting this result.</p>')
    out.append('<h2>Scope & limitations</h2><section class="panel"><p><b>Authorization:</b> '+esc(sc['authorization'])+'</p><ul>'+''.join('<li>'+esc(v)+'</li>' for v in sc['limitations'])+'</ul></section><h2>Evidence inventory</h2>')
    for name,ts in groups.items():
        out.append(f'<details class="panel"><summary>{esc(name)} · {len(ts)} controls</summary><div class="scroll"><table><thead><tr><th>ID / Control</th><th>Status</th><th>Method</th><th>Evidence / reason</th></tr></thead><tbody>')
        for t in ts:out.append(f'<tr><td>{esc(t["id"])} · {esc(t["title"])} {"(mandatory)" if t["mandatory"] else ""}</td><td class="{t["status"]}">{LABEL[t["status"]]}</td><td>{esc(t["method"])}</td><td>{esc(t.get("evidence", ""))} {esc(t.get("reason", ""))}</td></tr>')
        out.append('</tbody></table></div></details>')
    out.append('<footer>Crivo v0.2.1 · Offline report · Scope-specific recommendation, not a security certification. Evidence authenticity requires reviewer validation.</footer></main></body></html>')
    return ''.join(out)

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('input',type=pathlib.Path);ap.add_argument('output',type=pathlib.Path);a=ap.parse_args()
    try:
        doc=json.loads(a.input.read_text(encoding='utf-8'));catalog=json.loads((ROOT/'references/catalog.json').read_text(encoding='utf-8'));r=evaluate(doc,catalog)
        require(a.input.resolve()!=a.output.resolve(),'Input and output must differ')
        a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(render(doc,r),encoding='utf-8')
        print(f'{r["gate"]} | readiness {percent(r["readiness"])} | coverage {percent(r["coverage"])} | {a.output}')
    except (OSError,ValueError,TypeError,KeyError) as e: print(f'Invalid report: {e}',file=sys.stderr);return 1
    return 0
if __name__=='__main__': sys.exit(main())
