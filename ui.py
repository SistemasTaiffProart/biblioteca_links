"""Estilo e componentes visuais compartilhados da Biblioteca de links."""

from html import escape
from urllib.parse import urlparse

import streamlit as st

INK = "#1E1E1E"
MUTED = "#6B6B66"
BORDER = "#E4E4DF"
SURFACE = "#FFFFFF"

_CSS = f"""
<style>
/* ---------- Layout geral ---------- */
[data-testid="stMainBlockContainer"], .block-container {{
    padding-top: 2.5rem;
    padding-bottom: 4rem;
    max-width: 1180px;
}}
[data-testid="stHeader"] {{
    background: transparent;
}}
[data-testid="stSidebar"] {{
    border-right: 1px solid {BORDER};
}}
[data-testid="stSidebarNav"] a {{
    border-radius: 10px;
}}

/* ---------- Cabeçalho das páginas ---------- */
.lib-hero {{
    display: flex;
    align-items: center;
    gap: 1.1rem;
    margin-bottom: 1.75rem;
}}
.lib-hero__icon {{
    flex: none;
    display: grid;
    place-items: center;
    width: 3.5rem;
    height: 3.5rem;
    border-radius: 16px;
    background: {SURFACE};
    border: 1px solid {BORDER};
    font-size: 1.75rem;
    box-shadow: 0 1px 2px rgba(0, 0, 0, .04);
}}
.lib-hero__title {{
    margin: 0;
    font-size: 2.1rem;
    font-weight: 700;
    line-height: 1.15;
    letter-spacing: -0.01em;
    color: {INK};
}}
.lib-hero__subtitle {{
    margin: .3rem 0 0;
    color: {MUTED};
    font-size: 1rem;
}}

.lib-note {{
    display: flex;
    gap: .6rem;
    align-items: flex-start;
    padding: .8rem 1rem;
    margin: -0.5rem 0 2rem;
    border-radius: 12px;
    background: #FFF8E6;
    border: 1px solid #F1E2B5;
    color: #5C4A12;
    font-size: .92rem;
    line-height: 1.45;
}}

/* ---------- Cartões clicáveis (base) ---------- */
div[class*="st-key-lib-card-"] {{
    position: relative;
    background: {SURFACE};
    border: 1px solid {BORDER};
    border-radius: 16px;
    box-shadow: 0 1px 2px rgba(0, 0, 0, .04);
    transition: transform .18s ease, box-shadow .18s ease, border-color .18s ease;
}}
div[class*="st-key-lib-card-"]:hover {{
    transform: translateY(-3px);
    border-color: {INK};
    box-shadow: 0 12px 28px rgba(0, 0, 0, .08);
}}
/* O link ocupa o cartão inteiro */
div[class*="st-key-lib-card-"] a::after {{
    content: "";
    position: absolute;
    inset: 0;
    border-radius: 16px;
}}
div[class*="st-key-lib-card-"] a,
div[class*="st-key-lib-card-"] a:hover {{
    background: transparent !important;
    text-decoration: none;
}}

/* ---------- Cartões de seção (página inicial) ---------- */
div[class*="st-key-lib-card-home-"] {{
    aspect-ratio: 4 / 3;
    justify-content: center;
    padding: 1rem;
}}
div[class*="st-key-lib-card-home-"] [data-testid="stElementContainer"],
div[class*="st-key-lib-card-home-"] [data-testid="stPageLink"],
div[class*="st-key-lib-card-home-"] [data-testid="stPageLink"] > div {{
    width: 100% !important;
    display: flex;
    justify-content: center;
}}
div[class*="st-key-lib-card-home-"] a span,
div[class*="st-key-lib-card-home-"] [data-testid="stMarkdownContainer"] {{
    display: flex;
    justify-content: center;
    text-align: center;
    max-width: 100%;
    white-space: normal !important;
    overflow: visible !important;
    text-overflow: clip !important;
}}
div[class*="st-key-lib-card-home-"] a p {{
    white-space: normal !important;
    overflow: visible !important;
    overflow-wrap: break-word;
    line-height: 1.25;
    margin: 0;
}}
div[class*="st-key-lib-card-home-"] a {{
    flex-direction: column;
    justify-content: center;
    align-items: center;
    gap: .6rem;
    width: 100%;
}}
div[class*="st-key-lib-card-home-"] a span:first-child {{
    font-size: 2.4rem;
    line-height: 1;
    width: auto;
    height: auto;
}}
div[class*="st-key-lib-card-home-"] a p {{
    font-size: 1.1rem;
    font-weight: 600;
    text-align: center;
    color: {INK};
}}

/* ---------- Cartões de link (páginas de setor) ---------- */
div[class*="st-key-lib-card-link-"] {{
    padding: 1.25rem 1.35rem 1.15rem;
    gap: .55rem;
    min-height: 100%;
}}
div[class*="st-key-lib-card-link-"] a {{
    padding: 0;
    justify-content: flex-start;
}}
div[class*="st-key-lib-card-link-"] a p {{
    margin: 0;
    font-size: 1.15rem;
    font-weight: 650;
    color: {INK};
}}
div[class*="st-key-lib-card-link-"] a p::after {{
    content: "  ↗";
    color: {MUTED};
    transition: color .18s ease;
}}
div[class*="st-key-lib-card-link-"]:hover a p::after {{
    color: {INK};
}}
.lib-link-desc {{
    margin: 0;
    color: #3D3D3A;
    font-size: .95rem;
    line-height: 1.5;
}}
.lib-link-url {{
    display: inline-block;
    max-width: 100%;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
    margin-top: .25rem;
    padding: .2rem .55rem;
    border-radius: 999px;
    background: #F2F2EE;
    color: {MUTED};
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: .75rem;
}}

/* ---------- Estado vazio ---------- */
.lib-empty {{
    text-align: center;
    padding: 3.5rem 1.5rem;
    border: 1.5px dashed #D6D6D0;
    border-radius: 18px;
    background: rgba(255, 255, 255, .6);
    color: {MUTED};
}}

.lib-empty__title {{
    margin: 0 0 .25rem;
    font-size: 1.15rem;
    font-weight: 600;
    color: {INK};
}}
.lib-empty__text {{
    margin: 0;
    font-size: .95rem;
}}
</style>
"""


