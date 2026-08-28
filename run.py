#!/usr/bin/env python3
"""Collections agent — single entry point.

    python run.py                 replay the full history and write ./out
    python run.py --serve         ...then open the dashboard in a browser
    python tests.py               run the invariant checks

Requires Python 3.11 or newer. No third-party packages.

Nothing here sends email. There is no SMTP client in this repository and no
network call anywhere in it. Every message the agent decides on is written to
disk.
"""
from __future__ import annotations

import argparse
import sys
import webbrowser
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from agent import __version__
from agent.config import PolicyError, load_policy
from agent.dashboard import write_dashboard
from agent.engine import CollectionsAgent
from agent.ledger import DataError, Ledger
from agent.reporting import (
    summarise,
    write_ledger_exceptions,
    write_replay_jsonl,
    write_replay_log,
    write_reply_register,
    write_review_queue,
    write_risk_report,
)
from agent.risk import assess
from agent.templates import money

MIN_PYTHON = (3, 11)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(
        prog="run.py",
        description="Replay the collections agent across the full invoice "
                    "history and write a dry-run log. Sends nothing.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p.add_argument("--data", type=Path, default=ROOT / "data",
                   help="directory holding the CSVs and inbound_replies/ "
                        "(default: ./data)")
    p.add_argument("--policy", type=Path, default=ROOT / "policy.toml",
                   help="escalation policy file (default: ./policy.toml)")
    p.add_argument("--out", type=Path, default=ROOT / "out",
                   help="output directory (default: ./out)")
    p.add_argument("--as-of", type=date.fromisoformat, default=None,
                   metavar="YYYY-MM-DD",
                   help="override the ledger date from policy.toml")
    p.add_argument("--serve", nargs="?", const=8000, type=int, metavar="PORT",
                   help="serve the dashboard locally and open a browser "
                        "(default port 8000)")
    p.add_argument("--no-dashboard", action="store_true",
                   help="skip generating dashboard.html")
    p.add_argument("--quiet", action="store_true", help="suppress progress output")
    return p.parse_args(argv)


def serve(out_dir: Path, port: int) -> None:
    import http.server
    import socketserver

    class Handler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *a, **kw):
            super().__init__(*a, directory=str(out_dir), **kw)

        def log_message(self, *a):    # keep the console clean
            pass

    for candidate in range(port, port + 20):
        try:
            with socketserver.TCPServer(("127.0.0.1", candidate), Handler) as httpd:
                url = f"http://127.0.0.1:{candidate}/dashboard.html"
                print(f"\n  Dashboard: {url}")
                print("  Ctrl-C to stop.\n")
                try:
                    webbrowser.open(url)
                except Exception:
                    pass
                httpd.serve_forever()
        except OSError:
            continue
        except KeyboardInterrupt:
            print("\n  stopped.")
            return
    print(f"could not bind a port in {port}-{port + 19}", file=sys.stderr)


def main(argv: list[str] | None = None) -> int:
    if sys.version_info < MIN_PYTHON:
        print(f"Python {MIN_PYTHON[0]}.{MIN_PYTHON[1]}+ required "
              f"(tomllib); running {sys.version.split()[0]}", file=sys.stderr)
        return 2

    args = parse_args(argv)
    say = (lambda *a: None) if args.quiet else print

    try:
        policy = load_policy(args.policy)
        if args.as_of:
            policy.as_of = args.as_of
        ledger = Ledger(args.data)
    except (PolicyError, DataError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    say(f"collections agent {__version__}")
    say(f"  policy   {args.policy.name} (v{policy.meta['policy_version']}, "
        f"{len(policy.ladder)} ladder steps)")
    say(f"  ledger   {len(ledger.invoices)} invoices, "
        f"{len(ledger.customers)} customers, {len(ledger.replies)} replies")
    say(f"  replay   {policy.replay_start} to {policy.as_of}")

    agent = CollectionsAgent(ledger, policy)
    agent.run()
    items = assess(ledger, policy, agent)
    s = summarise(agent, ledger, policy)

    args.out.mkdir(parents=True, exist_ok=True)
    write_replay_log(agent, ledger, policy, args.out / "replay_log.md")
    write_replay_jsonl(agent, args.out / "replay_log.jsonl")
    write_review_queue(agent, ledger, policy, args.out / "review_queue.md")
    write_risk_report(items, agent, ledger, policy, args.out / "risk_report.md")
    write_ledger_exceptions(ledger, policy, args.out / "ledger_exceptions.md")
    write_reply_register(agent, ledger, args.out / "reply_register.md")

    written = ["replay_log.md", "replay_log.jsonl", "review_queue.md",
               "risk_report.md", "ledger_exceptions.md", "reply_register.md"]
    if not args.no_dashboard:
        write_dashboard(agent, ledger, policy, items, args.out / "dashboard.html")
        written.append("dashboard.html")

    open_total = sum(i.outstanding for i in items)
    at_risk = sum(i.at_risk for i in items)
    high = [i for i in items if i.band == "HIGH"]

    say("")
    say(f"  {s['actions']} decisions over {s['days']} days")
    say(f"    {s['customer_emails']:>4} emails to customers, sent unattended")
    say(f"    {s['internal_emails']:>4} internal emails, sent unattended")
    say(f"    {s['held']:>4} held for human sign-off")
    say(f"    {s['suppressed']:>4} deliberately suppressed")
    say("")
    say(f"  {len(items)} open invoices, {money(open_total)} outstanding")
    say(f"    {money(at_risk)} expected to go late")
    say(f"    {len(high)} flagged HIGH risk "
        f"({money(sum(i.outstanding for i in high))})")
    say("")
    say(f"  written to {args.out}{chr(10)}    " + f"{chr(10)}    ".join(written))
    say("")
    say("  Nothing was sent. This is a dry run.")

    if args.serve is not None:
        if args.no_dashboard:
            print("  --serve needs the dashboard; drop --no-dashboard",
                  file=sys.stderr)
            return 1
        serve(args.out, args.serve)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
