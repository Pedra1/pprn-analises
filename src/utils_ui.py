"""
Utilitários compartilhados de renderização e performance para Streamlit.
"""

import streamlit as st


def render_html_embed(html: str, height: int = 600, scrolling: bool = True) -> None:
    """
    Renderiza HTML/JS em iframe usando `st.iframe` (Streamlit recente)
    com fallback para `st.components.v1.html` em versões anteriores.
    """
    if hasattr(st, "iframe"):
        st.iframe(html, height=height)
    else:
        import streamlit.components.v1 as components

        components.html(html, height=height, scrolling=scrolling)


def safe_fragment(func):
    """Aplica `st.fragment` quando disponível na versão do Streamlit."""
    if hasattr(st, "fragment"):
        return st.fragment(func)
    return func
