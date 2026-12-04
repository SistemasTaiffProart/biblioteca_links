from ui import link_page

results = [
    {
        "title": "Interface ADM-Vendas",
        "url": "http://192.168.0.22:8505",
        "description": (
            "Apresenta os dados de faturamento mês a mês e compara o desempenho "
            "dos representantes de vendas."
        ),
    },
    {
        "title": "Gestão de Pedidos",
        "url": "http://192.168.0.22:8502/",
        "description": "Apresenta a gestão de pedidos em aberto",
    },
]

link_page("ADM Vendas", "📊", results)
