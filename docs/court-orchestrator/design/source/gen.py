import html
CSS = """
@font-face{font-family:G;src:url(f/geist.woff2);font-weight:100 900}
@font-face{font-family:GM;src:url(f/mono.woff2);font-weight:100 900}
:root{--sheet:#fcfcfc;--sheet2:#f6f6f7;--ink:#17181b;--soft:rgba(23,24,27,.66);--faint:rgba(23,24,27,.44);--line:rgba(23,24,27,.08);--line2:rgba(23,24,27,.15);
--ok:#2f7d57;--wait:#a86d12;--late:#c2412d;--okb:#e6f2ec;--waitb:#f7efdc;--lateb:#f8e6e2;--sel:#17181b}
*{box-sizing:border-box;margin:0}
body{font:13px/1.4 G,system-ui;color:var(--ink);background:#ececee repeating-linear-gradient(-45deg,transparent 0 3px,rgba(0,0,0,.035) 3px 4px);padding:14px;width:1440px;height:900px;overflow:hidden}
body.phone{width:390px;height:844px;padding:8px}
.app{display:grid;grid-template-columns:268px 1fr;gap:14px;height:100%}
.rail,.sheet{background:var(--sheet);border:1px solid var(--line);border-radius:18px}
.rail{padding:14px;display:flex;flex-direction:column;gap:2px}
.logo{font-weight:700;font-size:18px;padding:2px 8px 12px}
.nav{padding:8px 10px;border-radius:9px;display:flex;justify-content:space-between;color:var(--soft)}
.nav.on{background:#ececee;color:var(--ink)}
.nav b{font-weight:400;color:var(--faint)}
.eyebrow{font:500 10px GM;letter-spacing:.12em;text-transform:uppercase;color:var(--faint);padding:14px 10px 6px}
.sheet{padding:26px 32px;overflow:hidden;position:relative}
h1{font:600 26px/1.15 G;letter-spacing:-.02em}
.sub{color:var(--soft);margin-top:4px}
.mono{font-family:GM;font-size:11px;color:var(--faint)}
.top{display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:18px}
.seg{display:flex;gap:2px;background:#ececee;border-radius:9px;padding:2px}
.seg span{padding:5px 12px;border-radius:7px;color:var(--soft)}.seg .on{background:var(--sheet);color:var(--ink);box-shadow:0 0 0 1px var(--line)}
/* status marks: shape + colour, never colour alone */
.m{display:inline-block;width:10px;height:10px;border-radius:50%;vertical-align:-1px}
.m.ok{background:var(--ok)}
.m.wait{background:var(--wait);border-radius:2px;transform:rotate(45deg) scale(.85)}
.m.late{background:var(--late);clip-path:polygon(50% 0,100% 100%,0 100%);border-radius:0}
.m.none{border:1.5px dashed var(--faint);background:transparent}
.m.na{width:10px;height:2px;background:var(--line2);border-radius:0;vertical-align:3px}
.t-ok{color:var(--ok)}.t-wait{color:var(--wait)}.t-late{color:var(--late)}.t-none{color:var(--faint)}
table{width:100%;border-collapse:collapse}
th{font:500 10px GM;letter-spacing:.1em;text-transform:uppercase;color:var(--faint);text-align:left;padding:0 6px 8px;font-weight:500}
td{padding:11px 6px;border-top:1px solid var(--line);vertical-align:middle}
tr.hl td{background:var(--sheet2)}
td.c,th.c{text-align:center;width:46px}
.strip{display:flex;gap:6px}
.pill{font:500 10px GM;letter-spacing:.06em;text-transform:uppercase;padding:2px 6px;border-radius:5px;background:#ececee;color:var(--soft);margin-left:6px}
.pill.late{background:var(--lateb);color:var(--late)}.pill.wait{background:var(--waitb);color:var(--wait)}.pill.ok{background:var(--okb);color:var(--ok)}
.card{border:1px solid var(--line);border-radius:12px;padding:12px 14px;background:var(--sheet)}
.card.late{border-color:rgba(194,65,45,.35)}.card.wait{border-color:rgba(168,109,18,.3)}
.card h3{font:600 13px G;display:flex;justify-content:space-between;align-items:center}
.card .who{color:var(--soft);margin-top:3px}
.card .asof{margin-top:8px;display:flex;justify-content:space-between}
.grid{display:grid;grid-template-columns:repeat(5,1fr);gap:10px}
.legend{display:flex;gap:16px;color:var(--soft);font-size:12px}
.btn{border:1px solid var(--line2);border-radius:9px;padding:6px 12px;background:var(--sheet);display:inline-block}
.btn.dk{background:var(--ink);color:#fff;border-color:var(--ink)}
.row{display:grid;gap:12px;align-items:center;padding:11px 0;border-top:1px solid var(--line)}
.tag{font:500 10px GM;color:var(--faint)}
.cap{font:500 10px GM;letter-spacing:.1em;text-transform:uppercase;color:var(--faint);margin:20px 0 8px}
.panel{position:absolute;right:0;top:0;bottom:0;width:380px;background:var(--sheet);border-left:1px solid var(--line2);padding:26px 24px;box-shadow:-12px 0 30px rgba(0,0,0,.06)}
.field{border:1px solid var(--line2);border-radius:9px;padding:9px 12px;margin-top:6px;display:flex;justify-content:space-between;color:var(--soft)}
.field.v{color:var(--ink)}
.chip{border:1px solid var(--line2);border-radius:20px;padding:5px 12px;display:inline-block;margin:0 6px 6px 0}
.chip.on{background:var(--ink);color:#fff;border-color:var(--ink)}
.bar{height:6px;background:#ececee;border-radius:4px;overflow:hidden}.bar i{display:block;height:100%}
.tl{border-left:1px solid var(--line2);margin-left:5px}
.tl .e{position:relative;padding:0 0 16px 20px}
.tl .e .m{position:absolute;left:-6px;top:3px;background:var(--sheet)}
.tl .e .m.ok{background:var(--ok)}.tl .e .m.wait{background:var(--wait)}.tl .e .m.late{background:var(--late)}
"""
RAIL = """<div class="rail"><div class="logo">manu</div>
<div class="nav on">Day board<b>6</b></div><div class="nav">Attention<b>3</b></div><div class="nav">Clocks<b>5</b></div><div class="nav">Changes<b>4</b></div>
<div class="eyebrow">Entities</div>
<div class="nav">Police<b>2</b></div><div class="nav">Forensic lab<b>3</b></div><div class="nav">Prison<b>1</b></div><div class="nav">Prosecution<b>0</b></div><div class="nav">Hospital<b>1</b></div><div class="nav">Process service<b>2</b></div>
<div class="eyebrow">Court</div><div class="nav">Patiala House · ASJ-02</div><div class="nav">Saket · ASJ-03</div><div class="nav">Tis Hazari · MM-05</div>
<div style="margin-top:auto" class="nav">Dark</div></div>"""
def rail(on):
    r=RAIL.replace('class="nav on"','class="nav"')
    return r.replace(f'<div class="nav">{on}<b>',f'<div class="nav on">{on}<b>',1)
