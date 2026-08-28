"""Self-contained HTML dashboard.

One file, no build step, no dependencies, no network calls. Double-click it or
run `python run.py --serve`. The run's data is inlined as JSON, so the file
keeps working offline and forever.

This is a view over the artefacts, not a second system: everything shown here
is also in the markdown files.
"""
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

from .reporting import summarise


def _payload(agent, ledger, policy, items) -> dict:
    actions = [{
        "date": a.on.isoformat(), "kind": a.kind, "cid": a.customer_id,
        "cname": ledger.customers[a.customer_id].name
                 if a.customer_id in ledger.customers else a.customer_id,
        "inv": a.invoice_ids, "step": a.step, "tier": a.tier,
        "to": a.recipient_name, "email": a.recipient_email,
        "subject": a.subject, "body": a.body, "disp": a.disposition,
        "why": a.reason, "amount": round(a.amount, 2),
        "trig": a.triggered_by, "tags": a.tags,
    } for a in agent.actions]

    replies = []
    for c in sorted(agent.classifications, key=lambda x: x.reply.ref):
        replies.append({
            "ref": c.reply.ref, "date": c.reply.received_on.isoformat(),
            "sender": c.reply.sender, "subject": c.reply.subject,
            "raw": c.reply.raw, "intent": c.intent, "label": c.label,
            "matched": c.matched_on, "rule": c.rule_description,
            "cid": c.customer_id or "", "attribution": c.attribution,
            "inv": c.invoice_ids, "unknown": c.unknown_invoice_ids,
            "effects": c.effects, "human": c.requires_human,
            "task": c.human_task, "summary": c.agent_summary,
            "pause": c.pause_until.isoformat() if c.pause_until else None,
            "promise": c.promise_date.isoformat() if c.promise_date else None,
            "known": c.sender_known,
        })

    risk = [{
        "inv": i.invoice_id, "cid": i.customer_id, "cname": i.customer_name,
        "out": round(i.outstanding, 2), "amount": round(i.amount, 2),
        "due": i.due_on.isoformat(), "dtd": i.days_to_due, "score": i.score,
        "band": i.band, "atrisk": round(i.at_risk, 2),
        "pred": i.predicted_pay_on.isoformat() if i.predicted_pay_on else None,
        "predlate": i.predicted_days_late, "why": i.reasons,
        "against": i.mitigations, "blocked": i.blocked_by,
    } for i in items]

    customers = []
    for cid, cust in sorted(ledger.customers.items()):
        prof = ledger.profile(cid, policy.as_of, policy)
        acct = agent.accounts[cid]
        series = []
        for inv in ledger.visible_invoices(policy.as_of, cid):
            st = ledger.state(inv.invoice_id, policy.as_of)
            if st.settled_on:
                series.append({"d": inv.issued_on.isoformat(),
                               "late": (st.settled_on - inv.due_on).days})
        open_here = [r for r in risk if r["cid"] == cid]
        sent = [a for a in actions if a["cid"] == cid
                and a["disp"] == "AUTO_SEND" and a["kind"] == "email"]
        customers.append({
            "cid": cid, "name": cust.name, "terms": cust.payment_terms,
            "median": prof.raw_median_days, "lifetime": prof.lifetime_median_days,
            "baseline": prof.baseline_days, "trend": prof.trend_days,
            "deteriorating": prof.deteriorating, "improving": prof.improving,
            "splits": prof.splits_payments, "settled": prof.settled_count,
            "medamt": round(prof.median_amount, 2), "series": series,
            "frozen": acct.frozen_reason, "frozen_on":
                acct.frozen_on.isoformat() if acct.frozen_on else None,
            "bounced": sorted(acct.suppressed_emails),
            "pending_change": acct.pending_contact_change,
            "emails": len(sent),
            "open_n": len(open_here),
            "open_amt": round(sum(x["out"] for x in open_here), 2),
            "at_risk": round(sum(x["atrisk"] for x in open_here), 2),
            "contacts": [{"role": c.role, "name": c.name, "email": c.email,
                          "title": c.title, "side": c.side}
                         for c in ledger.contacts[cid].values()],
        })

    daily = defaultdict(lambda: defaultdict(int))
    for a in agent.actions:
        daily[a.on.strftime("%Y-%m")][a.disposition] += 1
    months = sorted(daily)

    return {
        "summary": summarise(agent, ledger, policy),
        "generated_for": policy.as_of.isoformat(),
        "policy": {
            "version": policy.meta["policy_version"],
            "ladder": [{"name": s.name, "offset": s.offset_days,
                        "recipient": s.recipient, "behavioural": s.behavioural,
                        "auto": s.auto_send, "min_amount": s.min_amount,
                        "gate": s.requires_baseline_over, "tone": s.tone}
                       for s in policy.ladder],
            "economics": policy.economics, "cadence": policy.cadence,
            "guardrails": policy.guardrails, "behaviour": policy.behaviour,
            "replies": policy.replies, "risk": policy.risk,
        },
        "actions": actions, "replies": replies, "risk": risk,
        "customers": customers,
        "exceptions": [{**e, "amount": round(e["amount"], 2)}
                       for e in ledger.ledger_exceptions(policy.as_of)],
        "months": months,
        "monthly": [{"m": m, **{k: daily[m][k] for k in
                                ("AUTO_SEND", "HELD_FOR_SIGNOFF", "SUPPRESSED",
                                 "NO_SEND")}} for m in months],
    }


