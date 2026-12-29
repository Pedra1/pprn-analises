"""
Portal Principal da Fase de Investigação Social (?modulo=investigacao).
Integra Checklist Interativo com Links Diretos, Guia por Estado (RN, CE, PB e PE),
Gerador das 3 Declarações Obrigatórias (k, l, m) e Subaba de Orientações e Dúvidas Comuns.
"""

import datetime
import streamlit as st

from src.config import VISITANTES_UNICOS_TEXTO
from src.investigacao_social.checklist_is import render_secao_checklist
from src.investigacao_social.dados_is import DATA_FIM_ENVIO_IS, DATA_INICIO_ENVIO_IS
from src.investigacao_social.declaracoes_is import render_secao_declaracoes
from src.investigacao_social.guias_estados import render_secao_estados
from src.investigacao_social.orientacoes_faq import render_secao_orientacoes


TITULOS_SECAO_IS = {
    "checklist": (
        "Investigação Social • Checklist e Links Diretos",
        "Painel interativo do Subitem 17.3.1 com links oficiais e instruções para RN, CE, PB e PE",
    ),
    "estados": (
        "Guias e Peculiaridades por Estado (RN, CE, PB e PE)",
        "Regras locais de Tribunais, Institutos de Identificação, Polícias e Cartórios de Protesto",
    ),
    "declaracoes": (
        "Gerador de Declarações (Alíneas k, l, m) e Validação PDF",
        "Modelos fiéis ao Edital nº 002/2026 prontos para assinatura digital Gov.br e checklist anti-eliminação",
    ),
    "orientacoes": (
        "Orientações da Investigação Social e Dúvidas Comuns",
        "Como funciona a análise da SEAP/RN, armadilhas eliminatórias, Tema 22/STF e FAQ completo",
    ),
}


def render_meta_tags_investigacao():
    """Meta tags para compartilhamento direto do módulo de Investigação Social PPRN."""
    st.markdown(
        """
        <meta property="og:type" content="website" />
        <meta property="og:title" content="PPRN • Central da Investigação Social (RN, CE, PB e PE)" />
        <meta property="og:description" content="Checklist completo do Item 17.3.1 com links oficiais diretos, peculiaridades de RN, CE, PB e PE, gerador de declarações e tira-dúvidas da Polícia Penal RN." />
        <meta name="theme-color" content="#0f172a" />
        """,
        unsafe_allow_html=True,
    )


def render_portal_investigacao_social(secao_ativa: str = "checklist"):
    """Renderiza o módulo de Investigação Social sincronizado com a navbar lateral retrátil."""
    render_meta_tags_investigacao()

    hoje = datetime.date.today()
    dias_ini = (DATA_INICIO_ENVIO_IS - hoje).days
    dias_fim = (DATA_FIM_ENVIO_IS - hoje).days

    if dias_ini > 0:
        tag_prazo = f"ENVIO EM 08/01 A 28/01/2027 ({dias_ini} DIAS)"
    elif dias_fim >= 0:
        tag_prazo = f"ENVIO ABERTO ATÉ 28/01/2027 ({dias_fim} DIAS)"
    else:
        tag_prazo = "RESULTADO DEFINITIVO: 10/03/2027"

    titulo, subtitulo = TITULOS_SECAO_IS.get(secao_ativa, TITULOS_SECAO_IS["checklist"])

    st.markdown(
        f"""
        <div class="ws-topbar">
            <div class="ws-topbar-left">
                <h1 class="ws-topbar-title">{titulo}</h1>
                <span class="ws-topbar-sub">{subtitulo}</span>
            </div>
            <div class="ws-topbar-meta">
                <span class="ws-tag ws-tag-dark">{tag_prazo}</span>
                <span class="ws-tag ws-tag-alert">SOMENTE PDF SEM SENHA • CERTIDÕES ≤ 90 DIAS</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Barra horizontal rápida de subabas (funciona em sincronia com a sidebar mesmo quando recolhida)
    nav_cols = st.columns(4)
    botoes_sub = [
        ("checklist", "1. Checklist e Links"),
        ("estados", "2. Estados (RN, CE, PB, PE)"),
        ("declaracoes", "3. Gerar Declarações (k, l, m)"),
        ("orientacoes", "4. Orientações e Dúvidas"),
    ]
    for col, (sid, slabel) in zip(nav_cols, botoes_sub):
        with col:
            ativo = secao_ativa == sid
            if st.button(
                slabel,
                key=f"top_is_nav_{sid}",
                type="primary" if ativo else "secondary",
                width="stretch",
            ):
                if not ativo:
                    st.session_state["is_secao_ativa"] = sid
                    st.session_state["_last_qp_secao_is"] = sid
                    st.query_params["secao"] = sid
                    st.rerun()
            cor_barra = "#1d4ed8" if ativo else "transparent"
            st.markdown(
                f'<div style="height:3px; border-radius:2px; background:{cor_barra}; margin-top:-6px; margin-bottom:6px;"></div>',
                unsafe_allow_html=True,
            )

    st.markdown('<div style="height:4px;"></div>', unsafe_allow_html=True)

    if secao_ativa == "checklist":
        render_secao_checklist()
    elif secao_ativa == "estados":
        render_secao_estados()
    elif secao_ativa == "declaracoes":
        render_secao_declaracoes()
    elif secao_ativa == "orientacoes":
        render_secao_orientacoes()
    else:
        render_secao_checklist()

    st.markdown(
        f"""
        <div class="ws-footer">
            <span><strong>PPRN • Central de Apoio à Investigação Social</strong> — Fonte: Item 17 do Edital nº 002/2026 (SEAD/SEAP-RN) e publicações oficiais do Instituto Avalia.</span>
            <span>{VISITANTES_UNICOS_TEXTO} • Confira sempre a autenticidade, legibilidade e ausência de senha em todos os PDFs (Subitem 17.8).</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
