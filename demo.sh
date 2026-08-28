#!/usr/bin/env bash
# Short, camera-friendly demonstrations of specific agent behaviour.
# Usage:  ./demo.sh <name>        (no name lists them)
set -euo pipefail
cd "$(dirname "$0")"
B=$'\033[1m'; D=$'\033[2m'; G=$'\033[32m'; Y=$'\033[33m'; R=$'\033[31m'; N=$'\033[0m'
hdr(){ printf "\n${B}%s${N}\n${D}%s${N}\n\n" "$1" "$2"; }

case "${1:-}" in

ardley)
  hdr "Ardley & Sons — the account we never email" \
      "Invoices \$245-\$420. Pays ~69 days late. Nine years of business."
  python3 - <<'PY'
import json
r=[json.loads(l) for l in open('out/replay_log.jsonl')]
c=[x for x in r if x['customer_id']=='C-05']
for x in c:
    col={'AUTO_SEND':'\033[32m','HELD_FOR_SIGNOFF':'\033[33m'}.get(x['disposition'],'')
    print(f"  {x['date']}  {col}{x['disposition']:<17}\033[0m {x['step']:<34} -> {x['tier']}")
mail=[x for x in c if x['kind']=='email']
print(f"\n  \033[1m{len(c)} decisions over 544 days. Emails to the customer: {len(mail)}.\033[0m")
print("  \033[2mThe balance is still owed - a person was told, five times. The customer was not.\033[0m")
PY
  ;;

ledger)
  hdr "The ledger lies" \
      "invoices.csv says open. payments.csv says otherwise. The customer says otherwise too."
  grep -A4 "INV-2231" data/invoices.csv | head -1 | sed 's/^/  invoices.csv:  /'
  grep "INV-2231" data/payments.csv     | sed 's/^/  payments.csv:  /'
  printf "\n  ${D}and reply 02, received 2026-08-19:${N}\n"
  sed -n '5,7p' data/inbound_replies/02_reply.txt | sed 's/^/  /'
  printf "\n  ${G}The agent derives state from payments.csv, so it stopped chasing on 11 August.${N}\n"
  ;;

replies)
  hdr "Two customers both say 'we already paid'" \
      "One is verifiable. One is not. They get different answers."
  python3 - <<'PY'
import json
r=[json.loads(l) for l in open('out/replay_log.jsonl')]
for ref,who in (('02_reply.txt','Northbrook  INV-2231'),('03_reply.txt','Cormack     INV-2087')):
    a=[x for x in r if x['triggered_by']=='reply:'+ref][0]
    col='\033[32m' if a['disposition']=='AUTO_SEND' else '\033[33m'
    print(f"  {ref}  {who}")
    print(f"    {col}{a['disposition']}\033[0m  {a['step']}")
    print(f"    \033[2m{a['reason'][:150]}...\033[0m\n")
PY
  ;;

escalation)
  hdr "A full escalation, Vantage Metalworks" \
      "They hit a bad patch Dec-Mar. Watch the ladder climb, then stop at the CEO."
  python3 - <<'PY'
import json
r=[json.loads(l) for l in open('out/replay_log.jsonl')]
for x in r:
    if x['customer_id']=='C-04' and x['date']>='2025-12-01' and x['kind'] in ('email','internal_email'):
        col='\033[32m' if x['disposition']=='AUTO_SEND' else '\033[33m'
        print(f"  {x['date']}  {col}{x['disposition']:<17}\033[0m {x['step']:<22} -> {x['tier']:<15} ${x['amount']:>10,.0f}")
print("\n  \033[2mThe CEO step is held for a person. It is never sent unattended, at any amount.\033[0m")
PY
  ;;

behaviour)
  hdr "What the agent believes about each customer" \
      "'Normally' is observed. 'Latitude' is what policy grants - revoked when they deteriorate."
  python3 - <<'PY'
import sys; sys.path.insert(0,'.')
from pathlib import Path
from agent.ledger import Ledger; from agent.config import load_policy
L=Ledger(Path('data')); P=load_policy(Path('policy.toml'))
print(f"  {'':5}{'customer':22}{'lifetime':>10}{'recent':>9}{'latitude':>10}  direction")
for c in sorted(L.customers):
    p=L.profile(c,P.as_of,P)
    d=('\033[31mDETERIORATING\033[0m' if p.deteriorating else
       '\033[32mimproving\033[0m'     if p.improving else '\033[2mstable\033[0m')
    print(f"  {c:5}{L.customers[c].name[:21]:22}{p.lifetime_median_days:>+9.0f}d"
          f"{p.raw_median_days:>+8.0f}d{p.baseline_days:>9}d  {d}")
PY
  ;;

*)
  printf "\n  ${B}demos${N}\n\n"
  printf "    ./demo.sh ardley       the account the agent refuses to email\n"
  printf "    ./demo.sh ledger       invoices.csv disagrees with payments.csv\n"
  printf "    ./demo.sh replies      verifiable vs unverifiable payment claims\n"
  printf "    ./demo.sh escalation   a full ladder climb, stopping at the CEO\n"
  printf "    ./demo.sh behaviour    per-customer profiles, lifetime vs recent\n\n"
  ;;
esac