def write_dashboard(agent, ledger, policy, items, path: Path) -> None:
    data = json.dumps(_payload(agent, ledger, policy, items),
                      ensure_ascii=False).replace("</", "<\\/")
    path.write_text(_TEMPLATE.replace("__DATA__", data), encoding="utf-8")


_TEMPLATE = r"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Collections agent — dry run</title>
<style>
:root{
  --bg:#fbfbfa; --panel:#fff; --ink:#1a1a18; --muted:#6b6b66; --line:#e4e4e0;
  --accent:#2f6f4f; --accent-soft:#e8f1ec;
  --auto:#2f6f4f; --auto-bg:#e8f1ec; --held:#8a5a12; --held-bg:#fdf2df;
  --supp:#5a5a74; --supp-bg:#eeeef4; --none:#6b6b66; --none-bg:#f0f0ee;
  --high:#a3312a; --high-bg:#fbeae8; --med:#8a5a12; --med-bg:#fdf2df;
  --low:#2f6f4f; --low-bg:#e8f1ec;
  --mono:ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,monospace;
}
@media (prefers-color-scheme:dark){:root{
  --bg:#16161a; --panel:#1d1d22; --ink:#e9e9e4; --muted:#9a9a94; --line:#2e2e35;
  --accent:#7fc0a0; --accent-soft:#1e2f27;
  --auto:#7fc0a0; --auto-bg:#1c2b23; --held:#e0b467; --held-bg:#2f2718;
  --supp:#a9a9c4; --supp-bg:#23232e; --none:#9a9a94; --none-bg:#22222a;
  --high:#e58b82; --high-bg:#2f1e1c; --med:#e0b467; --med-bg:#2f2718;
  --low:#7fc0a0; --low-bg:#1c2b23;
}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);
  font:15px/1.55 ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
  -webkit-font-smoothing:antialiased}
header{padding:26px 32px 0;max-width:1240px;margin:0 auto}
h1{font-size:20px;margin:0 0 3px;letter-spacing:-.01em}
.sub{color:var(--muted);font-size:13px}
.dry{display:inline-block;margin-left:10px;background:var(--held-bg);color:var(--held);
  border:1px solid var(--held);border-radius:99px;padding:1px 10px;font-size:11px;
  font-weight:600;letter-spacing:.04em;text-transform:uppercase;vertical-align:2px}
nav{display:flex;gap:2px;flex-wrap:wrap;border-bottom:1px solid var(--line);
  margin:20px 0 0;overflow-x:auto}
nav button{background:none;border:0;border-bottom:2px solid transparent;
  padding:9px 14px;font:inherit;font-size:13.5px;color:var(--muted);cursor:pointer;
  white-space:nowrap}
nav button:hover{color:var(--ink)}
nav button.on{color:var(--ink);border-bottom-color:var(--accent);font-weight:600}
main{max-width:1240px;margin:0 auto;padding:22px 32px 90px}
.panel{display:none} .panel.on{display:block}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(158px,1fr));gap:10px;margin:0 0 22px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:9px;padding:13px 15px}
.card .k{font-size:11px;text-transform:uppercase;letter-spacing:.05em;color:var(--muted)}
.card .v{font-size:23px;font-weight:600;margin-top:3px;letter-spacing:-.02em}
.card .n{font-size:11.5px;color:var(--muted);margin-top:2px}
.box{background:var(--panel);border:1px solid var(--line);border-radius:9px;
  padding:16px 18px;margin:0 0 16px;overflow-x:auto}
