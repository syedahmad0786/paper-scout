"""Interactive topic map: papers clustered by shared arXiv categories (Plotly)."""

from __future__ import annotations

from collections import Counter
from pathlib import Path

from .arxiv import Paper


def build_topic_map(papers: list[Paper], out: str | Path = "topic_map.html") -> Path:
    import plotly.graph_objects as go

    cats = Counter(c for p in papers for c in p.categories)
    top_cats = [c for c, _ in cats.most_common(8)]

    # simple bipartite layout: categories on the left, papers on the right
    cat_y = {c: i for i, c in enumerate(top_cats)}
    edges_x, edges_y = [], []
    for j, p in enumerate(papers):
        for c in p.categories:
            if c in cat_y:
                edges_x += [0, 1, None]
                edges_y += [cat_y[c], j * (len(top_cats) - 1) / max(len(papers) - 1, 1), None]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=edges_x, y=edges_y, mode="lines",
                             line=dict(color="#30363d", width=1), hoverinfo="skip"))
    fig.add_trace(go.Scatter(
        x=[0] * len(top_cats), y=list(cat_y.values()), mode="markers+text",
        text=top_cats, textposition="middle left",
        marker=dict(size=18, color="#1f6feb"), hoverinfo="text",
        textfont=dict(color="#79c0ff"),
    ))
    fig.add_trace(go.Scatter(
        x=[1] * len(papers),
        y=[j * (len(top_cats) - 1) / max(len(papers) - 1, 1) for j in range(len(papers))],
        mode="markers", marker=dict(size=12, color="#7ee787"),
        hovertext=[f"{p.title}<br>{p.published}" for p in papers], hoverinfo="text",
    ))
    fig.update_layout(
        title="Papers ↔ arXiv categories", showlegend=False,
        paper_bgcolor="#0d1117", plot_bgcolor="#0d1117",
        font=dict(color="#e6edf3", family="monospace"),
        xaxis=dict(visible=False, range=[-0.6, 1.3]), yaxis=dict(visible=False),
        margin=dict(l=20, r=20, t=60, b=20),
    )
    out = Path(out)
    fig.write_html(out, include_plotlyjs="cdn")
    return out
