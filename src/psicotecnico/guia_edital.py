"""
Guia Oficial do Edital PPRN — Item 15 (Avaliação Psicológica) e Item 16 (Exame Toxicológico).
"""

import datetime
import pandas as pd
import streamlit as st

from src.psicotecnico.config_psico import (
    CIDADES_APLICACAO_PSICO,
    CRONOGRAMA_PSICO,
    DATA_APLICACAO_PSICO,
    DATA_CONVOCACAO_PSICO,
    INDICADORES_RESTRITIVOS_EDITAL,
    PERFIL_PROFISSIOGRAFICO_EDITAL,
)


def render_aba_guia_edital():
    """Renderiza datas, exigências eliminatórias, checklist de 17/01, Tabela 15.1 e Item 15.10.1."""
    hoje = datetime.date.today()
    dias_conv = (DATA_CONVOCACAO_PSICO - hoje).days
    dias_prova = (DATA_APLICACAO_PSICO - hoje).days

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Convocação Oficial", "08/01/2027", f"{dias_conv} dias" if dias_conv > 0 else "Ver edital")
    c2.metric("Aplicação + Toxicológico", "17/01/2027", f"{dias_prova} dias" if dias_prova > 0 else "Eliminatório")
    c3.metric("Preliminar / Devolutiva", "03 e 14/02", "Recursos: 15–16/02")
    c4.metric("Polos de Aplicação", "4 Cidades RN", ", ".join(c.split("/")[0] for c in CIDADES_APLICACAO_PSICO))

    st.markdown(
        """
        <div class="ws-panel" style="border-left: 4px solid #dc2626;">
            <div class="ws-panel-header">
                <span class="ws-panel-title">Exigências Críticas de Sala em 17/01/2027 (Itens 15.5.1 e 16.2)</span>
                <span class="ws-tag ws-tag-alert">ELIMINATÓRIO</span>
            </div>
            <div style="font-size:0.85rem; color:#1e293b; line-height:1.55;">
                <strong>1. Entrega conjunta do Exame Toxicológico (Item 16.2):</strong> O laudo toxicológico de larga janela
                (mínimo de <strong>180 dias</strong>, queratina de cabelos/pelos/unhas, laboratório com acreditação
                <strong>ISO/IEC 17025</strong> expressa no documento, acondicionado em <strong>envelope opaco lacrado</strong>)
                deve ser entregue obrigatoriamente no <strong>mesmo dia e local da Avaliação Psicológica (17/01/2027)</strong>.<br>
                <strong>2. Lápis Preto nº 2 obrigatório (Item 15.5.1):</strong> Além de caneta esferográfica transparente
                (azul ou preta), o edital exige expressamente <strong>Lápis Preto nº 2</strong> para execução de testes expressivos/gráficos.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.expander("Checklist de Conferência para 17/01/2027", expanded=True):
        ck1, ck2 = st.columns(2)
        with ck1:
            st.checkbox("Documento oficial original com foto (físico ou app oficial gov.br ao vivo; prints/PDFs não são aceitos)", key="ck_ed_1")
            st.checkbox("2 ou 3 lápis pretos nº 2 apontados (Item 15.5.1)", key="ck_ed_2")
            st.checkbox("2 canetas esferográficas de corpo transparente — tinta azul ou preta (Item 15.5.1)", key="ck_ed_3")
            st.checkbox("Antecedência mínima de 30 minutos no local designado na convocação de 08/01", key="ck_ed_4")
        with ck2:
            st.checkbox("Envelope opaco lacrado do Exame Toxicológico (180 dias + acreditação ISO/IEC 17025 — Item 16.2)", key="ck_ed_5")
            st.checkbox("Ausência de relógio de qualquer tipo, boné, chapéu ou óculos escuros (Item 19.1.4)", key="ck_ed_6")
            st.checkbox("Celular desligado com todos os alarmes desativados antes de ingressar no prédio (Item 19.1.5)", key="ck_ed_7")
            st.checkbox("Descanso adequado na véspera (7h–8h de sono) sem álcool ou automedicação sedativa", key="ck_ed_8")

    with st.expander("Conferência do Exame Toxicológico (Item 16.2)", expanded=True):
        tx1, tx2 = st.columns([1.2, 1.8])
        with tx1:
            data_coleta = st.date_input(
                "Data da coleta no laboratório:",
                value=hoje,
                format="DD/MM/YYYY",
                key="psico_tox_coleta",
            )
            dias_ate_entrega = (DATA_APLICACAO_PSICO - data_coleta).days
            if dias_ate_entrega < 0:
                st.error(f"A data informada ({data_coleta.strftime('%d/%m/%Y')}) é posterior à entrega em 17/01/2027.")
            elif dias_ate_entrega < 10:
                st.warning(
                    f"Coleta a {dias_ate_entrega} dia(s) da entrega (17/01/2027). "
                    "O laudo costuma levar de 5 a 12 dias úteis — confirme o prazo de liberação com o laboratório."
                )
            elif dias_ate_entrega > 90:
                st.warning(
                    f"Coleta com {dias_ate_entrega} dias de antecedência de 17/01/2027. "
                    "Confira no edital se o laudo permanece dentro da janela aceita na data da entrega."
                )
            else:
                st.success(
                    f"Margem de {dias_ate_entrega} dias até 17/01/2027. "
                    "Verifique apenas se a janela mínima analisada é de 180 dias."
                )
        with tx2:
            st.markdown(
                """
                <div style="font-size:0.83rem; color:#334155; line-height:1.55; background:#f8fafc; border:1px solid #e2e8f0; border-radius:8px; padding:0.75rem 0.95rem;">
                    <strong>Pontos para conferir ao retirar o envelope no laboratório:</strong><br>
                    1. Janela mínima de detecção de <strong>180 dias</strong> (cabelo, pelos ou unhas).<br>
                    2. Acreditação <strong>ISO/IEC 17025</strong> impressa no corpo do laudo.<br>
                    3. Cadeia de custódia completa com nome completo, CPF e data da coleta sem erro de digitação.<br>
                    4. <strong>Envelope opaco lacrado</strong> (não abra o envelope antes da entrega na sala em 17/01/2027).
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("##### Cronograma Oficial Retificado (Anexo III)")
    df_crono = pd.DataFrame([
        {
            "Data Oficial": item["Data"],
            "Etapa / Evento": item["Evento"],
            "Referência no Edital": item["RefEdital"],
        }
        for item in CRONOGRAMA_PSICO
    ])
    st.dataframe(df_crono, width="stretch", hide_index=True)

    st.markdown("##### Tabela 15.1 — Perfil Profissiográfico Oficial (11 Características Exigidas)")
    df_perfil = pd.DataFrame([
        {
            "Característica": p["caracteristica"],
            "Eixo": p["eixo"],
            "Definição no Edital nº 002/2026": p["descricao_edital"],
            "Instrumentos desta Estação": p["simulador_portal"],
        }
        for p in PERFIL_PROFISSIOGRAFICO_EDITAL
    ])
    st.dataframe(df_perfil, width="stretch", hide_index=True)

    st.markdown("##### Item 15.10.1 — Indicadores Incompatíveis com o Cargo")
    df_restr = pd.DataFrame([
        {"Inciso": inc, "Descrição Oficial do Indicador Restritivo": desc}
        for inc, desc in INDICADORES_RESTRITIVOS_EDITAL
    ])
    st.dataframe(df_restr, width="stretch", hide_index=True)

    st.markdown(
        """
        <div class="ws-panel" style="margin-top:0.75rem;">
            <div class="ws-panel-header">
                <span class="ws-panel-title">Entrevista Devolutiva e Recurso Administrativo (Resolução CFP nº 08/2025)</span>
                <span class="ws-code">ITENS 15.12 A 15.15</span>
            </div>
            <div style="font-size:0.84rem; color:#334155; line-height:1.5;">
                Candidatos não listados como aptos no resultado preliminar (<strong>03/02/2027</strong>) podem agendar a
                <strong>Entrevista Devolutiva</strong> (prevista para <strong>14/02/2027</strong>) para conhecer tecnicamente os motivos
                da inaptidão, facultada a contratação de psicólogo assistente técnico inscrito no CRP. O prazo recursal corre em
                <strong>15 e 16/02/2027</strong>, sendo vedada pelo edital a reaplicação de novos testes em sede de recurso.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