h2{font-size:15px;margin:26px 0 10px;letter-spacing:-.01em}
h3{font-size:13.5px;margin:0 0 8px}
p.note{color:var(--muted);font-size:13px;margin:0 0 14px;max-width:76ch}
table{width:100%;border-collapse:collapse;font-size:13px}
th{text-align:left;font-weight:600;color:var(--muted);font-size:11px;
  text-transform:uppercase;letter-spacing:.05em;padding:6px 9px;
  border-bottom:1px solid var(--line);white-space:nowrap}
td{padding:7px 9px;border-bottom:1px solid var(--line);vertical-align:top}
tr:last-child td{border-bottom:0}
td.n,th.n{text-align:right;font-variant-numeric:tabular-nums}
.mono{font-family:var(--mono);font-size:12px}
.pill{display:inline-block;border-radius:5px;padding:1px 7px;font-size:10.5px;
  font-weight:600;letter-spacing:.03em;white-space:nowrap}
.AUTO_SEND{background:var(--auto-bg);color:var(--auto)}
.HELD_FOR_SIGNOFF{background:var(--held-bg);color:var(--held)}
.SUPPRESSED{background:var(--supp-bg);color:var(--supp)}
.NO_SEND{background:var(--none-bg);color:var(--none)}
.HIGH{background:var(--high-bg);color:var(--high)}
.MEDIUM{background:var(--med-bg);color:var(--med)}
.LOW{background:var(--low-bg);color:var(--low)}
.tag{background:var(--none-bg);color:var(--muted);font-weight:500}
.controls{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:0 0 14px}
input[type=search],select{font:inherit;font-size:13px;padding:6px 9px;
  border:1px solid var(--line);border-radius:7px;background:var(--panel);color:var(--ink)}
input[type=search]{min-width:230px}
input[type=range]{flex:1;min-width:220px;accent-color:var(--accent)}
.act{background:var(--panel);border:1px solid var(--line);border-left-width:3px;
  border-radius:8px;padding:11px 14px;margin:0 0 8px}
.act.AUTO_SEND{border-left-color:var(--auto)}
.act.HELD_FOR_SIGNOFF{border-left-color:var(--held)}
.act.SUPPRESSED{border-left-color:var(--supp)}
.act.NO_SEND{border-left-color:var(--none)}
.act .top{display:flex;gap:9px;align-items:baseline;flex-wrap:wrap;margin-bottom:5px}
.act .dt{font-family:var(--mono);font-size:12px;color:var(--muted)}
.act .sj{font-weight:600;font-size:13.5px}
.act .meta{font-size:12.5px;color:var(--muted);margin-bottom:5px}
.act .why{font-size:12.5px;border-left:2px solid var(--line);padding-left:10px;
  color:var(--muted);margin:6px 0 0}
details{margin-top:8px}
summary{cursor:pointer;font-size:12px;color:var(--accent);user-select:none}
pre{background:var(--bg);border:1px solid var(--line);border-radius:7px;
  padding:12px 14px;overflow-x:auto;font-family:var(--mono);font-size:12px;
  line-height:1.5;white-space:pre-wrap;margin:8px 0 0}
.spark{display:block;width:100%;height:52px}
.empty{color:var(--muted);font-size:13px;padding:22px 0;text-align:center}
.split{display:grid;grid-template-columns:1fr 1fr;gap:16px}
@media(max-width:860px){.split{grid-template-columns:1fr}}
ul.why{margin:6px 0 0 0;padding-left:17px;font-size:12.5px;color:var(--muted)}
ul.why li{margin:2px 0}
.bar{display:flex;height:7px;border-radius:4px;overflow:hidden;margin:7px 0 3px;background:var(--line)}
.legend{font-size:11.5px;color:var(--muted);display:flex;gap:12px;flex-wrap:wrap}
.legend i{width:9px;height:9px;border-radius:2px;display:inline-block;margin-right:4px}
.kv{display:grid;grid-template-columns:auto 1fr;gap:3px 14px;font-size:12.5px}
.kv dt{color:var(--muted)} .kv dd{margin:0;font-variant-numeric:tabular-nums}
code{font-family:var(--mono);font-size:12px;background:var(--none-bg);
  padding:1px 5px;border-radius:4px}
.warn{background:var(--high-bg);border-color:var(--high)}
</style></head><body>
<header>
  <h1>Collections agent — dry-run replay<span class="dry">nothing sent</span></h1>
  <div class="sub" id="hdr"></div>
  <nav id="nav"></nav>
