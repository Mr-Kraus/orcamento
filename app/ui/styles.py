import base64
from pathlib import Path
import streamlit as st

FIGURES_DIR = Path(__file__).resolve().parent / "figures"

# ==============================================================================
# DESIGN MESTRE - MK MÓVEIS (Preto e Laranja)
# ==============================================================================
DESIGN = {
    # Cores principais
    "cor_primaria": "#F26522",          # Laranja MK (botões principais, destaques)
    "cor_primaria_hover": "#D45215",    # Laranja escuro no hover
    "cor_primaria_foco": "rgba(242, 101, 34, 0.25)",
    "cor_preto": "#111111",             # Preto sólido (títulos e barra lateral)
    "cor_preto_suave": "#1E1E1E",       # Preto grafite (hover na sidebar)
    "cor_fundo": "#F4F4F5",             # Fundo da área de trabalho
    "cor_superficie": "#FFFFFF",        # Cartões, formulários e inputs
    "cor_texto": "#111111",             # Texto principal
    "cor_texto_suave": "#52525B",       # Legendas e rótulos
    "cor_texto_claro": "#F4F4F5",       # Texto sobre fundo preto (sidebar)
    "cor_borda": "#D4D4D8",             # Contorno padrão dos widgets

    # Tipografia
    "fonte_familia": "'Inter', 'Segoe UI', sans-serif",
    "fonte_google_url": "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap",

    # Bordas e Sombras
    "borda_raio": "8px",
    "borda_largura": "1px",
    "sombra_suave": "0 2px 8px rgba(0, 0, 0, 0.07)",
    "sombra_destaque": "0 6px 16px rgba(0, 0, 0, 0.14)",
}