def m(s): return f'<span class="m {s}"></span>'
ENT=["Registry","Service","Police","Forensic","Prison","Prosecution","Hospital","Defence","Custodian","Witness"]
SHORT=["REG","SRV","POL","FSL","JAIL","PROS","HOSP","DEF","CUST","WIT"]
def page(name,body,cls=""):
    open(f"{name}.html","w").write(f'<!doctype html><meta charset=utf-8><style>{CSS}</style><body class="{cls}">{body}</body>')
LEG='<div class="legend"><span>'+m("ok")+' Confirmed</span><span>'+m("wait")+' Waiting</span><span>'+m("late")+' Overdue</span><span>'+m("none")+' No word</span><span>'+m("na")+' Not needed</span></div>'

# 1 DAY BOARD
cases=[("Today","State v. Imran & Anr.","FIR 214/26 · Saket","Bail","10:30",["ok","ok","wait","na","ok","ok","na","ok","na","na"],"Police: reply due"),
("Today","State v. Deepak","FIR 88/25 · Saket","Charge","10:30",["ok","ok","ok","late","na","ok","na","ok","na","wait"],"FSL report 41 days late"),
("Today","State v. Ritu Sharma","FIR 312/23 · Saket","Evidence","11:15",["ok","wait","ok","na","none","ok","ok","ok","na","none"],"Prison: no word"),
("15 Dec","State v. Aamir Khan","FIR 402/24 · Saket","Bail","11:15",["ok","ok","wait","na","ok","wait","na","ok","na","na"],"Reply not filed"),
("16 Dec","State v. Naveen & 2","FIR 17/26 · Saket","Arguments","12:00",["ok","ok","ok","ok","ok","ok","na","ok","na","ok"],"")]
rows=""
for i,(n,t,f,s,tm,st,why) in enumerate(cases):
    cells="".join(f'<td class="c">{m(x)}</td>' for x in st)
    ready="Ready" if not why else why
    cl="t-ok" if not why else ("t-late" if "late" in why.lower() else "t-wait" if "due" in why or "not filed" in why else "t-none")
    rows+=f'<tr><td class="mono" style="width:60px">{n}</td><td><b style="font-weight:600">{t}</b><div class="mono">{f}</div></td><td style="width:70px">{s}</td>{cells}<td class="{cl}" style="width:190px">{ready}</td></tr>'