</header>
<main id="main"></main>
<script id="data" type="application/json">__DATA__</script>
<script>
const D = JSON.parse(document.getElementById('data').textContent);
const $ = (h) => { const t = document.createElement('template'); t.innerHTML = h.trim(); return t.content; };
const esc = (s) => String(s ?? '').replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const money = (n) => '$' + Number(n||0).toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2});
const money0 = (n) => '$' + Math.round(Number(n||0)).toLocaleString('en-US');
const S = D.summary;

document.getElementById('hdr').textContent =
  `${S.replay_start} to ${S.as_of} · ${S.days} days · ${S.invoices} invoices · ` +
  `${S.customers} customers · ${S.replies} inbound replies · policy v${D.policy.version}`;

const TABS = [
  ['overview','Overview'], ['replay','Replay'], ['queue','Review queue'],
  ['inbox','Inbox'], ['risk','Risk'], ['customers','Customers'],
  ['policy','Policy'],
];
const nav = document.getElementById('nav'), main = document.getElementById('main');
TABS.forEach(([id,label],i) => {
  const b = document.createElement('button');
  b.textContent = label; b.dataset.tab = id; if (!i) b.className='on';
  b.onclick = () => {
    [...nav.children].forEach(x=>x.classList.remove('on')); b.classList.add('on');
    [...main.children].forEach(x=>x.classList.remove('on'));
    document.getElementById('p-'+id).classList.add('on');
    window.scrollTo(0,0);
  };
  nav.appendChild(b);
  const p = document.createElement('section');
  p.className = 'panel' + (i?'':' on'); p.id = 'p-'+id;
  main.appendChild(p);
});
const P = id => document.getElementById('p-'+id);

function card(k,v,n){ return `<div class="card"><div class="k">${k}</div><div class="v">${v}</div>${n?`<div class="n">${n}</div>`:''}</div>`; }
function actionHTML(a){
  const inv = a.inv.length ? `<span class="mono">${a.inv.join(', ')}</span> · ` : '';
  const to = a.email && a.email !== '-' ? `to <strong>${esc(a.to)}</strong> &lt;${esc(a.email)}&gt; · tier <code>${esc(a.tier)}</code>` : '';
  return `<div class="act ${a.disp}">
    <div class="top"><span class="dt">${a.date}</span>
      <span class="pill ${a.disp}">${a.disp.replace(/_/g,' ')}</span>
      <span class="pill tag">${esc(a.step)}</span>
      <span class="sj">${esc(a.subject||'—')}</span></div>
    <div class="meta">${esc(a.cid)} ${esc(a.cname)} · ${inv}${a.amount?money(a.amount)+' · ':''}${to}</div>
    <div class="why">${esc(a.why)}</div>
    ${a.body ? `<details><summary>Message body</summary><pre>${esc(a.body)}</pre></details>` : ''}
  </div>`;
}

