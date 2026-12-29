"""
Barra de navegação lateral retrátil (esquerda) para alternância entre os três módulos principais:
1. Painel de Resultados e TAF (?modulo=resultados)
2. Avaliação Psicológica (?modulo=psicotecnico)
3. Investigação Social (?modulo=investigacao)
além da navegação interna dedicada de cada módulo.
"""

import datetime
import streamlit as st

from src.investigacao_social.dados_is import DATA_FIM_ENVIO_IS, DATA_INICIO_ENVIO_IS
from src.psicotecnico.config_psico import DATA_APLICACAO_PSICO, DATA_CONVOCACAO_PSICO


SECOES_PSICO = [
    ("baterias", "Baterias de Simulado"),
    ("catalogo", "Catálogo e Planilhas"),
    ("planilhas", "Apuração, Médias e Bancas"),
    ("palografico", "Palográfico e NOR"),
    ("wordwall", "Prática Wordwall"),
    ("historico", "Histórico da Sessão"),
    ("edital", "Edital PPRN e Regras"),
]

SECOES_IS = [
    ("checklist", "Checklist e Links Diretos"),
    ("estados", "Estados (RN, CE, PB e PE)"),
    ("declaracoes", "Gerador de Declarações"),
    ("orientacoes", "Orientações e Dúvidas"),
]