def inject_css() -> None:
    st.html(_CSS)


def page_header(title: str, icon: str, subtitle: str | None = None) -> None:
    subtitle_html = (
        f'<p class="lib-hero__subtitle">{escape(subtitle)}</p>' if subtitle else ""
    )
    st.html(
        f"""
        <div class="lib-hero">
            <div class="lib-hero__icon">{icon}</div>
            <div>
                <h1 class="lib-hero__title">{escape(title)}</h1>
                {subtitle_html}
            </div>
        </div>
        """
    )


def note(text: str, icon: str = "ℹ️") -> None:
    st.html(f'<div class="lib-note"><span>{icon}</span><span>{escape(text)}</span></div>')


def empty_state(title: str, text: str, icon: str = "🗂️") -> None:
    st.html(
        f"""
        <div class="lib-empty">
            <p class="lib-empty__title">{escape(title)}</p>
            <p class="lib-empty__text">{escape(text)}</p>
        </div>
        """
    )


def _display_url(url: str) -> str:
    parsed = urlparse(url)
    if not parsed.scheme:
        return "Página interna"
    return f"{parsed.netloc}{parsed.path.rstrip('/')}" or url


def link_page(title: str, icon: str, results: list[dict], columns: int = 3) -> None:
    """Renderiza uma página de setor com seus links em cartões."""
    total = len(results)
    subtitle = f"{total} link disponível" if total == 1 else f"{total} links disponíveis"
    page_header(title, icon, subtitle if total else None)

    if not total:
        empty_state(
            "Nenhum painel disponível no momento",
            f"Os links de {title} aparecerão aqui assim que forem cadastrados.",
            icon,
        )
        return

    cols = st.columns(columns, gap="medium")
    for index, result in enumerate(results):
        with cols[index % columns]:
            with st.container(key=f"lib-card-link-{index}"):
                st.page_link(result["url"], label=result["title"])
                st.html(f'<p class="lib-link-desc">{escape(result["description"])}</p>')
                st.html(f'<span class="lib-link-url">{escape(_display_url(result["url"]))}</span>')