head="".join(f'<th class="c">{s}</th>' for s in SHORT)
body=f'''<div class="app">{rail("Day board")}<div class="sheet">
<div class="top"><div><div class="mono">8 TO 15 DEC 2026 · ASJ-03 SAKET</div><h1>This week</h1></div><div class="seg"><span>Today</span><span>Tomorrow</span><span class="on">Week</span></div></div>
<div style="display:flex;gap:28px;margin-bottom:22px"><div><div style="font:600 28px G">5</div><div class="sub">Listed</div></div><div><div style="font:600 28px G" class="t-ok">1</div><div class="sub">Ready</div></div><div><div style="font:600 28px G" class="t-wait">3</div><div class="sub">Waiting</div></div><div><div style="font:600 28px G" class="t-late">1</div><div class="sub">Overdue</div></div><div style="margin-left:auto;align-self:flex-end">{LEG}</div></div>
<table><tr><th>Date</th><th>Case</th><th>Stage</th>{head}<th>Blocker</th></tr>{rows}</table>
<div class="cap" style="margin-top:28px">Dates are from the cause list. Status is what each entity last told its system. Open a cell for who and when.</div>
<div class="mono">Basis shown per cell · fictional demo data</div></div></div>'''
page("1-day-board",body)

# 2 CASE PAGE
def card(ent,st,who,line,asof,basis,cl=""):
    return f'<div class="card {cl}"><h3>{ent}{m(st)}</h3><div class="who">{who}</div><div style="margin-top:6px" class="t-{st}">{line}</div><div class="asof"><span class="mono">{asof}</span><span class="mono">{basis}</span></div></div>'
cards=[("Registry","ok","Reader, ASJ-03","Listed 15 Dec","Today 09:10","Cause list"),
("Service","ok","Process server","Accused served","03 Dec","Return filed"),
("Police","wait","IO · PS Saket","Reply due 13 Dec","Today 09:40","Order 07 Dec","wait"),
("Forensic","na","—","Not in this case","",""),
("Prison","ok","Tihar · Jail 4","In custody · 361 d","Today 08:00","Jail portal"),
("Prosecution","wait","APP Court 3","Reply not filed","07 Dec","Order 07 Dec","wait"),
("Hospital","na","—","Not in this case","",""),
("Defence","ok","Adv. Mehra","Present · bail pressed","07 Dec","Order sheet"),
("Custodian","na","—","Not in this case","",""),
("Witness","na","—","None yet","","")]
cc="".join(card(*c) if len(c)>=6 else "" for c in cards)
body=f'''<div class="app">{rail("Day board")}<div class="sheet">
<div class="top"><div><div class="mono">SC/212/2024 · FIR 402/24 PS Saket · ASJ-03</div><h1>State v. Aamir Khan <span class="pill wait">Bail</span></h1><div class="sub">Next: 15 Dec 2026 · Bail arguments</div></div><div class="seg"><span class="on">Entities</span><span>Timeline</span><span>Clocks</span><span>Order</span><span>Advocate</span></div></div>
<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px"><div class="cap" style="margin:0">Readiness for 15 Dec · T-7 days</div>{LEG}</div>
<div class="grid">{cc}</div>
<div class="cap">Persons</div>
<table><tr><th>Person</th><th>Role</th><th>Where</th><th>Last word</th><th>Basis</th></tr>
<tr><td><b style="font-weight:600">Aamir Khan</b></td><td>Accused</td><td>Tihar · Jail 4</td><td>Today 08:00 {m("ok")}</td><td class="mono">Jail portal</td></tr>
<tr><td><b style="font-weight:600">SI R. Yadav</b></td><td>IO</td><td>PS Saket</td><td>Never {m("none")}</td><td class="mono">No source</td></tr>
<tr><td><b style="font-weight:600">Name withheld</b></td><td>Victim (protected)</td><td>—</td><td>—</td><td class="mono">Masked</td></tr></table>
</div></div>'''
# fix: 'na' cards: render compact
cc=""
for c in cards:
    if c[1]=="na":
        cc+=f'<div class="card" style="background:transparent;border-style:dashed"><h3 style="color:var(--faint)">{c[0]}{m("na")}</h3><div class="who">{c[3]}</div></div>'
    else: cc+=card(*c)
