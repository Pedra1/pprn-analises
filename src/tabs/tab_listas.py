"""
Aba 3: As Listas Oficiais e Resultados das Bancas de Cotas (Downloads Excel).
Atualizado com as relações oficiais de 04 de novembro de 2026 (Convocação TAF).
"""

import pandas as pd
import streamlit as st
from src.config import TOTAL_AMPLA_FMT, TOTAL_CONVOCADOS_SUB_JUDICE, TOTAL_CONVOCADOS_TAF_OFICIAL
from src.data_loader import normalizar_texto, carregar_bytes_excel
from src.utils_ui import safe_fragment


@safe_fragment
def render_tab_listas(df_base):
    """Renderiza a aba de listas oficiais definitivas e downloads das relações."""
    st.subheader("Listas e Editais Oficiais da Banca • Convocação para o TAF (Atualizado em 20/12/2026)")

    # Publicações Oficiais Mais Recentes (Dezembro de 2026)
    st.markdown(f"""<div class="card bg-primary-subtle border-start border-4 border-primary p-3 rounded-3 shadow-sm mb-3">
    <div class="d-flex align-items-center gap-2 mb-1 fw-bold text-primary text-uppercase" style="font-size: 0.85rem; letter-spacing: 0.04em;">
        <i class="bi bi-file-earmark-pdf-fill fs-5"></i> PUBLICAÇÕES OFICIAIS MAIS RECENTES (ATÉ 20 DE DEZEMBRO DE 2026)
    </div>
    <div style="font-size: 0.92rem; color: #084298; line-height: 1.55;">
        Sincronizado com o portal oficial do <strong>Instituto Avalia</strong>: <strong>Nota Técnica dos Locais do TAF (11/12)</strong>,
        <strong>Resultado Definitivo das Adaptações ao TAF Pós-Recursos (14/12)</strong> e todos os <strong>Editais de Cumprimento Liminar até 20/12/2026 ({TOTAL_CONVOCADOS_SUB_JUDICE} convocados Sub Judice)</strong>.
    </div>
    </div>""", unsafe_allow_html=True)

    c_dez1, c_dez2, c_dez3 = st.columns(3)
    with c_dez1:
        b_nt = carregar_bytes_excel("Nota Técnica - Locais de Aplicação do TAF (11-12-2026).pdf")
        if b_nt:
            st.download_button(
                "📍 Nota Técnica • Locais do TAF (11/12)",
                data=b_nt,
                file_name="Nota Técnica - Locais de Aplicação do TAF (11-12-2026).pdf",
                mime="application/pdf",
                width="stretch",
            )
    with c_dez2:
        b_ad_def = carregar_bytes_excel("Resultado Definitivo Adaptação TAF Pós-Recursos (14-12-2026).pdf")
        if b_ad_def:
            st.download_button(
                "♿ Adaptações TAF Pós-Recursos (14/12)",
                data=b_ad_def,
                file_name="Resultado Definitivo Adaptação TAF Pós-Recursos (14-12-2026).pdf",
                mime="application/pdf",
                width="stretch",
            )
    with c_dez3:
        b_ed9 = carregar_bytes_excel("edital 9.pdf")
        if b_ed9:
            st.download_button(
                "⚖️ Último Edital Liminar TAF (20/12)",
                data=b_ed9,
                file_name="Edital_Cumprimento_Liminar_TAF_20-12-2026.pdf",
                mime="application/pdf",
                width="stretch",
            )

    col_pdf1, col_pdf2, col_pdf3 = st.columns(3)
    with col_pdf1:
        bytes_retif = carregar_bytes_excel("PRIMEIRO TERMO DE RETIFICAÇÃO AO EDITAL DE ABERTURA.pdf")
        if bytes_retif:
            st.download_button(
                "📄 1º Termo de Retificação (PDF)",
                data=bytes_retif,
                file_name="PRIMEIRO TERMO DE RETIFICAÇÃO AO EDITAL DE ABERTURA.pdf",
                mime="application/pdf",
                width="stretch"
            )
    with col_pdf2:
        bytes_repub = carregar_bytes_excel("REPUBLICAÇÃO - EDITAL DE CONVOCAÇÃO PARA O TESTE DE APTIDÃO FÍSICA.pdf")
        if bytes_repub:
            st.download_button(
                "🏃 Republicação Convocação TAF (PDF)",
                data=bytes_repub,
                file_name="REPUBLICAÇÃO - EDITAL DE CONVOCAÇÃO PARA O TESTE DE APTIDÃO FÍSICA.pdf",
                mime="application/pdf",
                width="stretch"
            )
    with col_pdf3:
        bytes_anexo1 = carregar_bytes_excel("ANEXO I - EDITAL DE CONVOCAÇÃO PARA O TESTE DE APTIDÃO FÍSICA.pdf")
        if bytes_anexo1:
            st.download_button(
                "📋 Anexo I - 1.884 Convocados (PDF)",
                data=bytes_anexo1,
                file_name="ANEXO I - EDITAL DE CONVOCAÇÃO PARA O TESTE DE APTIDÃO FÍSICA.pdf",
                mime="application/pdf",
                width="stretch"
            )

    # Editais de Cumprimento de Liminar (Sub Judice)
    with st.expander("⚖️ Documentos Oficiais de Cumprimento Liminar (Candidatos Sub Judice)", expanded=False):
        st.caption("Editais publicados pela SEAD/RN convocando candidatos para o TAF e deferindo cotas em virtude de decisões judiciais liminares:")
        col_sub1, col_sub2, col_sub3 = st.columns(3)
        with col_sub1:
            bytes_sub_repub = carregar_bytes_excel("REPUBLICAÇÃO - EDITAL DE CUMPRIMENTO LIMINAR – CONVOCAÇÃO PARA O TESTE DE APTIDÃO FÍSICA.pdf")
            if bytes_sub_repub:
                st.download_button(
                    "⚖️ Convocação TAF Sub Judice (PDF)",
                    data=bytes_sub_repub,
                    file_name="REPUBLICAÇÃO - EDITAL DE CUMPRIMENTO LIMINAR – CONVOCAÇÃO PARA O TESTE DE APTIDÃO FÍSICA.pdf",
                    mime="application/pdf",
                    width="stretch"
                )
        with col_sub2:
            bytes_sub_hetero = carregar_bytes_excel("EDITAL DE CUMPRIMENTO LIMINAR – ALTERAÇÃO DE RESULTADO NA HETEROIDENTIFICAÇÃO.pdf")
            if bytes_sub_hetero:
                st.download_button(
                    "⚖️ Heteroidentificação Sub Judice (PDF)",
                    data=bytes_sub_hetero,
                    file_name="EDITAL DE CUMPRIMENTO LIMINAR – ALTERAÇÃO DE RESULTADO NA HETEROIDENTIFICAÇÃO.pdf",
                    mime="application/pdf",
                    width="stretch"
                )
        with col_sub3:
            bytes_sub_orig = carregar_bytes_excel("EDITAL DE CUMPRIMENTO LIMINAR – CONVOCAÇÃO PARA O TESTE DE APTIDÃO FÍSICA.pdf")
            if bytes_sub_orig:
                st.download_button(
                    "⚖️ 1ª Convocação TAF Sub Judice (PDF)",
                    data=bytes_sub_orig,
                    file_name="EDITAL DE CUMPRIMENTO LIMINAR – CONVOCAÇÃO PARA O TESTE DE APTIDÃO FÍSICA.pdf",
                    mime="application/pdf",
                    width="stretch"
                )

    st.write("")
    st.write("""
    Acesse, filtre e faça o download das planilhas detalhadas em formato Excel (.xlsx):
    """)

    tipo_lista = st.radio(
        "Selecione a Lista que deseja visualizar e baixar:",
        [
            f"🏃 1. Relação Oficial de Convocados para o TAF ({TOTAL_CONVOCADOS_TAF_OFICIAL:,} candidatos regulares - Confirmada em 17/11/2026)".replace(",", "."),
            f"⚖️ 2. Candidatos Convocados para o TAF Sub Judice ({TOTAL_CONVOCADOS_SUB_JUDICE} candidatos - Liminares até 20/12/2026)",
            "🧑🏿 3. Resultado Definitivo Heteroidentificação Pós-Recursos (3.586 Deferidos - Anexo I e II)",
            "♿ 4. Resultado Definitivo Perícia Médica PCD Pós-Recursos (534 Deferidos - Anexo Único)",
            "🏛️ 5. Classificação Oficial para Prosseguimento - Ampla Concorrência (1.074 convocados - Anexo I)",
            "📈 6. Classificação Oficial para Prosseguimento - Cota Étnico-Racial (276 convocados - Anexo II)",
            "🌐 7. Classificação Oficial para Prosseguimento - Cota PCD (534 convocados - Anexo III)",
            "📋 8. Lista Geral Completa com Situação Oficial Homologada (18.945 candidatos)"
        ],
        index=0
    )

    st.write("---")

    if "1. Relação Oficial de Convocados para o TAF" in tipo_lista:
        df_view = df_base[df_base['Convocado_TAF_Oficial'] & (~df_base.get('Is_Sub_Judice', False))].sort_values(by='Posicao_Convocacao_TAF').copy()
        pos_col = 'Posicao_Convocacao_TAF'
        nome_arquivo_excel = "ANEXO IV - EDITAL DE CLASSIFICAÇÃO PARA PROSSEGUIMENTO NO CERTAME.xlsx"
        titulo_lista = "Relação Oficial dos Candidatos Convocados para o Teste de Aptidão Física (TAF)"
        corte_taf_info = "1.884 Convocados (1.074 Ampla | 276 Étnico | 534 PCD)"
        cols_tabela = ['Posicao_Convocacao_TAF', 'Posição_Geral', 'Nome', 'Inscrição', 'Nota Objetiva', 'Modalidade_Convocacao_TAF', 'Status_Oficial_TAF']

    elif "Candidatos Convocados para o TAF Sub Judice" in tipo_lista:
        df_view = df_base[df_base.get('Is_Sub_Judice', False)].sort_values(by='Posição_Geral').copy()
        pos_col = 'Posição_Geral'
        nome_arquivo_excel = "RELAÇÃO OFICIAL - CANDIDATOS CONVOCADOS SUB JUDICE.xlsx"
        titulo_lista = "Relação Oficial de Candidatos Convocados para o TAF Sub Judice (Cumprimento de Liminares até 20/12/2026)"
        corte_taf_info = f"{TOTAL_CONVOCADOS_SUB_JUDICE} Convocados por Liminar Judicial (18/11 a 20/12)"
        cols_tabela = ['Posição_Geral', 'Nome', 'Inscrição', 'Nota Objetiva', 'Modalidade_Concorrencia', 'Data_Edital_Sub_Judice', 'Processo_Sub_Judice', 'Tipo_Sub_Judice', 'Status_Oficial_TAF']

    elif "3. Resultado Definitivo Heteroidentificação" in tipo_lista or "Resultado Definitivo Heteroidentificação" in tipo_lista:
        df_view = df_base[df_base['Cota_Etnico_Racial']].copy()
        pos_col = 'Nova_Pos_Lista_Etnico_Definitivo'
        nome_arquivo_excel = "ANEXO I - EDITAL DE RESULTADO DA HETEROIDENTIFICAÇÃO E ANÁLISE DOCUMENTAL PÓS-RECURSOS – PPP.xlsx"
        titulo_lista = "Resultado Definitivo da Heteroidentificação & Análise Documental Pós-Recursos (04/11)"
        corte_taf_info = "3.586 Deferidos (+322 recursos providos) | 2.723 Indeferidos"
        cols_tabela = ['Nova_Pos_Lista_Etnico_Definitivo', 'Posição_Geral', 'Nome', 'Inscrição', 'Modalidade_Concorrencia', 'Resultado_Hetero_Definitivo', 'Recurso_Hetero_Deferido', 'Nota Objetiva', 'Convocado_TAF_Oficial']

    elif "4. Resultado Definitivo Perícia Médica PCD" in tipo_lista or "Resultado Definitivo Perícia Médica PCD" in tipo_lista:
        df_view = df_base[df_base['Cota_PCD']].copy()
        pos_col = 'Nova_Pos_Lista_PCD_Definitivo'
        nome_arquivo_excel = "ANEXO ÚNICO - EDITAL DE RESULTADO DA PERÍCIA MÉDICA PÓS-RECURSOS – PESSOA COM DEFICIÊNCIA.xlsx"
        titulo_lista = "Resultado Definitivo da Perícia Médica PCD Pós-Recursos (04/11)"
        corte_taf_info = "534 Deferidos (+61 recursos providos) | 100% convocados no TAF"
        cols_tabela = ['Nova_Pos_Lista_PCD_Definitivo', 'Posição_Geral', 'Nome', 'Inscrição', 'Resultado_PCD_Definitivo', 'Recurso_PCD_Deferido', 'Nota Objetiva', 'Convocado_TAF_Oficial']

    elif "Classificação Oficial para Prosseguimento - Ampla" in tipo_lista:
        df_view = df_base[df_base['Modalidade_Convocacao_TAF'] == 'Ampla Concorrência (AC)'].sort_values(by='Posicao_Convocacao_TAF').copy()
        pos_col = 'Posicao_Convocacao_TAF'
        nome_arquivo_excel = "ANEXO I - EDITAL DE CLASSIFICAÇÃO PARA PROSSEGUIMENTO NO CERTAME.xlsx"
        titulo_lista = "Classificação Oficial para Prosseguimento • Ampla Concorrência (TAF)"
        corte_taf_info = "Linha de corte cravada em 119 pts (1.074 convocados)"
        cols_tabela = ['Posicao_Convocacao_TAF', 'Posição_Geral', 'Nome', 'Inscrição', 'Nota Objetiva', 'Status_Oficial_TAF']

    elif "Classificação Oficial para Prosseguimento - Cota Étnico" in tipo_lista:
        df_view = df_base[df_base['Modalidade_Convocacao_TAF'] == 'Cota Étnico-Racial (ÉT-R)'].sort_values(by='Posicao_Convocacao_TAF').copy()
        pos_col = 'Posicao_Convocacao_TAF'
        nome_arquivo_excel = "ANEXO II - EDITAL DE CLASSIFICAÇÃO PARA PROSSEGUIMENTO NO CERTAME PPPP.xlsx"
        titulo_lista = "Classificação Oficial para Prosseguimento • Reserva de Vagas Étnico-Racial (TAF)"
        corte_taf_info = "Linha de corte oficial em 114 pts (276 cotistas na reserva)"
        cols_tabela = ['Posicao_Convocacao_TAF', 'Nova_Pos_Lista_Etnico_Definitivo', 'Nome', 'Inscrição', 'Nota Objetiva', 'Status_Oficial_TAF']

    elif "Classificação Oficial para Prosseguimento - Cota PCD" in tipo_lista:
        df_view = df_base[df_base['Modalidade_Convocacao_TAF'] == 'Cota PCD (PCD)'].sort_values(by='Posicao_Convocacao_TAF').copy()
        pos_col = 'Posicao_Convocacao_TAF'
        nome_arquivo_excel = "ANEXO III - EDITAL DE CLASSIFICAÇÃO PARA PROSSEGUIMENTO NO CERTAME pcd.xlsx"
        titulo_lista = "Classificação Oficial para Prosseguimento • Reserva de Vagas PCD (TAF)"
        corte_taf_info = "100% dos laudos deferidos no TAF (534 convocados com nota >= 73 pts)"
        cols_tabela = ['Posicao_Convocacao_TAF', 'Nova_Pos_Lista_PCD_Definitivo', 'Nome', 'Inscrição', 'Nota Objetiva', 'Status_Oficial_TAF']

    else:
        df_view = df_base.copy()
        pos_col = 'Posição_Geral'
        nome_arquivo_excel = "ANEXO I - EDITAL DE CLASSIFICAÇÃO PARA PROSSEGUIMENTO NO CERTAME.xlsx"
        titulo_lista = "Lista Geral Completa Homologada com Situação Oficial das Bancas"
        corte_taf_info = "18.945 aprovados • 1.884 habilitados ao TAF"
        cols_tabela = ['Posição_Geral', 'Nome', 'Inscrição', 'Modalidade_Concorrencia', 'Status_Cota_Definitivo', 'Nota Objetiva', 'Convocado_TAF_Oficial', 'Status_Oficial_TAF']

    st.markdown(f"### {titulo_lista}")

    total_view_fmt = f"{len(df_view):,}".replace(",", ".")
    col_l1, col_l2, col_l3, col_l4 = st.columns(4)
    with col_l1:
        st.markdown(f"""<div class="stat-card">
<div class="stat-label"><i class="bi bi-list-columns-reverse text-primary me-1"></i> Total de Registros</div>
<div class="stat-value">{total_view_fmt}</div>
<div class="stat-sub">Candidatos nesta relação</div>
</div>""", unsafe_allow_html=True)
    with col_l2:
        st.markdown(f"""<div class="stat-card">
<div class="stat-label"><i class="bi bi-star-fill text-warning me-1"></i> Maior Nota da Lista</div>
<div class="stat-value text-primary">{df_view['Nota Objetiva'].max()} pts</div>
<div class="stat-sub">Pontuação máxima atingida</div>
</div>""", unsafe_allow_html=True)
    with col_l3:
        st.markdown(f"""<div class="stat-card">
<div class="stat-label"><i class="bi bi-calculator-fill text-primary me-1"></i> Média de Notas da Lista</div>
<div class="stat-value">{df_view['Nota Objetiva'].mean():.1f} pts</div>
<div class="stat-sub">Média dos classificados</div>
</div>""", unsafe_allow_html=True)
    with col_l4:
        st.markdown(f"""<div class="stat-card">
<div class="stat-label"><i class="bi bi-trophy-fill text-warning me-1"></i> Destaque Oficial</div>
<div class="stat-value text-success" style="font-size: 1.1rem;">{corte_taf_info.split("(")[0]}</div>
<div class="stat-sub text-secondary fw-bold">{corte_taf_info}</div>
</div>""", unsafe_allow_html=True)

    st.write("")

    c_f1, c_f2 = st.columns([2, 1])
    with c_f1:
        busca_tab = st.text_input("Filtrar por nome ou inscrição nesta lista:", placeholder="Digite para filtrar instantaneamente...")
    with c_f2:
        qtd_exibir = st.selectbox("Exibir:", ["Top 50", "Top 100", "Top 250", "Top 500", "Todos"], index=1)

    if busca_tab.strip():
        norm_b = normalizar_texto(busca_tab)
        if norm_b.isdigit():
            df_view = df_view[df_view['Inscrição_Str'].str.startswith(norm_b)]
        else:
            df_view = df_view[df_view['Nome_Busca'].str.contains(norm_b, regex=False, na=False)]

    if qtd_exibir != "Todos":
        lim = int(qtd_exibir.replace("Top ", ""))
        df_view_show = df_view.head(lim)
    else:
        df_view_show = df_view

    st.dataframe(
        df_view_show[[c for c in cols_tabela if c in df_view_show.columns]],
        width="stretch",
        hide_index=True,
        height=480
    )

    st.write("")
    dados_excel_bytes = carregar_bytes_excel(nome_arquivo_excel)
    if dados_excel_bytes is not None:
        st.download_button(
            label="📥 Baixar Planilha Oficial desta Lista em Excel (.xlsx)",
            data=dados_excel_bytes,
            file_name=nome_arquivo_excel,
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
    else:
        st.info("Arquivo Excel sendo preparado.")
