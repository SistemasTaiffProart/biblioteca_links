import streamlit as st


results = [
    {
        "title": "Cockpit",
        "url": "https://192.168.0.22:8443/login",
        "description": (
            "Painel que substitui o Tableau da Taiff, apresenta informações de diversos setores"
        ),
    },
]

st.markdown(
    """
    <style>
    div[class*="st-key-geral-result-"] {
        gap: 0.75rem;
    }
    div[class*="st-key-geral-result-"] p {
        margin: 0;
        text-align: left !important;
    }
    div[class*="st-key-geral-result-"] [data-testid="stCaptionContainer"] {
        margin-bottom: 0.25rem !important;
    }
    div[class*="st-key-geral-result-"] a {
        justify-content: flex-start;
        gap: 1rem;
    }
    div[class*="st-key-geral-result-"] a p {
        font-size: 1.15rem;
        font-weight: 600;
        gap: 1rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Geral")

for index, result in enumerate(results):
    with st.container(border=True, key=f"geral-result-{index}"):
        st.page_link(result["url"], label=result["title"])
        st.caption(result["url"])
        st.write(result["description"])