body=body.replace(body[body.index('<div class="grid">'):body.index('<div class="cap">Persons')],f'<div class="grid">{cc}</div>')
page("2-case-entities",body)

# 3 ENTITY DETAIL + SOURCE PANEL (police in this case)
ev=[("wait","Reply not yet filed","IO · PS Saket","Order 07 Dec","Today 09:40"),("wait","Directed to file reply by 13 Dec","Court","Order 07 Dec","07 Dec"),("ok","Previous involvement report filed","IO · PS Saket","Filed 25 Nov","25 Nov"),("ok","Status report filed","IO · PS Saket","Filed 12 Nov","12 Nov")]
tl="".join(f'<div class="e">{m(s)}<div><b style="font-weight:600">{a}</b></div><div class="sub">{b}</div><div class="mono">{c} · {d}</div></div>' for s,a,b,c,d in ev)
body=f'''<div class="app">{rail("Police")}<div class="sheet">
<div class="top"><div><div class="mono">STATE v. AAMIR KHAN · POLICE</div><h1>Police {m("wait")}</h1><div class="sub">IO SI R. Yadav · PS Saket</div></div><div class="seg"><span class="on">Police</span><span>Prison</span><span>Prosecution</span><span>All</span></div></div>
<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;margin-bottom:8px">
<div class="card wait"><div class="mono">OWES</div><div style="margin-top:4px;font-weight:600">Reply to bail</div></div>
<div class="card wait"><div class="mono">DUE</div><div style="margin-top:4px;font-weight:600">13 Dec · 5 days</div></div>
<div class="card"><div class="mono">LAST WORD</div><div style="margin-top:4px;font-weight:600">Never</div></div></div>
<div class="cap">What happened</div><div class="tl">{tl}</div>
<div class="cap">Who to ask</div>
<div class="row" style="grid-template-columns:1fr 1fr 80px"><span>IO SI R. Yadav</span><span class="mono">PS Saket · SHO</span><span class="mono" style="text-align:right">Ask via court</span></div>
<div class="panel"><div class="mono">SOURCE · CLOSE ✕</div><h1 style="font-size:20px;margin-top:8px">Reply not filed</h1>
<div class="cap">Basis</div><div class="field v"><span>Order 07 Dec 2026</span><span class="mono">PDF p.2</span></div>
<div class="cap">Quote</div><div style="border-left:2px solid var(--line2);padding-left:12px;color:var(--soft)">"The IO is directed to file the reply along with the previous involvement report on or before 13.12.2026."</div>
<div class="cap">As of</div><div class="field v"><span>Today 09:40</span><span class="mono">eCourts</span></div>
<div class="cap">Not known</div><div class="field"><span>Whether IO has received the order</span><span>{m("none")}</span></div>
<div class="cap">Reported by</div><div class="field v"><span>Court reader</span><span class="mono">Entered 09:40</span></div></div>
</div></div>'''
page("3-entity-in-case-source",body)

