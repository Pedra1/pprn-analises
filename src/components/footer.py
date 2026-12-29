"""
Componente de Rodapé Institucional, Créditos e Acurácia Oficial.
"""

import streamlit as st
from src.acuracia import obter_acuracia_site
from src.config import VISITANTES_UNICOS_TEXTO


def render_footer(metricas_acuracia=None):
    """Renderiza o rodapé com informações de transparência, créditos e métricas de acurácia."""
    if metricas_acuracia is None:
        metricas_acuracia = obter_acuracia_site()

    status = metricas_acuracia.get("status", "")
    acuracia_fmt = metricas_acuracia.get("acuracia_formatada", "98,3%")
    data_ref = metricas_acuracia.get("data_referencia", "")

    if status == "oficial_calculado":
        badge_html = f"""<span class="badge-pill" style="margin-bottom:0;">
            <i class="bi bi-check-circle-fill"></i> Acurácia Oficial: <strong>{acuracia_fmt}</strong> (18.769/18.945 • Confirmada em 17/11)
        </span>"""
    else:
        badge_html = """<span class="badge-pill-amber" style="margin-bottom:0;">
            <i class="bi bi-hourglass-split"></i> Acurácia Prévia: <strong>98,3%</strong> • Aguardando Listas de 04/11
        </span>"""

    st.markdown(f"""<div class="footer-container">
    <div class="footer-top-row">
        <div class="footer-brand">
            <i class="bi bi-shield-fill-check"></i>
            <strong>Portal de Resultados PPRN</strong>
            <span class="footer-sep">•</span>
            <span>Dados públicos oficiais e motor preditivo independente</span>
        </div>
        <div style="display:flex; flex-wrap:wrap; align-items:center; gap:8px;">
            <span class="badge-pill-blue" style="margin-bottom:0;">
                <i class="bi bi-people"></i> {VISITANTES_UNICOS_TEXTO}
            </span>
            {badge_html}
        </div>
    </div>
    <div class="footer-bottom-row">
        Desenvolvido por <strong>Pedro Nildo</strong>
        <span class="footer-sep">•</span>
        <a href="https://instagram.com/pedronildu" target="_blank" class="footer-link"><i class="bi bi-instagram"></i> @pedronildu</a>
    </div>
</div>""", unsafe_allow_html=True)

