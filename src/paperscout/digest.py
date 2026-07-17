"""LLM digest: per-paper summaries + a cross-paper comparison table."""

from __future__ import annotations

import os

from langchain_core.messages import HumanMessage, SystemMessage

from .arxiv import Paper


def get_llm(temperature: float = 0.2):
    if os.getenv("GROQ_API_KEY"):
        from langchain_groq import ChatGroq

        return ChatGroq(
            model=os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
            temperature=temperature,
        )
    from langchain_ollama import ChatOllama

    return ChatOllama(
        model=os.getenv("OLLAMA_MODEL", "llama3.1"),
        temperature=temperature,
        num_ctx=int(os.getenv("OLLAMA_NUM_CTX", "8192")),
    )


SYSTEM = (
    "You are a research analyst writing for a technical but busy reader. "
    "Using ONLY the provided abstracts, produce Markdown with:\n"
    "## Field snapshot — 3 sentences on where this topic is heading\n"
    "## Papers — for each paper: '### [n] <title>' then two bullets: "
    "*Contribution* and *Why it matters*\n"
    "## Comparison — a Markdown table (paper | approach | data/eval | standout claim)\n"
    "## Open questions — 3 bullets\n"
    "Stay faithful to the abstracts; do not invent results or numbers."
)


def build_digest(topic: str, papers: list[Paper]) -> str:
    block = "\n\n".join(
        f"[{i}] {p.title}\nAuthors: {', '.join(p.authors[:4])}\n"
        f"Published: {p.published}\nAbstract: {p.summary}"
        for i, p in enumerate(papers, 1)
    )
    llm = get_llm()
    reply = llm.invoke(
        [
            SystemMessage(content=SYSTEM),
            HumanMessage(content=f"Topic: {topic}\n\n{block}"),
        ]
    )
    refs = "\n".join(
        f"- [{i}] [{p.title}]({p.url}) — {p.published}"
        for i, p in enumerate(papers, 1)
    )
    return f"# Paper Scout — {topic}\n\n{reply.content}\n\n## References\n\n{refs}\n"
