"""
Barra de navegação lateral retrátil (esquerda) para alternância entre o
Painel de Resultados/TAF e o Módulo de Avaliação Psicológica, além da
navegação interna da estação de simulados psicotécnicos.
"""

import datetime
import streamlit as st

from src.psicotecnico.config_psico import DATA_APLICACAO_PSICO, DATA_CONVOCACAO_PSICO


SECOES_PSICO = [
    ("baterias", "Baterias de Simulado"),
    ("catalogo", "Catálogo de Testes"),
    ("palografico", "Palográfico e NOR"),
    ("wordwall", "Prática Wordwall"),
    ("historico", "Histórico da Sessão"),
    ("edital", "Edital PPRN e Regras"),
]


def render_sidebar_nav(modulo_ativo: str) -> str:
    """
    Renderiza a navbar lateral retrátil na esquerda da tela.
    Retorna a seção ativa quando `modulo_ativo` é 'psicotecnico'.
    """
    em_psico = modulo_ativo in ("psicotecnico", "psico")
    secao_atual = st.session_state.setdefault("psico_secao_ativa", "baterias")

    hoje = datetime.date.today()
    dias_prova = (DATA_APLICACAO_PSICO - hoje).days
    dias_conv = (DATA_CONVOCACAO_PSICO - hoje).days

    with st.sidebar:
        st.markdown(
            """
            <div class="sb-brand">
                <div class="sb-kicker">CONCURSO PPRN • EDITAL 002/2026</div>
                <div class="sb-title">Plataforma do Candidato</div>
            </div>
            <div class="sb-group-label">MÓDULO ATIVO</div>
            """,
            unsafe_allow_html=True,
        )

        if st.button(
            "Painel de Resultados e TAF",
            key="sb_mod_resultados",
            type="secondary" if em_psico else "primary",
            width="stretch",
        ):
            if em_psico:
                st.query_params["modulo"] = "resultados"
                st.rerun()

        if st.button(
            "Avaliação Psicológica",
            key="sb_mod_psico",
            type="primary" if em_psico else "secondary",
            width="stretch",
        ):
            if not em_psico:
                st.query_params["modulo"] = "psicotecnico"
                st.rerun()

        if em_psico:
            st.markdown('<div class="sb-divider"></div>', unsafe_allow_html=True)
            st.markdown('<div class="sb-group-label">ESTAÇÃO DE TREINO</div>', unsafe_allow_html=True)

            for sec_id, sec_label in SECOES_PSICO:
                ativo = secao_atual == sec_id
                if st.button(
                    sec_label,
                    key=f"sb_sec_{sec_id}",
                    type="primary" if ativo else "secondary",
                    width="stretch",
                ):
                    if secao_atual != sec_id:
                        st.session_state["psico_secao_ativa"] = sec_id
                        st.rerun()

            hist_len = len(st.session_state.get("psico_historico", []))
            str_dias = f"{dias_prova} dias" if dias_prova > 0 else "17/01/2027"
            str_conv = f"{dias_conv} dias" if dias_conv > 0 else "08/01/2027"

            st.markdown(
                f"""
                <div class="sb-divider"></div>
                <div class="sb-meta-box">
                    <div class="sb-meta-row"><span>Convocação</span><strong>08/01 ({str_conv})</strong></div>
                    <div class="sb-meta-row"><span>Aplicação + Tox.</span><strong>17/01 ({str_dias})</strong></div>
                    <div class="sb-meta-row"><span>Exames na sessão</span><strong>{hist_len}</strong></div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            if st.button("Nota Técnica e Autoria", key="sb_open_nota_tecnica", width="stretch"):
                from src.psicotecnico.dialogs_psico import modal_aviso_psicotecnico

                modal_aviso_psicotecnico()
        else:
            str_dias = f"em {dias_prova} dias" if dias_prova > 0 else "17/01/2027"
            st.markdown(
                f"""
                <div class="sb-divider"></div>
                <div class="sb-group-label">ATALHOS • PSICOTÉCNICO</div>
                <div class="sb-hint">
                    Aplicação oficial e entrega do toxicológico em <strong>17/01/2027</strong> ({str_dias}).
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button("Abrir Bateria Padrão", key="sb_jump_bateria", width="stretch"):
                st.session_state["psico_secao_ativa"] = "baterias"
                st.query_params["modulo"] = "psicotecnico"
                st.rerun()
            if st.button("Abrir Catálogo de Testes", key="sb_jump_catalogo", width="stretch"):
                st.session_state["psico_secao_ativa"] = "catalogo"
                st.query_params["modulo"] = "psicotecnico"
                st.rerun()
            if st.button("Abrir Prática Wordwall", key="sb_jump_wordwall", width="stretch"):
                st.session_state["psico_secao_ativa"] = "wordwall"
                st.query_params["modulo"] = "psicotecnico"
                st.rerun()

    return st.session_state.get("psico_secao_ativa", "baterias")
