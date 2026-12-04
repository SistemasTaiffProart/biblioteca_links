# 📚 Biblioteca de links — Taiff

Portal interno em [Streamlit](https://streamlit.io) que reúne, por setor, os links para painéis, BIs e sistemas da Taiff.

> Alguns links só funcionam dentro da rede interna da Taiff e podem exigir autenticação.

## Estrutura

```
streamlit_lib/
├── app.py                  # Ponto de entrada: página inicial e navegação
├── ui.py                   # Estilo (CSS) e componentes visuais compartilhados
├── pages/                  # Uma página por setor
│   ├── adm_vendas.py
│   ├── assistencia.py
│   ├── ...
│   └── redi.py             # Página oculta de "link ainda não disponível"
├── imagem/
│   └── logo-taiff.png      # Logo exibido na barra lateral
└── .streamlit/
    └── config.toml         # Tema (cores, fonte, bordas)
```

## Como executar

Requer Python 3.10 ou superior.

```powershell
python -m venv .venv
```

```powershell
.venv\Scripts\Activate.ps1
```

```powershell
pip install streamlit
```

```powershell
streamlit run app.py
```

O app abre em `http://localhost:8501`.

> Alterações em `ui.py` podem exigir reiniciar o `streamlit run` para serem aplicadas, pois o módulo fica em cache.

## Adicionar um link a um setor

Abra a página do setor em `pages/` e inclua um item na lista `results`:

```python
from ui import link_page

results = [
    {
        "title": "Nome do painel",
        "url": "http://192.168.0.22:8505",
        "description": "O que o painel apresenta.",
    },
]

link_page("ADM Vendas", "📊", results)
```

- `url` pode ser um endereço externo (abre em nova aba) ou uma página interna, como `"pages/redi.py"`.
- Se a lista estiver vazia, a página mostra automaticamente o aviso "Nenhum painel disponível no momento".

## Adicionar um novo setor

1. Crie `pages/novo_setor.py` seguindo o modelo acima.
2. Em `app.py`, inclua o setor na lista `cards`:

   ```python
   ("Novo Setor", st.Page("pages/novo_setor.py", title="Novo Setor", icon="🏢"), "🏢"),
   ```

O setor aparece na barra lateral e como cartão na página inicial.

## Aparência

- **Tema:** cores, fonte e bordas ficam em `.streamlit/config.toml`.
- **Componentes e CSS:** ficam em `ui.py`:
  - `page_header`: cabeçalho com ícone, título e subtítulo;
  - `note`: faixa de aviso;
  - `empty_state`: aviso de página sem conteúdo;
  - `link_page`: página completa de um setor, com os links em cartões.
