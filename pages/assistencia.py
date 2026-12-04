from ui import link_page

results = [
    {
        "title": "Assistência Técnica",
        "url": "pages/redi.py",
        "description": (
            "Apresenta a gestão de pedidos pendentes e dashboard para análise"
        ),
    },
        {
        "title": "Controle de Inventário",
        "url": "http://192.168.0.22:8503/?filial=0301",
        "description": (
            "Painel que substitui o BI de inventário, atualiza a contabilização de endereços e apresenta informações de inventário por filial."
        ),
    },
]

link_page("Assistência Técnica", "🔧", results)
