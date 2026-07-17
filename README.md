<p align="center"><img src="./assets/banner.svg" alt="paper-scout" width="1000"/></p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/arXiv-free_API-B31B1B?logo=arxiv&logoColor=white" alt="arXiv"/>
  <img src="https://img.shields.io/badge/Ollama-local_&_free-000000?logo=ollama&logoColor=white" alt="Ollama"/>
  <img src="https://img.shields.io/badge/Plotly-topic_map-3F4F75?logo=plotly&logoColor=white" alt="Plotly"/>
  <img src="https://img.shields.io/badge/License-MIT-green" alt="MIT"/>
</p>

> ✅ **Verified end-to-end** on Windows with local Ollama (`llama3.1`, `num_ctx=8192`) — every command below is from a real run.


**Paper Scout** turns a research topic into a briefing you can actually use:
it pulls the newest arXiv papers, has a local LLM write per-paper summaries
and a cross-paper comparison table, lists open questions, and renders an
interactive topic map of how the papers cluster across arXiv categories.

Staying current is a job; this compresses it to one command.

## Pipeline

```mermaid
flowchart LR
    T[topic] --> A[arXiv API<br/>newest N papers, keyless]
    A --> D[LLM digest<br/>summaries · comparison table · open questions]
    A --> M[Plotly topic map<br/>papers ↔ categories]
    D --> R[reports/topic.md]
    M --> H[reports/topic_map.html]

    style D stroke:#ffa657,stroke-width:2px
    style M stroke:#d2a8ff,stroke-width:2px
```

The digest is abstract-grounded with numbered references — every claim in the
comparison table traces to `[n]` → a clickable arXiv link.

## Quickstart

```bash
pip install -r requirements.txt
ollama pull llama3.1        # or set GROQ_API_KEY

python cli.py "LLM agents for software engineering"
```

```text
Found 12 papers (2026-05-30 → 2026-07-14)
Digest → reports/llm_agents_for_software_engineering.md
Topic map → reports/llm_agents_for_software_engineering_map.html
```

Real, unedited output from a verified run: [`examples/sample_report.md`](./examples/sample_report.md)

The Markdown digest contains: a 3-sentence field snapshot, contribution +
why-it-matters bullets per paper, an approach/eval comparison table, open
questions, and a full reference list.

## Configuration

| Variable | Default | Purpose |
|---|---|---|
| `OLLAMA_MODEL` | `llama3.1` | Local model (default provider) |
| `GROQ_API_KEY` | — | Switch to Groq free tier |

## Roadmap

- [ ] Full-text PDF ingestion for deeper digests (beyond abstracts)
- [ ] Weekly watch mode: re-run a saved topic and diff what's new
- [ ] Semantic Scholar citations layer on the topic map

---

<p align="center">Built by <a href="https://github.com/syedahmad0786">Ahmad Bukhari</a> — AI &amp; Automation Architect · <i>agentic systems that run real businesses, not just demos</i></p>