/* ---------------------------------------------------------------- overview */
(function(){
  const open = D.risk.reduce((s,r)=>s+r.out,0), atRisk = D.risk.reduce((s,r)=>s+r.atrisk,0);
  const high = D.risk.filter(r=>r.band==='HIGH');
  const perMonth = (S.customer_emails/(S.days/30)).toFixed(1);
  const frozen = D.customers.filter(c=>c.frozen);
  let h = `<div class="cards">
    ${card('Decisions', S.actions, `over ${S.days} days`)}
    ${card('Sent to customers', S.customer_emails, `~${perMonth}/month, whole book`)}
    ${card('Held for sign-off', S.held, 'agent would not send alone')}
    ${card('Suppressed', S.suppressed, 'deliberately not sent')}
    ${card('Open invoices', D.risk.length, money0(open)+' outstanding')}
    ${card('Expected late', money0(atRisk), `${high.length} invoices flagged HIGH`)}
  </div>`;

  h += `<div class="box"><h3>Activity by month</h3><div class="bar" id="mbar"></div>
    <div class="legend">
      <span><i style="background:var(--auto)"></i>sent</span>
      <span><i style="background:var(--held)"></i>held</span>
      <span><i style="background:var(--supp)"></i>suppressed</span></div>
    <table style="margin-top:12px"><thead><tr><th>Month</th><th class="n">Sent</th>
      <th class="n">Held</th><th class="n">Suppressed</th></tr></thead><tbody>
      ${D.monthly.filter(m=>m.AUTO_SEND+m.HELD_FOR_SIGNOFF+m.SUPPRESSED>0).map(m=>
        `<tr><td class="mono">${m.m}</td><td class="n">${m.AUTO_SEND}</td>
         <td class="n">${m.HELD_FOR_SIGNOFF}</td><td class="n">${m.SUPPRESSED}</td></tr>`).join('')}
    </tbody></table></div>`;

  if (frozen.length) {
    h += `<div class="box warn"><h3>Accounts frozen — no automated contact</h3>
      <table><thead><tr><th>Account</th><th>Reason</th><th>Since</th><th class="n">Open</th></tr></thead><tbody>
      ${frozen.map(c=>`<tr><td>${c.cid} ${esc(c.name)}</td>
        <td>${esc(c.frozen.replace(/_/g,' ').toLowerCase())}</td>
        <td class="mono">${c.frozen_on}</td><td class="n">${money0(c.open_amt)}</td></tr>`).join('')}
      </tbody></table></div>`;
  }

  if (D.exceptions.length) {
    h += `<div class="box"><h3>Ledger exceptions</h3>
      <p class="note">The agent derives invoice state from <code>payments.csv</code> and treats
      the <code>status</code> column as a claim, not a fact. These are the disagreements.
      Reported, never silently corrected.</p>
      <table><thead><tr><th>Invoice</th><th>Account</th><th>Detail</th><th class="n">Amount</th></tr></thead><tbody>
      ${D.exceptions.map(e=>`<tr><td class="mono">${e.invoice_id}</td><td>${e.customer_id}</td>
        <td>${esc(e.detail)}</td><td class="n">${money(e.amount)}</td></tr>`).join('')}
      </tbody></table></div>`;
  }

  const judged = D.actions.filter(a=>a.trig.startsWith('reply:')||a.trig==='promise-tracking'||a.step==='de_minimis_review');
  h += `<h2>Judgement calls</h2><p class="note">Every decision driven by something
    other than the calendar: an inbound reply, a broken commitment, or a balance the
    agent decided was not worth an email.</p>` + judged.map(actionHTML).join('');
  P('overview').innerHTML = h;

  const bar = document.getElementById('mbar');
  const tot = D.monthly.reduce((s,m)=>s+m.AUTO_SEND+m.HELD_FOR_SIGNOFF+m.SUPPRESSED,0)||1;
  [['AUTO_SEND','var(--auto)'],['HELD_FOR_SIGNOFF','var(--held)'],['SUPPRESSED','var(--supp)']]
    .forEach(([k,c])=>{ const n=D.monthly.reduce((s,m)=>s+m[k],0);
      const d=document.createElement('div'); d.style.cssText=`width:${n/tot*100}%;background:${c}`; bar.appendChild(d); });
})();

/* ------------------------------------------------------------------ replay */
(function(){
  const dates = [...new Set(D.actions.map(a=>a.date))].sort();
  P('replay').innerHTML = `
    <p class="note">Every decision in order. At each date the agent saw only what was
    known that morning — invoices issued, payments received, replies delivered. Use the
    slider to walk forward through the ledger.</p>
    <div class="controls">
      <input type="search" id="q" placeholder="Search subject, body, reason, invoice…">
      <select id="fc"><option value="">All customers</option>
        ${D.customers.map(c=>`<option value="${c.cid}">${c.cid} ${esc(c.name)}</option>`).join('')}</select>
      <select id="fd"><option value="">All dispositions</option>
        <option value="AUTO_SEND">Auto-sent</option>
        <option value="HELD_FOR_SIGNOFF">Held for sign-off</option>
        <option value="SUPPRESSED">Suppressed</option>
        <option value="NO_SEND">No action</option></select>
      <select id="fs"><option value="">All steps</option>
        ${[...new Set(D.actions.map(a=>a.step.split(':')[0]))].sort()
          .map(s=>`<option value="${s}">${s}</option>`).join('')}</select>
    </div>
    <div class="controls"><span class="mono" style="min-width:200px" id="dlab"></span>
      <input type="range" id="slider" min="0" max="${dates.length-1}" value="${dates.length-1}"></div>
    <div id="list"></div>`;
  const q=document.getElementById('q'), fc=document.getElementById('fc'),
        fd=document.getElementById('fd'), fs=document.getElementById('fs'),
        sl=document.getElementById('slider'), lab=document.getElementById('dlab'),
        list=document.getElementById('list');
  function render(){
    const upto = dates[+sl.value], term=q.value.toLowerCase();
    const rows = D.actions.filter(a=>
      a.date<=upto &&
      (!fc.value||a.cid===fc.value) && (!fd.value||a.disp===fd.value) &&
      (!fs.value||a.step.split(':')[0]===fs.value) &&
      (!term || (a.subject+a.body+a.why+a.inv.join(' ')+a.cname).toLowerCase().includes(term))
    ).reverse();
    lab.textContent = `through ${upto} — ${rows.length} shown`;
    list.innerHTML = rows.length ? rows.slice(0,400).map(actionHTML).join('') +
      (rows.length>400?`<div class="empty">…${rows.length-400} more, narrow the filters</div>`:'')
      : '<div class="empty">Nothing matches.</div>';
  }
  [q,fc,fd,fs,sl].forEach(e=>e.addEventListener('input',render)); render();
})();