# 4 ENTITY ACROSS CASES: FSL queue
q=[("State v. Deepak","Viscera","41 d","late","12 Oct","Charge 22 Dec"),("State v. Imran & Anr.","DNA","29 d","wait","10 Nov","Bail 15 Dec"),("State v. Rohit Das","Ballistics","12 d","wait","26 Nov","Evidence 18 Dec"),("State v. Ritu Sharma","Documents","No word","none","—","Evidence 08 Dec")]
r="".join(f'<tr><td><b style="font-weight:600">{a}</b></td><td>{b}</td><td class="t-{s}">{m(s)} {c}</td><td class="mono">{d}</td><td class="mono">{e}</td></tr>' for a,b,c,s,d,e in q)
body=f'''<div class="app">{rail("Forensic lab")}<div class="sheet">
<div class="top"><div><div class="mono">ENTITY · ACROSS CASES</div><h1>Forensic lab</h1><div class="sub">FSL Rohini · 4 cases waiting</div></div><div class="seg"><span class="on">Waiting</span><span>Delivered</span><span>Contacts</span></div></div>
<table><tr><th>Case</th><th>Exhibit</th><th>Waiting</th><th>Sent</th><th>Court date</th></tr>{r}</table>
<div class="cap" style="margin-top:26px">Oldest wait first.</div>
<div class="row" style="grid-template-columns:1fr 1fr 1fr"><span><div class="mono">RECEIVED THIS WEEK</div><b style="font-weight:600">2</b></span><span><div class="mono">AVERAGE WAIT</div><b style="font-weight:600">27 d</b></span><span><div class="mono">BASIS</div>Court orders and lab letters</span></div>
</div></div>'''
page("4-entity-across-cases",body)

# 5 READINESS T-72h
gate=[("ok","Registry","Listed, bench confirmed"),("ok","Service","Served 03 Dec"),("wait","Police","Reply due 13 Dec"),("ok","Prison","Production order sent"),("wait","Prosecution","No APP assigned yet"),("ok","Defence","Counsel on record"),("none","Witness","No word")]
g="".join(f'<div class="row" style="grid-template-columns:24px 140px 1fr 90px"><span>{m(s)}</span><b style="font-weight:600">{e}</b><span class="t-{s}">{t}</span><span class="mono" style="text-align:right">Open</span></div>' for s,e,t in gate)
body=f'''<div class="app">{rail("Day board")}<div class="sheet">
<div class="top"><div><div class="mono">T-72H · FRI 11 DEC 10:30</div><h1>Ready for 15 Dec?</h1><div class="sub">State v. Aamir Khan · Bail arguments</div></div><div style="text-align:right"><div style="font:600 30px G" class="t-wait">4 of 7</div><div class="sub">Confirmed</div></div></div>
<div class="bar" style="margin-bottom:18px"><i style="width:57%;background:var(--ok)"></i></div>
{g}
<div class="cap" style="margin-top:24px">No word is never shown as ready</div>
<div class="mono">Manu shows the state. It does not tell the court what to decide.</div>
</div></div>'''
page("5-hearing-readiness",body)

# 6 CLOCKS
cl=[("s.479 BNSS","Aamir Khan","One-third served","4 days","late",92,"Verified"),("s.187 BNSS","Imran","Default bail","32 days","wait",64,"Verified"),("s.230 BNSS","Deepak","Documents, 14 d","6 days","wait",57,"Verified"),("Charge sheet","Rohit Das","Not yet checked","61 days","none",30,"Not yet checked"),("Service return","Naveen","Not yet checked","9 days","none",20,"Not yet checked")]
c="".join(f'<tr><td class="mono" style="width:100px">{a}</td><td><b style="font-weight:600">{b}</b><div class="sub">{cn}</div></td><td style="width:240px"><div class="bar"><i style="width:{p}%;background:var(--{"late" if s=="late" else "wait" if s=="wait" else "line2"})"></i></div></td><td class="t-{s}" style="width:90px">{m(s)} {d}</td><td class="mono" style="width:130px">{v}</td></tr>' for a,b,cn,d,s,p,v in cl)
body=f'''<div class="app">{rail("Clocks")}<div class="sheet">
<div class="top"><div><div class="mono">STATUTORY CLOCKS · DELHI</div><h1>Clocks</h1></div><div class="seg"><span class="on">Nearest</span><span>By law</span></div></div>
<table><tr><th>Rule</th><th>Person · case</th><th>Elapsed</th><th>Left</th><th>Basis</th></tr>{c}</table>
<div class="cap" style="margin-top:26px">Grey bar and "Not yet checked" mean the rule is from the report, not verified against the statute. Court staff see this before relying on it.</div>
</div></div>'''
page("6-clocks",body)

