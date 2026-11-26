# MEGANX / NEXUS CORE 0.2

> A testable, local agent-orchestration demonstration inspired by the December 2025 Nexus project.

```text
[ OK ] NEXUS :: CORE 0.2
[ OK ] PCRV :: PLAN > CRITIC > REPAIR > VALIDATE
[ OK ] MEMORY :: HOT / WARM / COLD
[ OK ] EXTERNAL ACTIONS :: 0
```

## Architecture

A deterministic fictional support-ticket workflow demonstrates planning, critique, repair, validation, a human-review gate, three illustrative memory tiers and a reproducible SHA-256 digest. Python standard library only. The HTTP API binds to loopback and exposes read-only fixture data.

- `nexus.py`: pure demonstration engine.
- `server.py`: local read-only JSON API.
- `tests/test_nexus.py`: regression checks.

## Run locally

Python 3.10 or newer. No credentials required.

```bash
python nexus.py
python -m unittest discover -s tests -v
python server.py
```

The companion [Nexus Sparrow Console](https://github.com/NOLAN3p/nexus-sparrow-console) provides a React terminal interface. Start this server first for live local API mode.

## Histórico / history

Inspired by [MEGANX-NEXUS-CORE](https://github.com/Zeluix/MEGANX-NEXUS-CORE), first published in December 2025, and [NEXUS-SPARROW-LITE](https://github.com/Zeluix/NEXUS-SPARROW-LITE-). This is a newly authored demonstration, not a verbatim migration. Original authorship and historical repositories remain intact.

## Scope and limitations

This is not an autonomous AI agent or MCP server. It does not call an LLM, execute shell commands, access personal files, persist user memory, automate external websites, or act on real tickets. Memory tiers are fictional records. The audit digest is reproducible, not a signed attestation. No claims of production readiness.

## Português

Demonstração de engenharia de agentes em Python, com fluxo PCRV, memória ilustrativa e validação. O painel React consome uma API local somente de leitura. Projetos originais preservados; este código é uma implementação nova para portfólio.

Licensing: no new open-source license selected for this implementation.