/* ------------------------------------------------------------------- queue */
(function(){
  const held = D.actions.filter(a=>a.disp==='HELD_FOR_SIGNOFF')
                        .sort((a,b)=>b.amount-a.amount);
  P('queue').innerHTML = `<p class="note">Everything the agent drafted and then refused
    to send on its own, ordered by money at stake. It has done the work — gathered the
    invoices, written the message, stated its reasoning — and stopped.</p>
    <div class="cards">${card('Items', held.length,'awaiting a person')}
      ${card('Referenced', money0(held.reduce((s,a)=>s+a.amount,0)),'total across the queue')}</div>`
    + (held.length?held.map(actionHTML).join(''):'<div class="empty">Queue empty.</div>');
})();

/* ------------------------------------------------------------------- inbox */
(function(){
  P('inbox').innerHTML = `<p class="note">All ${D.replies.length} inbound replies: the raw
    message, what the agent read it as and on what words, what it changed, and whether the
    agent was allowed to act on it alone. Inbound email is untrusted input — nothing here
    changes a contact record or releases a document on its own.</p>` +
    D.replies.map(r=>{
      const eff = r.effects.map(e=>`<span class="pill tag">${esc(e)}</span>`).join(' ');
      return `<div class="act ${r.human?'HELD_FOR_SIGNOFF':'AUTO_SEND'}">
        <div class="top"><span class="dt">${r.date}</span>
          <span class="pill ${r.human?'HELD_FOR_SIGNOFF':'AUTO_SEND'}">${r.human?'HUMAN REQUIRED':'AGENT HANDLED'}</span>
          <span class="pill tag">${esc(r.ref)}</span>
          <span class="sj">${esc(r.label)}</span></div>
        <div class="meta">from <span class="mono">${esc(r.sender)}</span>
          ${r.known?'':'<span class="pill HIGH">sender not in contacts</span>'} ·
          ${esc(r.cid)} · ${r.inv.length?`<span class="mono">${r.inv.join(', ')}</span>`:'no invoice reference'}
          ${r.unknown.length?` · <span class="pill HIGH">not in ledger: ${r.unknown.join(', ')}</span>`:''}</div>
        <div class="meta">matched on <code>${esc(r.matched)}</code> — ${esc(r.rule)} · ${esc(r.attribution)}</div>
        <div class="why">${esc(r.summary)}</div>
        ${r.task?`<div class="why"><strong>Action required:</strong> ${esc(r.task)}</div>`:''}
        <div style="margin-top:7px">${eff}
          ${r.pause?`<span class="pill tag">paused to ${r.pause}</span>`:''}
          ${r.promise?`<span class="pill tag">promised ${r.promise}</span>`:''}</div>
        <details><summary>Original message</summary><pre>${esc(r.raw)}</pre></details>
      </div>`;
    }).join('');
})();

