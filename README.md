# recon-cli

A Python command-line tool that automates nmap reconnaissance and writes a clean report.

> Only scan systems you own or are explicitly allowed to test: `scanme.nmap.org`, your own VMs, or OffSec/HackTheBox lab machines.

## Roadmap

| Version | Skill it adds | Done when |
| --- | --- | --- |
| v0.1 | Working script | `python recon.py <target>` prints open ports, services and versions |
| v0.2 | Real CLI | `argparse` flags, functions, friendly errors |
| v0.3 | Structure | Parse nmap XML into dataclasses, split into modules, type hints |
| v0.4 | Quality | `pytest` tests and `logging` |
| v0.5 | Packaging | `pyproject.toml`; `pip install .` gives a `recon` command |
| v1.0 | Professional | GitHub Actions runs tests + `ruff` on every push; Markdown report output; polished README |