# 7 EVENT ENTRY
body=f'''<div class="app">{rail("Day board")}<div class="sheet">
<div class="top"><div><div class="mono">STATE v. AAMIR KHAN</div><h1>Record a word</h1><div class="sub">Court staff entry. Shows on the case at once.</div></div></div>
<div style="max-width:620px">
<div class="cap" style="margin-top:0">Entity</div><div>{"".join(f'<span class="chip {"on" if e=="Police" else ""}">{e}</span>' for e in ENT)}</div>
<div class="cap">Word</div><div><span class="chip on">Report filed</span><span class="chip">Will file by</span><span class="chip">Cannot attend</span><span class="chip">Sent</span><span class="chip">Other</span></div>
<div class="cap">Date</div><div class="field v"><span>13 Dec 2026</span><span class="mono">Optional</span></div>
<div class="cap">Heard from</div><div class="field v"><span>SI R. Yadav, by phone</span><span class="mono">Required</span></div>
<div class="cap">Note</div><div class="field"><span>Short note</span><span></span></div>
<div style="margin-top:22px;display:flex;gap:8px"><span class="btn dk">Save</span><span class="btn">Cancel</span></div>
<div class="cap" style="margin-top:22px">Saved as: Police · Report filed · by court reader · 09:41</div></div>
</div></div>'''
page("7-record-event",body)

# 8 PHONE
ph="".join(f'<div class="card {"late" if s=="late" else "wait" if s=="wait" else ""}" style="padding:10px 12px"><h3>{e}{m(s)}</h3><div class="who">{w}</div></div>' for e,s,w in [("Police","wait","Reply due 13 Dec · IO SI Yadav"),("Prosecution","wait","Reply not filed · APP Ct 3"),("Prison","ok","In custody · today 08:00"),("Registry","ok","Listed 15 Dec"),("Defence","ok","Present")])
body=f'''<div class="sheet" style="height:100%;padding:18px 16px;border-radius:22px"><div class="mono">ASJ-03 · SC/212/2024</div><h1 style="font-size:21px;margin-top:4px">State v. Aamir Khan</h1><div class="sub">15 Dec · Bail</div>
<div style="display:flex;gap:4px;margin:14px 0">{"".join(f'<div style="flex:1;text-align:center;font:500 8px GM;color:var(--faint)">{s}<div style="margin-top:4px">{m(x)}</div></div>' for s,x in zip(SHORT,["ok","ok","wait","na","ok","wait","na","ok","na","na"]))}</div>
<div style="display:grid;gap:8px">{ph}</div><div class="cap">Tap an entity for who and when</div></div>'''
page("8-phone",body,"phone")

# 9 EMPTY/UNKNOWN
body=f'''<div class="app">{rail("Day board")}<div class="sheet">
<div class="top"><div><div class="mono">STATES</div><h1>Empty and unknown</h1></div></div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px">
<div class="card"><h3>Prison{m("none")}</h3><div class="who">No word</div><div class="mono" style="margin-top:8px">Never told. Ask via court.</div></div>
<div class="card"><h3>Police{m("none")}</h3><div class="who">Stale · last word 19 days ago</div><div class="mono" style="margin-top:8px">Basis: order 20 Nov</div></div>
<div class="card" style="border-style:dashed"><h3 style="color:var(--faint)">Hospital{m("na")}</h3><div class="who">Not in this case</div></div>
<div class="card"><h3>Victim</h3><div class="who">Name withheld</div><div class="mono" style="margin-top:8px">Protected identity</div></div>
<div class="card" style="grid-column:span 2;text-align:center;padding:36px"><div style="font:600 16px G">Nothing listed today</div><div class="sub">Next listing: Wed 9 Dec · 4 items</div></div>
</div></div></div>'''
page("9-states",body)