/* -------------------------------------------------------------------- risk */
(function(){
  const open=D.risk.reduce((s,r)=>s+r.out,0), at=D.risk.reduce((s,r)=>s+r.atrisk,0);
  const rows = D.risk.map(r=>`
    <div class="act ${r.band==='HIGH'?'HELD_FOR_SIGNOFF':r.band==='MEDIUM'?'SUPPRESSED':'AUTO_SEND'}">
      <div class="top"><span class="mono">${r.inv}</span>
        <span class="pill ${r.band}">${r.band} ${r.score}/100</span>
        <span class="sj">${money(r.out)}</span>
        <span class="dt">${r.cid} ${esc(r.cname)}</span></div>
      <div class="meta">due ${r.due} · ${r.dtd<0?`<strong>${-r.dtd} days overdue</strong>`:`due in ${r.dtd} days`}
        · expected at risk ${money(r.atrisk)}
        · ${r.pred?`expected payment ${r.pred} (${r.predlate>=0?'+':''}${r.predlate}d)`
                  :`<strong>not forecastable — ${esc((r.blocked||'').replace(/_/g,' ').toLowerCase())}</strong>`}</div>
      <ul class="why">${r.why.map(w=>`<li>${esc(w)}</li>`).join('')}</ul>
      ${r.against.length?`<div class="why"><strong>Against that:</strong><ul class="why">
        ${r.against.map(w=>`<li>${esc(w)}</li>`).join('')}</ul></div>`:''}
    </div>`).join('');
  P('risk').innerHTML = `<p class="note"><strong>Score</strong> is how likely this invoice
    is to go late. <strong>Expected at risk</strong> is that likelihood applied to the money,
    and it is what the list is ordered by — the two answer different questions, and on this
    ledger they diverge sharply. Ardley's invoices are the most certain to be late on the
    whole book and among the least worth anyone's morning.</p>
    <div class="cards">
      ${card('Open', D.risk.length, money0(open)+' outstanding')}
      ${card('Expected late', money0(at), ((at/open)*100).toFixed(0)+'% of the book')}
      ${card('High', D.risk.filter(r=>r.band==='HIGH').length, money0(D.risk.filter(r=>r.band==='HIGH').reduce((s,r)=>s+r.out,0)))}
      ${card('Medium', D.risk.filter(r=>r.band==='MEDIUM').length, money0(D.risk.filter(r=>r.band==='MEDIUM').reduce((s,r)=>s+r.out,0)))}
      ${card('Low', D.risk.filter(r=>r.band==='LOW').length, money0(D.risk.filter(r=>r.band==='LOW').reduce((s,r)=>s+r.out,0)))}
    </div>` + rows;
})();

/* --------------------------------------------------------------- customers */
(function(){
  function spark(series){
    if(!series.length) return '<div class="empty">no settled history</div>';
    const w=560,h=52,pad=3, xs=(i)=>pad+i*(w-2*pad)/Math.max(series.length-1,1);
    const vals=series.map(s=>s.late), lo=Math.min(0,...vals), hi=Math.max(1,...vals);
    const y=(v)=>h-pad-((v-lo)/(hi-lo))*(h-2*pad);
    const pts=series.map((s,i)=>`${xs(i).toFixed(1)},${y(s.late).toFixed(1)}`).join(' ');
    const zero=y(0);
    return `<svg class="spark" viewBox="0 0 ${w} ${h}" preserveAspectRatio="none">
      <line x1="0" y1="${zero}" x2="${w}" y2="${zero}" stroke="var(--line)" stroke-width="1"/>
      <polyline points="${pts}" fill="none" stroke="var(--accent)" stroke-width="1.5"/>
      ${series.map((s,i)=>`<circle cx="${xs(i).toFixed(1)}" cy="${y(s.late).toFixed(1)}" r="1.9"
        fill="${s.late>0?'var(--high)':'var(--low)'}"/>`).join('')}
    </svg><div class="legend"><span>${series[0].d}</span><span style="margin-left:auto">
      ${series[series.length-1].d} · above the line = paid late</span></div>`;
  }
  P('customers').innerHTML = `<p class="note">What the agent believes about each account as
    of ${S.as_of}, and why. The <em>latitude</em> column is how many days of lateness the
    policy treats as this customer's normal before the ladder starts moving — it is drawn
    from their own recent history, and revoked entirely when that history is getting worse.</p>
    <div class="box"><table><thead><tr><th>Account</th><th>Terms</th><th class="n">Normally</th>
      <th class="n">Latitude</th><th>Direction</th><th class="n">Open</th>
      <th class="n">At risk</th><th class="n">Emails sent</th><th>Flags</th></tr></thead><tbody>
      ${D.customers.map(c=>`<tr>
        <td>${c.cid} ${esc(c.name)}</td><td>${esc(c.terms)}</td>
        <td class="n">${c.median>=0?'+':''}${c.median.toFixed(0)}d</td>
        <td class="n">${c.baseline}d</td>
        <td>${c.deteriorating?`<span class="pill HIGH">worse ${c.trend>=0?'+':''}${c.trend.toFixed(0)}d</span>`
            :c.improving?`<span class="pill LOW">better ${c.trend.toFixed(0)}d</span>`:'<span style="color:var(--muted)">stable</span>'}</td>
        <td class="n">${money0(c.open_amt)}</td><td class="n">${money0(c.at_risk)}</td>
        <td class="n">${c.emails}</td>
        <td>${[c.frozen?`<span class="pill HIGH">frozen</span>`:'',
               c.bounced.length?`<span class="pill MEDIUM">bounced</span>`:'',
               c.pending_change?`<span class="pill MEDIUM">contact change pending</span>`:'',
               c.splits?`<span class="pill tag">instalments</span>`:''].join(' ')}</td>
      </tr>`).join('')}
    </tbody></table></div>
    ${D.customers.map(c=>`<div class="box"><h3>${c.cid} ${esc(c.name)} — ${esc(c.terms)}</h3>
      <div class="split"><div>
        <dl class="kv">
          <dt>Recent median</dt><dd>${c.median>=0?'+':''}${c.median.toFixed(1)} days vs due</dd>
          <dt>Lifetime median</dt><dd>${c.lifetime>=0?'+':''}${c.lifetime.toFixed(1)} days vs due</dd>
          <dt>Latitude granted</dt><dd>${c.baseline} days</dd>
          <dt>Settled invoices</dt><dd>${c.settled}</dd>
          <dt>Median invoice</dt><dd>${money0(c.medamt)}</dd>
          <dt>Open</dt><dd>${c.open_n} · ${money0(c.open_amt)}</dd>
          <dt>Emails sent</dt><dd>${c.emails} over ${S.days} days</dd>
          ${c.frozen?`<dt>Frozen</dt><dd>${esc(c.frozen.replace(/_/g,' ').toLowerCase())} on ${c.frozen_on}</dd>`:''}
          ${c.bounced.length?`<dt>Suppressed</dt><dd class="mono">${c.bounced.join(', ')}</dd>`:''}
          ${c.pending_change?`<dt>Change proposed</dt><dd class="mono">${esc(c.pending_change)} — unverified</dd>`:''}
        </dl></div>
        <div>${spark(c.series)}</div></div>
      <table style="margin-top:12px"><thead><tr><th>Role</th><th>Name</th><th>Email</th><th>Side</th></tr></thead><tbody>
        ${c.contacts.map(x=>`<tr><td><code>${x.role}</code></td><td>${esc(x.name)}</td>
          <td class="mono">${esc(x.email)}${c.bounced.includes(x.email)?' <span class="pill HIGH">bounced</span>':''}</td>
          <td>${x.side}</td></tr>`).join('')}
      </tbody></table></div>`).join('')}`;
})();

