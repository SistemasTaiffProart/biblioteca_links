import streamlit as st
from pathlib import Path

from ui import inject_css, note, page_header

st.set_page_config (
    page_title="Biblioteca de links",
    page_icon=":books:",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_css()

logo_path = Path(__file__).resolve().parent / "imagem" / "logo-taiff.png"
st.logo(str(logo_path), size="large")

cards = [
    ("ADM Vendas", st.Page("pages/adm_vendas.py", title="ADM Vendas", icon="📊"), "📊"),
    ("Assistência Técnica", st.Page("pages/assistencia.py", title="Assistência Técnica", icon="🔧"), "🔧"),
    ("Compras", st.Page("pages/compras.py", title="Compras", icon="🛒"), "🛒"),
    ("Contabilidade", st.Page("pages/contabilidade.py", title="Contabilidade", icon="💰"), "💰"),
    ("Controladoria", st.Page("pages/controladoria.py", title="Controladoria", icon="📈"), "📈"),
    ("Financeiro", st.Page("pages/financeiro.py", title="Financeiro", icon="💵"), "💵"),
    ("Geral", st.Page("pages/geral.py", title="Geral", icon="📁"), "📁"),
    ("Marketing", st.Page("pages/mkt.py", title="Marketing", icon="📣"), "📣"),
    ("Recursos Humanos", st.Page("pages/rh.py", title="Recursos Humanos", icon="👥"), "👥"),
    ("Varginha", st.Page("pages/varginha.py", title="Varginha", icon="👽"), "👽"),
    ("CD Extrema", st.Page("pages/extrema.py", title="CD Extrema", icon="🏭"), "🏭"),
]

def home():
    page_header(
        "Biblioteca de links",
        "📚",
        "Acesse rapidamente os painéis e sistemas de cada setor.",
    )
    note(
        "Alguns links podem não funcionar fora da rede interna da Taiff "
        "e podem exigir autenticação para acesso."
    )
    columns = st.columns(5, gap="medium")
    for index, (label, page, icon) in enumerate(cards):
        with columns[index % len(columns)]:
            with st.container(key=f"lib-card-home-{index}"):
                st.page_link(page, label=label, icon=icon)


navigation_pages = [
    st.Page(home, title="Biblioteca de links", icon="📚", default=True),
    *(page for _, page, _ in cards),
    st.Page("pages/redi.py", title="REDI", visibility="hidden"),
]
current_page = st.navigation(navigation_pages)
current_page.run()

