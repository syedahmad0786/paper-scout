"""Paper Scout CLI.

Usage:
    python cli.py "LLM agents for software engineering"
    python cli.py "single-cell RNA batch correction" --papers 15
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

import typer
from rich.console import Console

from paperscout.arxiv import search
from paperscout.digest import build_digest
from paperscout.topicmap import build_topic_map

app = typer.Typer(add_completion=False)
console = Console()


@app.command()
def scout(
    topic: str = typer.Argument(..., help="Research topic to scout"),
    papers: int = typer.Option(12, help="How many recent papers to pull"),
    out_dir: Path = typer.Option(Path("reports"), help="Output directory"),
) -> None:
    """Pull recent arXiv papers on TOPIC → digest.md + topic_map.html."""
    with console.status(f"Searching arXiv for '{topic}'..."):
        found = search(topic, max_results=papers)
    if not found:
        console.print("[red]No papers found — try a broader topic.[/red]")
        raise typer.Exit(1)
    console.print(f"Found [cyan]{len(found)}[/cyan] papers "
                  f"({found[-1].published} → {found[0].published})")

    with console.status("LLM writing the digest..."):
        digest = build_digest(topic, found)

    out_dir.mkdir(parents=True, exist_ok=True)
    slug = "".join(c if c.isalnum() else "_" for c in topic.lower())[:40]
    md_path = out_dir / f"{slug}.md"
    md_path.write_text(digest, encoding="utf-8")

    map_path = build_topic_map(found, out_dir / f"{slug}_map.html")

    console.print(f"[bold green]Digest →[/bold green] {md_path}")
    console.print(f"[bold green]Topic map →[/bold green] {map_path}")


if __name__ == "__main__":
    app()