def aplicar_estilos():
    """Injeta o CSS global baseado no dicionário DESIGN. Chame uma vez no main.py."""
    d = DESIGN

    css = f"""
    <style>
        @import url('{d["fonte_google_url"]}');

        /* --- Base e Fonte Global --- */
        html, body, [class*="css"], .stApp {{
            font-family: {d["fonte_familia"]};
            color: {d["cor_texto"]};
            background-color: {d["cor_fundo"]};
        }}

        h1, h2, h3 {{
            color: {d["cor_preto"]} !important;
            font-weight: 700 !important;
        }}

        /* --- Barra Lateral (Preto com detalhes em Laranja) --- */
        section[data-testid="stSidebar"] {{
            background-color: {d["cor_preto"]};
            border-right: 3px solid {d["cor_primaria"]};
            box-shadow: {d["sombra_destaque"]};
        }}

        section[data-testid="stSidebar"] * {{
            color: {d["cor_texto_claro"]};
        }}

        section[data-testid="stSidebar"] hr {{
            border-color: #2E2E2E;
        }}

        /* Botões dentro da barra lateral */
        section[data-testid="stSidebar"] .stButton > button {{
            background-color: {d["cor_preto_suave"]};
            border: 1px solid #333333;
            color: {d["cor_texto_claro"]};
        }}

        section[data-testid="stSidebar"] .stButton > button:hover {{
            border-color: {d["cor_primaria"]};
            color: {d["cor_primaria"]};
        }}

        /* --- Botões da Área Principal --- */
        .stButton > button,
        .stFormSubmitButton > button {{
            border-radius: {d["borda_raio"]};
            border: {d["borda_largura"]} solid {d["cor_borda"]};
            background-color: {d["cor_superficie"]};
            color: {d["cor_preto"]};
            font-weight: 600;
            box-shadow: {d["sombra_suave"]};
            transition: all 0.2s ease-in-out;
        }}

        .stButton > button:hover,
        .stFormSubmitButton > button:hover {{
            border-color: {d["cor_primaria"]};
            color: {d["cor_primaria"]};
            box-shadow: {d["sombra_destaque"]};
            transform: translateY(-1px);
        }}

        /* Botões Primários (Laranja) */
        .stButton > button[kind="primary"],
        .stFormSubmitButton > button[kind="primary"] {{
            background-color: {d["cor_primaria"]} !important;
            border-color: {d["cor_primaria"]} !important;
            color: #FFFFFF !important;
        }}

        .stButton > button[kind="primary"]:hover,
        .stFormSubmitButton > button[kind="primary"]:hover {{
            background-color: {d["cor_primaria_hover"]} !important;
            border-color: {d["cor_primaria_hover"]} !important;
            color: #FFFFFF !important;
        }}

        /* --- Inputs, Números e Selectbox --- */
        
        div[data-baseweb="input"] > div,
        div[data-baseweb="select"] > div,
        div[data-baseweb="textarea"] > div {{
            background-color: {d["cor_superficie"]} !important;
            border: {d["borda_largura"]} solid {d["cor_borda"]} !important;
            border-radius: {d["borda_raio"]} !important;
            box-shadow: inset 0 1px 2px rgba(0, 0, 0, 0.04);
        }}

        div[data-baseweb="input"] > div:focus-within,
        div[data-baseweb="select"] > div:focus-within {{
            border-color: {d["cor_primaria"]} !important;
            box-shadow: 0 0 0 2px {d["cor_primaria_foco"]} !important;
        }}

        /* --- Formulários (st.form) --- */
        div[data-testid="stForm"] {{
            background-color: {d["cor_superficie"]};
            border: {d["borda_largura"]} solid {d["cor_borda"]};
            border-top: 4px solid {d["cor_preto"]};
            border-radius: {d["borda_raio"]};
            padding: 20px;
            box-shadow: {d["sombra_suave"]};
        }}

        /* --- Cartões de Métrica (st.metric) --- */
        div[data-testid="stMetric"] {{
            background-color: {d["cor_superficie"]};
            border: {d["borda_largura"]} solid {d["cor_borda"]};
            border-left: 5px solid {d["cor_primaria"]};
            border-radius: {d["borda_raio"]};
            padding: 16px 20px;
            box-shadow: {d["sombra_suave"]};
        }}

        /* --- Abas (st.tabs) --- */
        button[data-baseweb="tab"] {{
            font-weight: 600;
            color: {d["cor_texto_suave"]};
        }}

        button[data-baseweb="tab"][aria-selected="true"] {{
            color: {d["cor_primaria"]} !important;
            border-bottom-color: {d["cor_primaria"]} !important;
        }}

        /* --- Tabelas / Dataframes --- */
        div[data-testid="stDataFrame"] {{
            border: {d["borda_largura"]} solid {d["cor_borda"]};
            border-radius: {d["borda_raio"]};
            overflow: hidden;
            box-shadow: {d["sombra_suave"]};
        }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)


# ==============================================================================
# GERENCIADOR DE IMAGENS VETORIZADAS (app/ui/figures/)
# ==============================================================================
def svg_para_html(nome_arquivo: str, largura: int = 28) -> str:
    """
    Lê um arquivo SVG de app/ui/figures/ e retorna a tag <img> em base64.
    Se o arquivo ainda não existir, retorna string vazia sem quebrar a tela.
    """
    caminho = FIGURES_DIR / nome_arquivo
    if not caminho.exists():
        return ""

    conteudo_b64 = base64.b64encode(caminho.read_bytes()).decode("utf-8")
    return (
        f'<img src="data:image/svg+xml;base64,{conteudo_b64}" '
        f'width="{largura}" style="vertical-align: middle; display: inline-block;" />'
    )


def exibir_logo(nome_arquivo: str = "logo.svg", largura: int = 160, centralizado: bool = True):
    """Exibe o logotipo vetorizado da MK Móveis."""
    img_html = svg_para_html(nome_arquivo, largura=largura)
    if not img_html:
        return

    alinhamento = "center" if centralizado else "left"
    st.markdown(
        f'<div style="text-align: {alinhamento}; margin-bottom: 12px;">{img_html}</div>',
        unsafe_allow_html=True,
    )


def cabecalho_pagina(titulo: str, subtitulo: str = "", icone_svg: str = ""):
    """Renderiza o cabeçalho padrão das telas com ícone SVG opcional."""
    d = DESIGN
    icone_html = svg_para_html(icone_svg, largura=32) if icone_svg else ""

    st.markdown(
        f"""
        <div style="
            background-color: {d['cor_superficie']};
            border: {d['borda_largura']} solid {d['cor_borda']};
            border-left: 6px solid {d['cor_primaria']};
            border-radius: {d['borda_raio']};
            padding: 16px 22px;
            margin-bottom: 20px;
            box-shadow: {d['sombra_suave']};
            display: flex;
            align-items: center;
            gap: 14px;
        ">
            {icone_html}
            <div>
                <h2 style="margin: 0; color: {d['cor_preto']}; line-height: 1.2;">{titulo}</h2>
                <p style="margin: 4px 0 0 0; color: {d['cor_texto_suave']}; font-size: 0.92rem;">
                    {subtitulo}
                </p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )