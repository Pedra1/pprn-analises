"""
Aba 5: Guia Oficial do Edital PPRN (Item 15 e Item 16 do Edital nº 002/2026 + 1º Termo de Retificação).
Contém:
- Cronograma oficial retificado com contagem regressiva automática para 08/01/2027 e 17/01/2027
- Alerta especial de entrega obrigatória do Exame Toxicológico no mesmo dia e local (Item 16.2)
- Checklist interativo anti-eliminação (Lápis preto nº 2, caneta transparente, documento, envelope opaco)
- Tabela 15.1 completa (11 características do Perfil Profissiográfico)
- Item 15.10.1 completo (9 indicadores incompatíveis/eliminatórios)
- Regras da Entrevista Devolutiva (Resolução CFP nº 08/2025) e Recursos Administrativos.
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
    """Renderiza o Guia Oficial do Edital PPRN sobre a Avaliação Psicológica."""
    hoje = datetime.date.today()
    dias_conv = (DATA_CONVOCACAO_PSICO - hoje).days
    dias_prova = (DATA_APLICACAO_PSICO - hoje).days

    st.subheader("📋 Regras Oficiais do Edital PPRN • Avaliação Psicológica (Item 15)")
    st.caption(
        "🏛️ FONTE OFICIAL HOMOLOGADA: Dados extraídos literalmente do Edital de Abertura nº 002/2026 "
        "e do 1º Termo de Retificação (Edital nº 003/2026 — SEAD/SEAP-RN & Instituto Avalia)."
    )

    # Cartões de destaque cronológico
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        sub_conv = f"Faltam {dias_conv} dias" if dias_conv > 0 else ("É HOJE!" if dias_conv == 0 else "Publicado")
        st.markdown(f"""<div class="stat-card" style="border-top: 3px solid #0d6efd;">
            <div class="stat-label"><i class="bi bi-megaphone-fill text-primary me-1"></i> Edital de Convocação</div>
            <div class="stat-value text-primary" style="font-size:1.45rem;">08/01/2027</div>
            <div class="stat-sub fw-bold text-secondary">{sub_conv} (Locais e Horários)</div>
        </div>""", unsafe_allow_html=True)
    with c2:
        sub_prv = f"Faltam {dias_prova} dias" if dias_prova > 0 else ("HOJE!" if dias_prova == 0 else "Realizada")
        st.markdown(f"""<div class="stat-card" style="border-top: 3px solid #dc3545;">
            <div class="stat-label"><i class="bi bi-calendar-event-fill text-danger me-1"></i> Aplicação + Toxicológico</div>
            <div class="stat-value text-danger" style="font-size:1.45rem;">17/01/2027</div>
            <div class="stat-sub fw-bold text-danger">{sub_prv} • Caráter Eliminatório</div>
        </div>""", unsafe_allow_html=True)
    with c3:
        st.markdown("""<div class="stat-card" style="border-top: 3px solid #6f42c1;">
            <div class="stat-label"><i class="bi bi-chat-left-text-fill me-1" style="color:#6f42c1;"></i> Resultado & Devolutiva</div>
            <div class="stat-value" style="color:#6f42c1; font-size:1.45rem;">03 e 14/02</div>
            <div class="stat-sub fw-bold text-secondary">Preliminar 03/02 • Devolutiva 14/02</div>
        </div>""", unsafe_allow_html=True)
    with c4:
        st.markdown("""<div class="stat-card" style="border-top: 3px solid #198754;">
            <div class="stat-label"><i class="bi bi-geo-alt-fill text-success me-1"></i> Cidades de Aplicação</div>
            <div class="stat-value text-success" style="font-size:1.35rem;">4 Polos RN</div>
            <div class="stat-sub fw-bold text-secondary">Natal • Mossoró • Caicó • Pau dos Ferros</div>
        </div>""", unsafe_allow_html=True)

    st.write("")

    # ALERTA CRÍTICO DO ITEM 16.2 + ITEM 15.5.1 (O que mais elimina candidatos distraídos!)
    st.markdown("""
    <div class="card bg-danger-subtle border-start border-4 border-danger p-3 rounded-3 shadow-sm mb-3">
        <div class="fw-bold text-danger-emphasis mb-1" style="font-size:0.95rem;">
            <i class="bi bi-exclamation-triangle-fill text-danger me-1"></i> DOIS ALERTAS CRÍTICOS DO EDITAL QUE ELIMINAM CANDIDATOS NO DIA 17/01/2027:
        </div>
        <div style="font-size:0.9rem; color:#58151c; line-height:1.6;">
            <strong>1. Entrega Obrigatória do Exame Toxicológico no MESMO DIA E LOCAL (Item 16.2):</strong> Para o cargo de <strong>Policial Penal</strong>, o laudo do Exame Toxicológico (janela mínima de <strong>180 dias</strong>, cabelos/pelos/unhas, laboratório com acreditação <strong>ISO/IEC 17025</strong> expressa no laudo, em <strong>envelope opaco lacrado</strong> identificado) deve ser entregue <strong>obrigatoriamente em 17/01/2027 logo após concluir a Avaliação Psicológica</strong>! Como o laudo capilar leva de 7 a 15 dias úteis para ficar pronto, colete com antecedência!<br>
            <strong>2. Lápis Preto nº 2 é Obrigatório (Item 15.5.1):</strong> Diferente da Prova Objetiva (onde só se exigia caneta), na Avaliação Psicológica o Edital exige expressamente <strong>Caneta esferográfica transparente (azul ou preta) E Lápis Preto nº 2</strong>! Leve pelo menos 2 lápis nº 2 já apontados.
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Checklist interativo do candidato
    with st.expander("✅ Checklist Interativo Anti-Eliminação para o Dia 17/01/2027 (Marque para conferir)", expanded=True):
        ck1, ck2 = st.columns(2)
        with ck1:
            st.checkbox("Documento oficial original com foto (físico ou CIN/CNH digital ao vivo no app gov.br — prints/PDFs eliminam!)", key="ck_ed_1")
            st.checkbox("2 ou 3 Lápis Pretos nº 2 apontados (Item 15.5.1 — indispensável p/ testes expressivos)", key="ck_ed_2")
            st.checkbox("2 Canetas esferográficas de tinta azul ou preta em material 100% transparente (Item 15.5.1)", key="ck_ed_3")
            st.checkbox("Chegar com no mínimo 30 minutos de antecedência (Item 15.5.1 — tolerância zero após fechamento)", key="ck_ed_4")
        with ck2:
            st.checkbox("Envelope opaco lacrado do Exame Toxicológico (180 dias + selo ISO/IEC 17025 no laudo — Itens 16.2 a 16.5)", key="ck_ed_5")
            st.checkbox("Sem relógio de pulso (nem analógico, nem smart), sem boné, sem óculos escuros (Item 19.1.4)", key="ck_ed_6")
            st.checkbox("Celular totalmente desligado (e alarmes desativados!) antes de entrar no prédio (Item 19.1.5)", key="ck_ed_7")
            st.checkbox("Noite anterior com sono regular (7h-8h), alimentação leve e zero bebida alcoólica (Item 15.8)", key="ck_ed_8")

    st.write("")
    st.markdown("#### 🎯 Tabela 15.1 do Edital — As 11 Características do Perfil Profissiográfico PPRN")
    st.write(
        "Abaixo estão todas as 11 competências exigidas oficialmente para o cargo de **Policial Penal (Tabela 2.1)** "
        "e como treiná-las aqui no portal:"
    )

    df_perfil = pd.DataFrame([
        {
            "Característica (Tabela 15.1)": f"{p['caracteristica']}",
            "Eixo": p["eixo"],
            "Descrição Oficial no Edital nº 002/2026": p["descricao_edital"],
            "Onde Treinar Neste Portal": p["simulador_portal"],
        }
        for p in PERFIL_PROFISSIOGRAFICO_EDITAL
    ])
    st.dataframe(df_perfil, width="stretch", hide_index=True)

    st.write("")
    st.markdown("#### 🚫 Item 15.10.1 — As 9 Características Incompatíveis (Fatores de Inaptidão)")
    st.caption(
        "O Edital estabelece que será considerado INAPTO o candidato que evidenciar, de forma persistente e significativa, "
        "características que comprometam o desempenho seguro e responsável das atribuições:"
    )

    cols_r = st.columns(3)
    for idx_r, (romano, texto_r) in enumerate(INDICADORES_RESTRITIVOS_EDITAL):
        with cols_r[idx_r % 3]:
            st.markdown(f"""
            <div class="card p-3 mb-2 border-start border-3 border-danger bg-white" style="min-height:105px;">
                <div class="fw-bold text-danger" style="font-size:0.82rem;">INCISO {romano} • INCOMPATÍVEL</div>
                <div style="font-size:0.86rem; color:#212529; margin-top:3px;">{texto_r}</div>
            </div>
            """, unsafe_allow_html=True)

    st.write("")
    st.markdown("#### 📅 Cronograma Oficial Completo da Fase Psicológica")
    df_crono = pd.DataFrame([
        {
            "Evento Oficial": c["Evento"],
            "Data / Período": c["Data"],
            "Referência no Edital": c["RefEdital"],
            "Status Hoje": "✅ Concluído" if c["DataObj"] < hoje else ("🟢 Hoje!" if c["DataObj"] == hoje else f"⏳ Em {(c['DataObj'] - hoje).days} dias"),
        }
        for c in CRONOGRAMA_PSICO
    ])
    st.dataframe(df_crono, width="stretch", hide_index=True)

    st.write("")
    with st.expander("⚖️ Entrevista Devolutiva (14/02/2027) e Recurso Administrativo (Itens 15.12 a 15.14)", expanded=False):
        st.markdown("""
        Caso o nome do candidato não conste na lista preliminar de **APTOS** em **03/02/2027**, o Edital assegura:
        1. **Direito de conhecer as razões técnicas da não recomendação** por meio da **Entrevista Devolutiva** presencial em **14/02/2027** (Item 15.12 "a" e "b").
        2. **Atenção Crítica (Item 15.14):** O link para interposição de **Recurso Administrativo (15/02 a 16/02/2027)** será disponibilizado **somente após a realização da entrevista devolutiva**! Não falte nem se atrase (zero tolerância a atraso — Item 15.12 "c" e "d").
        3. **Acompanhamento por Psicólogo Assistente Técnico (Item 15.12 "f" e "g"):** Você pode contratar, a seu critério, um psicólogo inscrito e regular no CRP (sem vínculo com a SEAP/RN) para acompanhá-lo presencialmente e ter vistas aos testes aplicados na presença do psicólogo da banca (Resolução CFP nº 08/2025, art. 16).
        4. **Vedações (Item 15.12 "i" a "l"):** É proibido remover, fotografar/digitalizar os cadernos/testes, gravar a entrevista ou enviar representante por procuração.
        """)