def render_sidebar_nav(modulo_ativo: str) -> str:
    """
    Renderiza a navbar lateral retrátil na esquerda da tela.
    Retorna a seção interna ativa quando `modulo_ativo` é 'psicotecnico' ou 'investigacao'.
    """
    em_psico = modulo_ativo in ("psicotecnico", "psico")
    em_is = modulo_ativo in ("investigacao", "investigacao_social", "is")
    em_resultados = not em_psico and not em_is

    secao_psico = st.session_state.setdefault("psico_secao_ativa", "baterias")
    secao_is = st.session_state.setdefault("is_secao_ativa", "checklist")

    # Deep-link por ?secao=... na URL (sincronizado na primeira visita ou troca de link)
    secao_qp = str(st.query_params.get("secao", "")).strip().lower()
    ids_psico = {s[0] for s in SECOES_PSICO}
    ids_is = {s[0] for s in SECOES_IS}
    if em_psico and secao_qp in ids_psico and st.session_state.get("_last_qp_secao_psico") != secao_qp:
        st.session_state["psico_secao_ativa"] = secao_qp
        st.session_state["_last_qp_secao_psico"] = secao_qp
        secao_psico = secao_qp
    elif em_is and secao_qp in ids_is and st.session_state.get("_last_qp_secao_is") != secao_qp:
        st.session_state["is_secao_ativa"] = secao_qp
        st.session_state["_last_qp_secao_is"] = secao_qp
        secao_is = secao_qp

    hoje = datetime.date.today()
    dias_prova = (DATA_APLICACAO_PSICO - hoje).days
    dias_conv = (DATA_CONVOCACAO_PSICO - hoje).days
    dias_is_ini = (DATA_INICIO_ENVIO_IS - hoje).days
    dias_is_fim = (DATA_FIM_ENVIO_IS - hoje).days

    with st.sidebar:
        st.markdown(
            """
            <div class="sb-brand">
                <div class="sb-brand-row">
                    <span class="sb-brand-icon"><i class="bi bi-shield-check"></i></span>
                    <div>
                        <div class="sb-kicker">CONCURSO PPRN • 002/2026</div>
                        <div class="sb-title">Portal do Candidato</div>
                    </div>
                </div>
            </div>
            <div class="sb-group-label">MÓDULO ATIVO</div>
            """,
            unsafe_allow_html=True,
        )

        if st.button(
            "Painel de Resultados e TAF",
            key="sb_mod_resultados",
            type="primary" if em_resultados else "secondary",
            width="stretch",
        ):
            if not em_resultados:
                st.query_params["modulo"] = "resultados"
                if "secao" in st.query_params:
                    del st.query_params["secao"]
                st.rerun()

        if st.button(
            "Avaliação Psicológica",
            key="sb_mod_psico",
            type="primary" if em_psico else "secondary",
            width="stretch",
        ):
            if not em_psico:
                st.query_params["modulo"] = "psicotecnico"
                if "inscricao" in st.query_params:
                    del st.query_params["inscricao"]
                st.query_params["secao"] = st.session_state.get("psico_secao_ativa", "baterias")
                st.rerun()

        if st.button(
            "Investigação Social",
            key="sb_mod_investigacao",
            type="primary" if em_is else "secondary",
            width="stretch",
        ):
            if not em_is:
                st.query_params["modulo"] = "investigacao"
                if "inscricao" in st.query_params:
                    del st.query_params["inscricao"]
                st.query_params["secao"] = st.session_state.get("is_secao_ativa", "checklist")
                st.rerun()

        if em_psico:
            st.markdown('<div class="sb-divider"></div>', unsafe_allow_html=True)
            st.markdown('<div class="sb-group-label">ESTAÇÃO DE TREINO</div>', unsafe_allow_html=True)

            for sec_id, sec_label in SECOES_PSICO:
                ativo = secao_psico == sec_id
                if st.button(
                    sec_label,
                    key=f"sb_sec_{sec_id}",
                    type="primary" if ativo else "secondary",
                    width="stretch",
                ):
                    if secao_psico != sec_id:
                        st.session_state["psico_secao_ativa"] = sec_id
                        st.session_state["_last_qp_secao_psico"] = sec_id
                        st.query_params["secao"] = sec_id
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

        elif em_is:
            st.markdown('<div class="sb-divider"></div>', unsafe_allow_html=True)
            st.markdown('<div class="sb-group-label">CENTRAL • INVESTIGAÇÃO SOCIAL</div>', unsafe_allow_html=True)

            for sec_id, sec_label in SECOES_IS:
                ativo = secao_is == sec_id
                if st.button(
                    sec_label,
                    key=f"sb_is_sec_{sec_id}",
                    type="primary" if ativo else "secondary",
                    width="stretch",
                ):
                    if secao_is != sec_id:
                        st.session_state["is_secao_ativa"] = sec_id
                        st.session_state["_last_qp_secao_is"] = sec_id
                        st.query_params["secao"] = sec_id
                        st.rerun()

            done_is = sum(1 for v in st.session_state.get("is_check_done", {}).values() if v)
            total_is_ref = max(len(st.session_state.get("is_check_done", {})), 22)
            pct_is = min(100, int(round((done_is / total_is_ref) * 100))) if total_is_ref else 0
            str_is_ini = f"{dias_is_ini} dias" if dias_is_ini > 0 else "Aberta"
            str_is_fim = f"{dias_is_fim} dias" if dias_is_fim >= 0 else "Encerrado"

            st.markdown(
                f"""
                <div class="sb-divider"></div>
                <div class="sb-meta-box">
                    <div class="sb-meta-row"><span>Abertura (08/01)</span><strong>{str_is_ini}</strong></div>
                    <div class="sb-meta-row"><span>Prazo final (28/01)</span><strong>{str_is_fim}</strong></div>
                    <div class="sb-meta-row"><span>Resultado Prelim.</span><strong>02/03/2027</strong></div>
                    <div class="sb-meta-row"><span>Itens marcados</span><strong>{done_is} prontos</strong></div>
                    <div class="sb-progress-track">
                        <div class="sb-progress-fill" style="width: {pct_is}%;"></div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        else:
            str_dias = f"em {dias_prova} dias" if dias_prova > 0 else "17/01/2027"
            st.markdown(
                f"""
                <div class="sb-divider"></div>
                <div class="sb-group-label">ATALHOS • PRÓXIMAS FASES</div>
                <div class="sb-hint">
                    Envio da Investigação Social de <strong>08/01 a 28/01/2027</strong> e Psicotécnico + Toxicológico em <strong>17/01/2027</strong> ({str_dias}).
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button("Checklist • Investigação Social", key="sb_jump_is_check", width="stretch"):
                st.session_state["is_secao_ativa"] = "checklist"
                st.query_params["modulo"] = "investigacao"
                st.query_params["secao"] = "checklist"
                st.rerun()
            if st.button("Guias RN, CE, PB e PE (IS)", key="sb_jump_is_ufs", width="stretch"):
                st.session_state["is_secao_ativa"] = "estados"
                st.query_params["modulo"] = "investigacao"
                st.query_params["secao"] = "estados"
                st.rerun()
            if st.button("Abrir Bateria Psicotécnica", key="sb_jump_bateria", width="stretch"):
                st.session_state["psico_secao_ativa"] = "baterias"
                st.query_params["modulo"] = "psicotecnico"
                st.query_params["secao"] = "baterias"
                st.rerun()
            if st.button("Catálogo de Testes Psico", key="sb_jump_catalogo", width="stretch"):
                st.session_state["psico_secao_ativa"] = "catalogo"
                st.query_params["modulo"] = "psicotecnico"
                st.query_params["secao"] = "catalogo"
                st.rerun()

    if em_is:
        return st.session_state.get("is_secao_ativa", "checklist")
    return st.session_state.get("psico_secao_ativa", "baterias")