/* ------------------------------------------------------------------ policy */
(function(){
  const p=D.policy;
  const tbl=(o)=>`<table><tbody>${Object.entries(o).map(([k,v])=>
    `<tr><td><code>${k}</code></td><td class="n">${Array.isArray(v)?esc(JSON.stringify(v)):esc(v)}</td></tr>`).join('')}</tbody></table>`;
  P('policy').innerHTML = `<p class="note">Everything below is read from
    <code>policy.toml</code> at run time. Change a number there and the whole 18-month
    replay changes with it — no code is touched.</p>
    <div class="box"><h3>Escalation ladder</h3>
      <table><thead><tr><th>Step</th><th class="n">Offset</th><th>Recipient</th>
        <th>Shifted by habit</th><th>Unattended</th><th class="n">Min amount</th>
        <th class="n">Only if late by</th><th>Tone</th></tr></thead><tbody>
      ${p.ladder.map(s=>`<tr><td><code>${s.name}</code></td>
        <td class="n">${s.offset>=0?'+':''}${s.offset}d</td>
        <td>${s.recipient}${['sales_owner','collections'].includes(s.recipient)?' <span class="pill tag">internal</span>':''}</td>
        <td>${s.behavioural?'yes':'—'}</td>
        <td>${s.auto?'<span class="pill AUTO_SEND">yes</span>':'<span class="pill HELD_FOR_SIGNOFF">never</span>'}</td>
        <td class="n">${money0(s.min_amount)}</td>
        <td class="n">${s.gate?s.gate+'d':'—'}</td><td>${s.tone}</td></tr>`).join('')}
      </tbody></table></div>
    <div class="split">
      <div class="box"><h3>Economics</h3>${tbl(p.economics)}</div>
      <div class="box"><h3>Cadence</h3>${tbl(p.cadence)}</div>
      <div class="box"><h3>Guardrails</h3>${tbl(p.guardrails)}</div>
      <div class="box"><h3>Behaviour model</h3>${tbl(p.behaviour)}</div>
      <div class="box"><h3>Reply handling</h3>${tbl(p.replies)}</div>
      <div class="box"><h3>Risk weights</h3>${tbl(p.risk)}</div>
    </div>`;
})();
</script></body></html>
"""
