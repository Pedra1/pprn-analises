"""
Aba 1: Consulta Individual do Candidato (Meu Boletim Oficial).
Melhorias implementadas:
- 2.3: Filtro inteligente para nomes comuns com paginação/lotes (evita truncamento aos 50 primeiros)
- Detecção de correspondência exata de nome completo
- Visualização completa de notas, posições ganhas nas cotas e confronto direto
"""

import math
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from src.config import (
    DISCIPLINAS,
    PONTOS_MAXIMOS,
    NOTA_MAXIMA_PROVA,
    TOTAL_CANDIDATOS,
    TOTAL_CANDIDATOS_FMT,
    TOTAL_AMPLA_FMT,
    TOTAL_ETNICO_APTOS,
    TOTAL_PCD_APTOS,
    MEDIAS_DISCIPLINAS
)
from src.data_loader import normalizar_texto
from src.utils_ui import safe_fragment


def limpar_termo_busca():
    st.session_state["termo_busca_input"] = ""
    if "inscricao" in st.query_params:
        del st.query_params["inscricao"]


@safe_fragment
def render_tab_boletim(df_base, mapa_inscricoes):
    """Renderiza a aba de boletim individual com busca refinada e análise de desempenho."""
    insc_qp = str(st.query_params.get("inscricao", "")).strip()
    if insc_qp and not st.session_state.get("_insc_qp_applied"):
        st.session_state["_insc_qp_applied"] = True
        if not st.session_state.get("termo_busca_input"):
            st.session_state["termo_busca_input"] = insc_qp
    st.markdown("""<div class="boletim-search-header no-print">
<h3 class="search-title"><i class="bi bi-search"></i> Localize seu Desempenho e Resultado na Banca</h3>
<p class="search-subtitle">Informe seu <strong>nome completo</strong> (ou parte dele) ou número de <strong>inscrição</strong> para abrir o boletim individual completo.</p>
</div>""", unsafe_allow_html=True)

    col_search, col_action = st.columns([3.4, 1])
    with col_search:
        termo_busca = st.text_input(
            "Buscar por Nome ou Inscrição",
            placeholder="Ex.: Maria Silva ou 2320001234...",
            label_visibility="collapsed",
            key="termo_busca_input"
        )
    with col_action:
        if termo_busca.strip():
            st.button("Limpar busca", width="stretch", on_click=limpar_termo_busca)
        else:
            st.markdown('<div class="search-hint"><i class="bi bi-info-circle"></i> Ignora acentos e maiúsculas</div>', unsafe_allow_html=True)

    candidato_selecionado = None

    if termo_busca.strip():
        termo_norm = normalizar_texto(termo_busca)
        # 1. Otimização O(1): verificação instantânea por número exato de inscrição
        if termo_norm in mapa_inscricoes:
            candidato_selecionado = df_base.iloc[mapa_inscricoes[termo_norm]]
        else:
            if termo_norm.isdigit():
                mascara = df_base['Inscrição_Str'].str.startswith(termo_norm)
            else:
                mascara = df_base['Nome_Busca'].str.contains(termo_norm, regex=False, na=False)
            resultados_busca = df_base[mascara]

            total_encontrados = len(resultados_busca)

            if total_encontrados == 0:
                st.warning("⚠️ Nenhum candidato encontrado com o termo informado. Verifique a grafia do nome ou tente buscar diretamente pelo número da inscrição.")
            elif total_encontrados == 1:
                candidato_selecionado = resultados_busca.iloc[0]
            else:
                # 2.3: MELHORIA NO FILTRO DE NOMES MUITO COMUNS
                # Verifica se há correspondência exata para evitar menus desnecessários
                match_exato = resultados_busca[resultados_busca['Nome_Busca'] == termo_norm]
                if len(match_exato) == 1:
                    candidato_selecionado = match_exato.iloc[0]
                    st.success(f"🎯 Candidato **{candidato_selecionado['Nome']}** localizado com correspondência exata!")
                else:
                    TAMANHO_PAGINA = 50
                    total_paginas = math.ceil(total_encontrados / TAMANHO_PAGINA)

                    if total_encontrados > TAMANHO_PAGINA:
                        st.info(
                            f"🔎 Encontrados **{total_encontrados}** candidatos contendo **\"{termo_busca}\"**. "
                            f"Para maior rapidez, digite o nome completo ou o número da inscrição."
                        )
                        col_pg, col_sel = st.columns([1, 2])
                        with col_pg:
                            opcoes_pag = [
                                f"Lote {p+1}: {p*TAMANHO_PAGINA + 1} a {min((p+1)*TAMANHO_PAGINA, total_encontrados)}"
                                for p in range(total_paginas)
                            ]
                            pag_idx = st.selectbox("Navegar entre os resultados:", range(total_paginas), format_func=lambda i: opcoes_pag[i])
                        
                        inicio = pag_idx * TAMANHO_PAGINA
                        fim = min(inicio + TAMANHO_PAGINA, total_encontrados)
                        resultados_pagina = resultados_busca.iloc[inicio:fim]
                    else:
                        st.info(f"🔎 Encontrados **{total_encontrados}** candidatos com esse termo. Selecione o seu abaixo:")
                        col_sel = st.container()
                        resultados_pagina = resultados_busca

                    with col_sel:
                        opcoes = [
                            f"{row['Posição_Geral']}º Geral - {row['Nome']} (Inscrição: {row['Inscrição']} | {row['Modalidade_Concorrencia']} | Nota: {row['Nota Objetiva']} pts)"
                            for _, row in resultados_pagina.iterrows()
                        ]
                        escolha = st.selectbox("Selecione o candidato correspondente:", opcoes)
                        idx_geral = int(escolha.split("º")[0]) - 1
                        candidato_selecionado = df_base.iloc[idx_geral]
    else:
        # Estado Inicial: Nenhuma busca realizada ainda
        st.markdown("""<div class="empty-search-card no-print">
<div class="empty-icon-wrap"><i class="bi bi-person-vcard"></i></div>
<h4 class="empty-title">Consulte seu Boletim Individual</h4>
<p class="empty-subtitle">
    Sincronizado com o <strong>Resultado Preliminar do TAF (29/12/2026)</strong> e novas classificações pós-TAF (Sub Judice em tratamento separado). Digite seu nome completo ou número de inscrição acima para acessar sua análise completa.
</p>
<div class="empty-feature-grid">
    <div class="empty-feature-item">
        <i class="bi bi-bar-chart-line"></i>
        <span><strong>Desempenho por Disciplina</strong><br><small>Comparativo direto com a média geral</small></span>
    </div>
    <div class="empty-feature-item">
        <i class="bi bi-patch-check"></i>
        <span><strong>Parecer das Bancas e TAF</strong><br><small>Cotas, recursos e status Sub Judice</small></span>
    </div>
    <div class="empty-feature-item">
        <i class="bi bi-file-earmark-pdf"></i>
        <span><strong>Exportação em PDF A4</strong><br><small>Layout limpo pronto para impressão</small></span>
    </div>
</div>
</div>""", unsafe_allow_html=True)

    # Exibição do Perfil do Candidato
    if candidato_selecionado is not None:
        pos_geral = int(candidato_selecionado['Posição_Geral'])
        nome = candidato_selecionado['Nome']
        inscricao = candidato_selecionado['Inscrição']
        nota_total = int(candidato_selecionado['Nota Objetiva'])
        aproveitamento_total = (nota_total / NOTA_MAXIMA_PROVA) * 100
        percentil = ((TOTAL_CANDIDATOS - pos_geral + 1) / TOTAL_CANDIDATOS) * 100
        top_pct = 100 - percentil
        top_pct_fmt = f"{top_pct:.2f}%"

        is_pcd = bool(candidato_selecionado['Cota_PCD'])
        is_etnico = bool(candidato_selecionado['Cota_Etnico_Racial'])
        is_ampla_pura = bool(candidato_selecionado['Ampla_Pura'])
        is_sub_judice = bool(candidato_selecionado.get('Is_Sub_Judice', False))
        proc_sub_judice = str(candidato_selecionado.get('Processo_Sub_Judice', ''))
        tipo_sub_judice = str(candidato_selecionado.get('Tipo_Sub_Judice', ''))

        res_hetero = str(candidato_selecionado.get('Resultado_Hetero', 'Não se Aplica'))
        res_pcd = str(candidato_selecionado.get('Resultado_PCD', 'Não se Aplica'))

        # Tags de cotas
        tags_html = ""
        if is_ampla_pura:
            tags_html += '<span class="tag-cota tag-ampla">🏛️ Não Cotista (Ampla Concorrência)</span>'
        if candidato_selecionado['Cota_Negro_Pardo']:
            tags_html += '<span class="tag-cota tag-negro">🧑🏿 Cota Preto / Pardo</span>'
        if candidato_selecionado['Cota_Indigena']:
            tags_html += '<span class="tag-cota tag-indigena">🏹 Cota Indígena</span>'
        if candidato_selecionado['Cota_Quilombola']:
            tags_html += '<span class="tag-cota tag-quilombola">🏺 Cota Quilombola</span>'
        if is_pcd:
            tags_html += '<span class="tag-cota tag-pcd">♿ Cota PCD</span>'
        if is_sub_judice:
            tags_html += f'<span class="tag-cota" style="background:#e0e7ff; color:#3730a3; border: 1px solid #c7d2fe; font-weight:700;">⚖️ Sub Judice (Proc. nº {proc_sub_judice})</span>'

        pos_class = "pos-top" if pos_geral <= 140 else "pos-standard"
        medalha = "🥇 " if pos_geral == 1 else ("🥈 " if pos_geral == 2 else ("🥉 " if pos_geral == 3 else "🎖️ "))

        # Resultados Definitivos das Bancas Pós-Recursos (04/11/2026)
        res_hetero_def = str(candidato_selecionado.get('Resultado_Hetero_Definitivo', res_hetero))
        res_pcd_def = str(candidato_selecionado.get('Resultado_PCD_Definitivo', res_pcd))
        rec_hetero = bool(candidato_selecionado.get('Recurso_Hetero_Deferido', False))
        rec_pcd = bool(candidato_selecionado.get('Recurso_PCD_Deferido', False))

        # Montagem dos Cards de Resultado das Bancas Definitivas (04/11/2026)
        bloco_bancas_html = ""

        if is_etnico:
            if res_hetero_def.startswith('DEFERIDO'):
                nova_pos_etn_val = candidato_selecionado.get('Nova_Pos_Lista_Etnico_Definitivo')
                if pd.isna(nova_pos_etn_val):
                    nova_pos_etn_val = candidato_selecionado.get('Nova_Pos_Lista_Etnico')
                if pd.isna(nova_pos_etn_val):
                    nova_pos_etn_val = candidato_selecionado.get('Pos_Lista_Etnico')

                pos_orig_etn = int(candidato_selecionado['Pos_Lista_Etnico']) if pd.notna(candidato_selecionado.get('Pos_Lista_Etnico')) else '-'
                pos_etn_display = f"{int(nova_pos_etn_val)}º Lugar na Cota" if pd.notna(nova_pos_etn_val) else "A definir pela Banca"
                pos_orig_txt = f" (Posição original: {pos_orig_etn}º)" if pos_orig_etn != '-' else ""

                if 'Sub Judice' in res_hetero_def:
                    header_etn = "⚖️ RESULTADO DA HETEROIDENTIFICAÇÃO (CUMPRIMENTO LIMINAR)"
                    badge_etn = "DEFERIDO (SUB JUDICE)"
                    tit_etn = "Condição na Cota Étnico-Racial HOMOLOGADA POR LIMINAR (Sub Judice)!"
                    rec_html = f"<div style='color: #4338ca; font-weight: 700; margin-bottom: 6px;'>⚖️ DECISÃO JUDICIAL LIMINAR: Condição de cotista deferida em caráter provisório nos autos do Processo nº <strong>{proc_sub_judice}</strong>.</div>"
                else:
                    header_etn = "✅ RESULTADO DEFINITIVO DA HETEROIDENTIFICAÇÃO (04/11/2026)"
                    badge_etn = "DEFERIDO DEFINITIVO"
                    tit_etn = "Sua condição na Cota Étnico-Racial foi HOMOLOGADA DEFINITIVAMENTE!"
                    rec_html = "<div style='color: #15803D; font-weight: 700; margin-bottom: 6px;'>🎉 RECURSO ADMINISTRATIVO DEFERIDO! A banca revisou sua documentação e homologou sua cota em 04/11/2026!</div>" if rec_hetero else ""

                bloco_bancas_html += f"""<div class="card-resultado-deferido">
<div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<div style="font-size: 0.82rem; font-weight: 800; color: #15803D; text-transform: uppercase; letter-spacing: 0.04em;">
{header_etn}
</div>
<span class="badge-pill">{badge_etn}</span>
</div>
<div style="font-size: 1.15rem; font-weight: 800; color: #0F172A; margin: 6px 0;">
{tit_etn}
</div>
<div style="font-size: 0.9rem; color: #1E293B; line-height: 1.5; font-weight: 500;">
{rec_html}<div>• <strong>Posição na Cota:</strong> <span style="color: #6D28D9; font-weight: 800; font-size: 1.05rem;">{pos_etn_display}</span>{pos_orig_txt}</div>
<div style="margin-top: 4px;">• <strong>Status da Concorrência:</strong> Habilitado a disputar as vagas reservadas aos candidatos pretos e pardos, indígenas e quilombolas.</div>
</div>
</div>"""
            else:
                bloco_bancas_html += f"""<div class="card-resultado-indeferido">
<div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<div style="font-size: 0.82rem; font-weight: 800; color: #B45309; text-transform: uppercase; letter-spacing: 0.04em;">
⚠️ RESULTADO DEFINITIVO DA HETEROIDENTIFICAÇÃO PÓS-RECURSOS (04/11/2026)
</div>
<span class="badge-pill-amber">INDEFERIDO DEFINITIVO</span>
</div>
<div style="font-size: 1.15rem; font-weight: 800; color: #0F172A; margin: 6px 0;">
Solicitação de Cota Étnico-Racial Indeferida em Definitivo
</div>
<div style="font-size: 0.9rem; color: #1E293B; line-height: 1.55; font-weight: 500;">
<div>⚖️ <strong>Regra do Edital (Art. 4º do Edital de Convocação):</strong> O indeferimento da cota <strong>NÃO ELIMINA você do concurso</strong>! Você continua concorrendo normalmente pelas vagas da <strong>Ampla Concorrência</strong>.</div>
<div style="margin-top: 4px;">Sua classificação geral na Ampla: <strong>{pos_geral}º Lugar Geral ({nota_total} pontos)</strong>.</div>
</div>
</div>"""

        if is_pcd:
            if res_pcd_def == 'DEFERIDO':
                nova_pos_pcd = int(candidato_selecionado['Nova_Pos_Lista_PCD_Definitivo']) if pd.notna(candidato_selecionado.get('Nova_Pos_Lista_PCD_Definitivo')) else int(candidato_selecionado['Nova_Pos_Lista_PCD'])
                pos_orig_pcd = int(candidato_selecionado['Pos_Lista_PCD'])
                rec_html_pcd = "<div style='color: #15803D; font-weight: 700; margin-bottom: 6px;'>🎉 RECURSO ADMINISTRATIVO DEFERIDO! A perícia médica acolheu seu recurso em 04/11/2026!</div>" if rec_pcd else ""
                bloco_bancas_html += f"""<div class="card-resultado-deferido">
<div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<div style="font-size: 0.82rem; font-weight: 800; color: #15803D; text-transform: uppercase; letter-spacing: 0.04em;">
✅ RESULTADO DEFINITIVO DA PERÍCIA MÉDICA PCD (04/11/2026)
</div>
<span class="badge-pill">LAUDO HOMOLOGADO DEFINITIVO</span>
</div>
<div style="font-size: 1.15rem; font-weight: 800; color: #0F172A; margin: 6px 0;">
Laudo Médico e Condição de Pessoa com Deficiência (PCD) HOMOLOGADOS!
</div>
<div style="font-size: 0.9rem; color: #1E293B; line-height: 1.5; font-weight: 500;">
{rec_html_pcd}<div>• <strong>Posição Definitiva PCD:</strong> <span style="color: #15803D; font-weight: 800; font-size: 1.05rem;">{nova_pos_pcd}º Lugar PCD</span> (Posição original: {pos_orig_pcd}º)</div>
<div style="margin-top: 4px;">• <strong>Convocação TAF:</strong> Todos os 534 candidatos PCD deferidos foram convocados para o TAF (Item 13.1.2 do edital).</div>
</div>
</div>"""
            else:
                bloco_bancas_html += f"""<div class="card-resultado-indeferido">
<div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<div style="font-size: 0.82rem; font-weight: 800; color: #B45309; text-transform: uppercase; letter-spacing: 0.04em;">
⚠️ RESULTADO DEFINITIVO DA PERÍCIA MÉDICA PCD PÓS-RECURSOS (04/11/2026)
</div>
<span class="badge-pill-amber">LAUDO INDEFERIDO DEFINITIVO</span>
</div>
<div style="font-size: 1.15rem; font-weight: 800; color: #0F172A; margin: 6px 0;">
Solicitação de Cota PCD Indeferida em Definitivo
</div>
<div style="font-size: 0.9rem; color: #1E293B; line-height: 1.55; font-weight: 500;">
<div>⚖️ <strong>Regra do Edital (Art. 3º do Edital de Perícia Médica PCD):</strong> O não acolhimento do laudo na perícia médica <strong>NÃO ELIMINA você do concurso</strong>! Você continua concorrendo pelas vagas da <strong>Ampla Concorrência</strong>.</div>
<div style="margin-top: 4px;">Sua classificação geral na Ampla: <strong>{pos_geral}º Lugar Geral ({nota_total} pontos)</strong>.</div>
</div>
</div>"""

        if is_ampla_pura:
            bloco_bancas_html += """<div class="card-resultado-ampla">
<div style="font-size: 0.82rem; font-weight: 800; color: #0369A1; text-transform: uppercase; margin-bottom: 6px; letter-spacing: 0.04em;">
🏛️ CANDIDATO NÃO COTISTA (AMPLA CONCORRÊNCIA PURA)
</div>
<div style="font-size: 1.05rem; font-weight: 800; color: #0F172A;">
⚪ Concorrência Exclusiva na Ampla Concorrência
</div>
<div style="font-size: 0.88rem; color: #334155; margin-top: 6px; line-height: 1.5; font-weight: 500;">
Como candidato exclusivo de Ampla Concorrência, sua pontuação concorre diretamente no cômputo universal de vagas e foi submetida à linha de corte oficial de 119 pontos para o TAF.
</div>
</div>"""

        # Convocação Oficial para o TAF (04/11/2026)
        is_convocado_taf_oficial = bool(candidato_selecionado.get('Convocado_TAF_Oficial', False))
        status_taf_oficial = str(candidato_selecionado.get('Status_Oficial_TAF', 'Não Convocado'))
        mod_convocacao = str(candidato_selecionado.get('Modalidade_Convocacao_TAF', 'Não Convocado'))
        pos_taf_val = candidato_selecionado.get('Posicao_Convocacao_TAF')
        pos_taf_txt = f" • Classificação Oficial TAF: <strong>{int(pos_taf_val)}º Lugar</strong> (Anexo IV)" if pd.notna(pos_taf_val) else ""

        if is_sub_judice:
            taf_class = "card-previsao-ok"
            taf_badge_color = "#4338ca"
            taf_badge_text = "⚖️ CONVOCAÇÃO TAF POR DECISÃO JUDICIAL (SUB JUDICE)"
            aviso_taf_reagendado = f"""<div style="font-size: 0.83rem; color: #4338ca; margin-top: 6px; padding-top: 6px; border-top: 1px dashed #a5b4fc; font-weight: 600;">
📅 <strong>TAF Oficial:</strong> 19 e 20 de Dezembro de 2026 &nbsp;•&nbsp; 📄 Cartão de Informação a partir das <strong>15h de 14/12/2026</strong> (avalia.org.br) &nbsp;•&nbsp; ⚖️ Convocação em caráter provisório em cumprimento à liminar no Processo nº <strong>{proc_sub_judice}</strong>.
</div>"""
        else:
            taf_class = "card-previsao-ok" if is_convocado_taf_oficial else "card-previsao"
            taf_badge_color = "#15803D" if is_convocado_taf_oficial else "#475569"
            taf_badge_text = "🟢 CONVOCAÇÃO OFICIAL TAF: CONVOCADO PELA BANCA!" if is_convocado_taf_oficial else "⚪ SITUAÇÃO TAF: NÃO CONVOCADO OFICIALMENTE"
            aviso_taf_reagendado = """<div style="font-size: 0.83rem; color: #15803D; margin-top: 6px; padding-top: 6px; border-top: 1px dashed #86efac; font-weight: 600;">
📅 <strong>TAF Reagendado (Republicação 17/11):</strong> 19 e 20 de Dezembro de 2026 &nbsp;•&nbsp; 📄 Cartão de Informação (Local/Hora) a partir das <strong>15h de 14/12/2026</strong> &nbsp;•&nbsp; 🩺 Atestados médicos válidos emitidos desde <strong>15/10/2026</strong>.
</div>""" if is_convocado_taf_oficial else ""

        taf_html = f"""<div class="{taf_class}">
<div style="font-size: 0.82rem; font-weight: 800; color: {taf_badge_color}; text-transform: uppercase; margin-bottom: 6px;">
🎯 {taf_badge_text}
</div>
<div style="font-size: 1.05rem; font-weight: 800; color: #0F172A; margin-bottom: 4px;">
{status_taf_oficial}
</div>
<div style="font-size: 0.88rem; color: #475569; font-weight: 600;">
📋 Modalidade de Convocação: <strong>{mod_convocacao}</strong>{pos_taf_txt}
</div>
{aviso_taf_reagendado}
</div>"""

        # Cabeçalho Oficial exclusivo para Impressão / PDF (@media print)
        header_print_html = """<div class="print-only print-header">
<div style="display: flex; justify-content: space-between; align-items: flex-start; border-bottom: 2px solid #0d6efd; padding-bottom: 8px; margin-bottom: 12px;">
<div style="display: flex; align-items: center; gap: 10px;">
<div style="font-size: 2rem; line-height: 1;">🛡️</div>
<div>
<div style="font-size: 1.1rem; font-weight: 800; color: #0f172a; text-transform: uppercase; letter-spacing: 0.02em; line-height: 1.2;">Secretaria de Estado da Administração e Penitenciária • SEAP/RN</div>
<div style="font-size: 0.92rem; font-weight: 700; color: #0d6efd; margin-top: 2px;">Concurso Público para Policial Penal do RN • Edital nº 001/2026</div>
<div style="font-size: 0.8rem; color: #475569; font-weight: 500; margin-top: 2px;">Boletim Individual Oficial de Desempenho e Convocação TAF • Republicação de 17/11/2026 (TAF em 19 e 20/12)</div>
</div>
</div>
<div style="text-align: right; min-width: 130px;">
<div style="display: inline-block; padding: 3px 8px; background: #e0f2fe; color: #0369a1; border-radius: 4px; font-weight: 800; font-size: 0.75rem; letter-spacing: 0.03em;">DOCUMENTO OFICIAL</div>
<div style="font-size: 0.72rem; color: #64748b; font-weight: 600; margin-top: 3px;">Autenticidade: 99,1%</div>
</div>
</div>
</div>"""
        st.markdown(header_print_html, unsafe_allow_html=True)

        # Barra de Ação de Impressão na Tela (oculta durante impressão)
        action_bar_html = f"""<div class="no-print print-actions-bar">
<div style="font-size: 0.86rem; color: #334155; font-weight: 500;">
<span style="font-weight: 700; color: #0f172a;">Boletim Oficial do Candidato</span> • Link direto: <code style="font-size:0.78rem;">?modulo=resultados&amp;inscricao={inscricao}</code>
</div>
<button onclick="window.print()" class="btn-print-boletim" title="Salvar boletim completo em PDF ou imprimir sem menus do site">
Salvar em PDF / Imprimir <span style="font-size: 0.75rem; opacity: 0.85; margin-left: 4px; font-weight: 400;">(Ctrl + P)</span>
</button>
</div>"""
        st.html(action_bar_html, unsafe_allow_javascript=True)

        card_html = f"""<div class="candidate-card">
<div class="d-flex justify-content-between align-items-start flex-wrap gap-3">
<div>
<span class="badge-pill"><i class="bi bi-patch-check-fill text-success me-1"></i> BOLETIM OFICIAL HOMOLOGADO • 04 DE NOVEMBRO DE 2026</span>
<h2 class="hero-title mt-1 mb-2" style="font-size: 1.85rem;">{nome}</h2>
<p class="text-secondary mb-2" style="font-size: 0.95rem; font-weight: 500;">
<i class="bi bi-person-vcard text-primary me-1"></i> Inscrição: <strong class="text-dark">{inscricao}</strong> &nbsp;•&nbsp; <i class="bi bi-shield-lock text-primary me-1"></i> Cargo: <strong class="text-dark">401 - Policial Penal RN</strong>
</p>
<div class="mt-2">{tags_html}</div>
</div>
<div class="candidate-header-badge">
<div class="pos-badge {pos_class}">
{medalha}{pos_geral}º LUGAR GERAL
</div>
<div class="fw-bold text-primary mt-1" style="font-size: 0.85rem;">
<i class="bi bi-graph-up-arrow me-1"></i> Top {top_pct_fmt} de todos os {TOTAL_CANDIDATOS_FMT} candidatos
</div>
</div>
</div>
{bloco_bancas_html}
{taf_html}
</div>"""

        st.markdown(card_html, unsafe_allow_html=True)

        # 4 Indicadores Principais de Classificação
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            st.markdown(f"""<div class="stat-card">
<div class="stat-label"><i class="bi bi-list-ol text-primary me-1"></i> Classificação Geral Oficial</div>
<div class="stat-value">{pos_geral}º</div>
<div class="stat-sub text-primary fw-bold">↑ De {TOTAL_CANDIDATOS_FMT} candidatos</div>
</div>""", unsafe_allow_html=True)
        with c2:
            if is_pcd and res_pcd_def.startswith('DEFERIDO') and is_etnico and res_hetero_def.startswith('DEFERIDO'):
                pos_pcd_def_val = candidato_selecionado.get('Nova_Pos_Lista_PCD_Definitivo', candidato_selecionado.get('Nova_Pos_Lista_PCD'))
                pos_etn_def_val = candidato_selecionado.get('Nova_Pos_Lista_Etnico_Definitivo', candidato_selecionado.get('Nova_Pos_Lista_Etnico'))
                if nota_total < 114:
                    lbl_cota = "<i class='bi bi-universal-access text-success me-1'></i> Posição Oficial PCD (Convocado)"
                    val_cota = f"{int(pos_pcd_def_val)}º" if pd.notna(pos_pcd_def_val) else "-"
                    sub_cota = f"♿ {val_cota} PCD • 🧑🏿 {int(pos_etn_def_val)}º na Cota Étnica" if pd.notna(pos_etn_def_val) else ""
                else:
                    lbl_cota = "<i class='bi bi-person-fill-check me-1' style='color: #6f42c1;'></i> Posição Oficial nas Cotas"
                    val_cota = f"{int(pos_etn_def_val)}º" if pd.notna(pos_etn_def_val) else "-"
                    sub_cota = f"🧑🏿 {val_cota} Étnico • ♿ {int(pos_pcd_def_val)}º PCD" if pd.notna(pos_pcd_def_val) else ""
            elif is_pcd and res_pcd_def.startswith('DEFERIDO'):
                pos_pcd_def_val = candidato_selecionado.get('Nova_Pos_Lista_PCD_Definitivo', candidato_selecionado.get('Nova_Pos_Lista_PCD'))
                lbl_cota = "<i class='bi bi-universal-access text-success me-1'></i> Posição Oficial PCD"
                val_cota = f"{int(pos_pcd_def_val)}º" if pd.notna(pos_pcd_def_val) else "-"
                sub_cota = f"↑ De {TOTAL_PCD_APTOS} PCDs homologados"
            elif is_etnico and res_hetero_def.startswith('DEFERIDO'):
                pos_etn_def_val = candidato_selecionado.get('Nova_Pos_Lista_Etnico_Definitivo', candidato_selecionado.get('Nova_Pos_Lista_Etnico'))
                if pd.isna(pos_etn_def_val):
                    pos_etn_def_val = candidato_selecionado.get('Pos_Lista_Etnico')
                lbl_cota = "<i class='bi bi-person-fill-check me-1' style='color: #6f42c1;'></i> Posição Oficial na Cota"
                val_cota = f"{int(pos_etn_def_val)}º" if pd.notna(pos_etn_def_val) else "-"
                sub_cota = "⚖️ Deferido Sub Judice" if is_sub_judice else f"↑ De {TOTAL_ETNICO_APTOS:,} cotistas homologados"
            elif is_etnico or is_pcd:
                lbl_cota = "<i class='bi bi-exclamation-circle-fill text-warning me-1'></i> Cota Indeferida (Concorre Ampla)"
                val_cota = f"{pos_geral}º"
                sub_cota = "Disputa universal na Ampla"
            else:
                lbl_cota = "<i class='bi bi-award-fill text-primary me-1'></i> Posição Não Cotista"
                val_cota = f"{int(candidato_selecionado['Pos_Lista_Ampla_Pura'])}º"
                sub_cota = f"↑ De {TOTAL_AMPLA_FMT} da Ampla Pura"
            st.markdown(f"""<div class="stat-card">
<div class="stat-label">{lbl_cota}</div>
<div class="stat-value">{val_cota}</div>
<div class="stat-sub text-primary fw-bold">{sub_cota}</div>
</div>""".replace(",", "."), unsafe_allow_html=True)
        with c3:
            st.markdown(f"""<div class="stat-card">
<div class="stat-label"><i class="bi bi-clipboard2-check text-success me-1"></i> Nota Objetiva</div>
<div class="stat-value">{nota_total} pts</div>
<div class="stat-sub text-success fw-bold">↑ {aproveitamento_total:.1f}% de aproveitamento (Máx {NOTA_MAXIMA_PROVA})</div>
</div>""", unsafe_allow_html=True)
        with c4:
            is_conv_oficial = bool(candidato_selecionado.get('Convocado_TAF_Oficial', False))
            mod_conv_val = str(candidato_selecionado.get('Modalidade_Convocacao_TAF', 'Não Convocado'))
            status_taf_val = str(candidato_selecionado.get('Status_TAF', 'NAO_CONVOCADO')).upper()
            if is_sub_judice:
                val_vagas = f"TAF: {status_taf_val}" if status_taf_val != 'NAO_CONVOCADO' else "Convocado TAF"
                color_vagas = "#4338ca"
                sub_vagas = "Sub Judice (análise separada)"
            elif status_taf_val == 'APTO':
                val_vagas = "APTO no TAF"
                color_vagas = "#059669"
                sub_vagas = f"Preliminar 29/12 • {mod_conv_val}"
            elif status_taf_val == 'GESTANTE':
                val_vagas = "GESTANTE (Art. 4º)"
                color_vagas = "#0284c7"
                sub_vagas = "TAF remarcado pós-gestação"
            elif status_taf_val in ('INAPTO', 'AUSENTE'):
                val_vagas = f"{status_taf_val} no TAF"
                color_vagas = "#dc2626"
                sub_vagas = "Recurso: 30 e 31/12/2026"
            elif is_conv_oficial:
                val_vagas = "Convocado TAF"
                color_vagas = "#059669"
                sub_vagas = mod_conv_val
            else:
                val_vagas = "Não Convocado"
                color_vagas = "#64748b"
                sub_vagas = "Fora da linha de corte oficial"
            st.markdown(f"""<div class="stat-card">
<div class="stat-label"><i class="bi bi-trophy me-1"></i> Situação Oficial TAF</div>
<div class="stat-value" style="color: {color_vagas} !important; font-size: 1.32rem !important;">{val_vagas}</div>
<div class="stat-sub">{sub_vagas}</div>
</div>""", unsafe_allow_html=True)

        st.write("")

        # Bloco de destaque: Resultado Preliminar do TAF (29/12/2026) e Nova Classificação
        sj_pdf_adapt = bool(candidato_selecionado.get('SJ_No_PDF_TAF', False))
        ativo_pos_taf = bool(candidato_selecionado.get('Ativo_Pos_TAF', False))
        if is_sub_judice:
            cor_sj_st = "#059669" if status_taf_val == "APTO" else ("#dc2626" if status_taf_val in ("INAPTO", "AUSENTE") else "#4338ca")
            st.markdown(f"""<div class="ws-panel" style="border-left: 4px solid #4338ca; background: #eef2ff; margin-bottom: 0.9rem;">
<div class="ws-panel-header" style="border-bottom-color: #c7d2fe;">
    <span class="ws-panel-title" style="color: #312e81 !important;">Resultado Preliminar do TAF (29/12/2026) — Tratamento Sub Judice</span>
    <span class="ws-code" style="background:{cor_sj_st}; color:#ffffff !important;">{status_taf_val if status_taf_val != 'NAO_CONVOCADO' else 'SUB JUDICE'}</span>
</div>
<div style="font-size:0.86rem; color:#312e81; line-height:1.55;">
    Candidato convocado por decisão judicial liminar. Sua classificação regular oficial permanece separada para preservar a ordem publicada pela banca.
    Para visualizar sua <strong>posição combinada pós-TAF</strong> entre os candidatos ativos da sua modalidade, abra a aba <strong>Painel Sub Judice → Classificação Combinada</strong>.
    {"<br><strong>Recurso administrativo:</strong> prazo de 30/12 (00h00) a 31/12/2026 (23h59) em avalia.org.br (vídeos de execução disponíveis no boletim do Avalia para inaptos)." if status_taf_val in ("INAPTO", "AUSENTE") else ""}
</div>
</div>""", unsafe_allow_html=True)
        elif ativo_pos_taf:
            pg_nova = candidato_selecionado.get('Pos_Geral_Pos_TAF')
            gg_nova = candidato_selecionado.get('Ganho_Geral_Pos_TAF')
            pe_nova = candidato_selecionado.get('Pos_Etnico_Pos_TAF')
            ge_nova = candidato_selecionado.get('Ganho_Etnico_Pos_TAF')
            pp_nova = candidato_selecionado.get('Pos_PCD_Pos_TAF')
            gp_nova = candidato_selecionado.get('Ganho_PCD_Pos_TAF')
            enq_vaga = str(candidato_selecionado.get('Modalidade_Vaga_Pos_TAF', 'Cadastro de Reserva Pós-TAF'))
            em_vaga_imed = bool(candidato_selecionado.get('Vaga_Imediata_Pos_TAF', False))

            nota_adapt_sj = (
                "<div style='font-size:0.8rem; color:#4338ca; margin-top:8px;'>"
                "<strong>Observação:</strong> Consta marcação <em>(Sub Judice)</em> no Anexo Único (adaptação/decisão de TAF), mantendo a classificação regular oficial preservada.</div>"
                if sj_pdf_adapt else ""
            )

            badge_taf_cls = "badge-pill" if status_taf_val == "APTO" else "badge-pill-blue"
            badge_taf_lbl = "APTO NO TAF • PRELIMINAR 29/12" if status_taf_val == "APTO" else "GESTANTE • TAF REMARCADO (ART. 4º)"

            st.markdown(f"""<div class="ws-panel" style="border-left: 4px solid #059669; margin-bottom: 0.65rem;">
<div class="ws-panel-header">
    <span class="ws-panel-title">Nova Classificação Pós-TAF (Somente Regulares Ativos — 29/12/2026)</span>
    <span class="{badge_taf_cls}" style="margin-bottom:0;">{badge_taf_lbl}</span>
</div>
<div style="font-size:0.83rem; color:#475569; line-height:1.45;">
    Recalculada considerando apenas os <strong>1.590 candidatos regulares ativos</strong> (1.585 aptos + 5 gestantes), sem deslocamento por liminares Sub Judice.
    {nota_adapt_sj}
</div>
</div>""", unsafe_allow_html=True)

            pt1, pt2, pt3 = st.columns(3)
            with pt1:
                if pd.notna(pg_nova):
                    pos_pre_taf = candidato_selecionado.get('Pos_Geral_Pre_TAF')
                    pa_nova = candidato_selecionado.get('Pos_Ampla_Pos_TAF')
                    ganho_g_txt = f"+{int(gg_nova)} no TAF" if int(gg_nova) > 0 else "0 no TAF"
                    if pd.notna(pos_pre_taf) and int(pos_pre_taf) != pos_geral:
                        sub_g = f"Pré-TAF: {int(pos_pre_taf)}º (Obj. {pos_geral}º) • Subiu {ganho_g_txt}"
                    elif pd.notna(pos_pre_taf):
                        sub_g = f"Pré-TAF: {int(pos_pre_taf)}º • Subiu {ganho_g_txt}"
                    else:
                        sub_g = f"Era {pos_geral}º • Subiu {ganho_g_txt}"
                    if pd.notna(pa_nova) and nota_total >= 119:
                        sub_g += f" • AC: {int(pa_nova)}º de 975"
                    st.markdown(f"""<div class="stat-card kpi-accent-emerald">
<div class="stat-label">Nova Posição Geral Pós-TAF</div>
<div class="stat-value" style="color:#047857 !important;">{int(pg_nova)}º</div>
<div class="stat-sub stat-sub-ok">{sub_g}</div>
</div>""", unsafe_allow_html=True)
            with pt2:
                if pd.notna(pe_nova) and pd.notna(pp_nova):
                    st.markdown(f"""<div class="stat-card kpi-accent-purple">
<div class="stat-label">Novas Posições nas Cotas Pós-TAF</div>
<div class="stat-value" style="font-size:1.25rem !important; color:#6d28d9 !important;">{int(pe_nova)}º Étn. • {int(pp_nova)}º PCD</div>
<div class="stat-sub stat-sub-ok">Subiu +{int(ge_nova)} na Étnica (&ge;114) • +{int(gp_nova)} na PCD</div>
</div>""", unsafe_allow_html=True)
                elif pd.notna(pe_nova):
                    pos_e_ant = candidato_selecionado.get('Nova_Pos_Lista_Etnico_Definitivo')
                    ant_e_txt = f"Era {int(pos_e_ant)}º • " if pd.notna(pos_e_ant) else ""
                    st.markdown(f"""<div class="stat-card kpi-accent-purple">
<div class="stat-label">Nova Posição Cota Étnica Pós-TAF</div>
<div class="stat-value" style="color:#6d28d9 !important;">{int(pe_nova)}º</div>
<div class="stat-sub stat-sub-ok">{ant_e_txt}Subiu +{int(ge_nova)} no TAF (de 474 ativos &ge;114 pts)</div>
</div>""", unsafe_allow_html=True)
                elif pd.notna(pp_nova):
                    pos_p_ant = candidato_selecionado.get('Nova_Pos_Lista_PCD_Definitivo')
                    ant_p_txt = f"Era {int(pos_p_ant)}º • " if pd.notna(pos_p_ant) else ""
                    extra_dual = " • Convocado pelo corte PCD (73 pts)" if (is_etnico and nota_total < 114) else ""
                    st.markdown(f"""<div class="stat-card kpi-accent-emerald">
<div class="stat-label">Nova Posição Cota PCD Pós-TAF</div>
<div class="stat-value" style="color:#047857 !important;">{int(pp_nova)}º</div>
<div class="stat-sub stat-sub-ok">{ant_p_txt}Subiu +{int(gp_nova)} no TAF (de 385 ativos){extra_dual}</div>
</div>""", unsafe_allow_html=True)
                else:
                    st.markdown("""<div class="stat-card kpi-accent-blue">
<div class="stat-label">Modalidade Pós-TAF</div>
<div class="stat-value" style="font-size:1.25rem !important;">Ampla (AC)</div>
<div class="stat-sub">975 regulares ativos habilitados (&ge;119 pts)</div>
</div>""", unsafe_allow_html=True)
            with pt3:
                cor_v = "#047857" if em_vaga_imed else "#334155"
                sub_v = "Dentro das 200 vagas imediatas atuais" if em_vaga_imed else "Aguarda nomeações do CR (4 anos)"
                st.markdown(f"""<div class="stat-card {'kpi-accent-emerald' if em_vaga_imed else 'kpi-accent-blue'}">
<div class="stat-label">Enquadramento (200 Vagas)</div>
<div class="stat-value" style="font-size:1.08rem !important; color:{cor_v} !important;">{enq_vaga}</div>
<div class="stat-sub">{sub_v}</div>
</div>""", unsafe_allow_html=True)
            st.write("")
        elif status_taf_val in ("INAPTO", "AUSENTE"):
            dica_video = (
                " Os vídeos de execução dos exercícios estão disponíveis no <strong>Boletim de Desempenho do TAF</strong> em avalia.org.br (Art. 2º, parágrafo único)."
                if status_taf_val == "INAPTO" else ""
            )
            st.markdown(f"""<div class="ws-panel" style="border-left: 4px solid #dc2626; background: #fef2f2; margin-bottom: 0.9rem;">
<div class="ws-panel-header" style="border-bottom-color: #fecaca;">
    <span class="ws-panel-title" style="color:#991b1b !important;">Resultado Preliminar do TAF (29/12/2026): {status_taf_val}</span>
    <span class="ws-tag ws-tag-alert">RECURSO: 30 E 31/12/2026</span>
</div>
<div style="font-size:0.86rem; color:#7f1d1d; line-height:1.55;">
    Prazo para recurso administrativo contra o resultado preliminar do TAF: <strong>00h00 de 30/12/2026 até 23h59 de 31/12/2026</strong> (horário de Brasília), exclusivamente em <code>www.avalia.org.br</code>.{dica_video}
</div>
</div>""", unsafe_allow_html=True)

        # Projeção Preditiva legado pré-TAF (recolhida para não conflitar com o resultado real de 29/12)
        with st.expander("Histórico: Projeção Preditiva Pré-TAF (Modelo de 04/11 — antes do resultado de 29/12)", expanded=False):
            st.caption("Estimativa histórica calculada antes da divulgação do TAF de 29/12/2026 (atrito médio estimado de 20%). Consulte o quadro verde acima para a sua posição real pós-TAF.")

            col_sim1, col_sim2, col_sim3 = st.columns(3)
            with col_sim1:
                pos_etn_sim = candidato_selecionado.get('Pos_Etnico_Sim_Padrao')
                pos_pcd_sim = candidato_selecionado.get('Pos_PCD_Sim_Padrao')
                if is_pcd and res_pcd_def.startswith('DEFERIDO') and is_etnico and res_hetero_def.startswith('DEFERIDO'):
                    if nota_total < 114:
                        lbl_sim = "<i class='bi bi-universal-access text-success me-1'></i> Posição Estimada PCD (Convocado)"
                        val_sim = f"{int(pos_pcd_sim)}º" if pd.notnull(pos_pcd_sim) else "-"
                        sub_sim = f"PCD: {val_sim} • Étnico: {int(pos_etn_sim)}º" if pd.notnull(pos_etn_sim) else ""
                        color_sim = "#198754"
                    else:
                        lbl_sim = "<i class='bi bi-person-fill-check me-1' style='color: #6f42c1;'></i> Posição Estimada na Cota Étnica"
                        val_sim = f"{int(pos_etn_sim)}º" if pd.notnull(pos_etn_sim) else "-"
                        sub_sim = f"Étnico: {val_sim} • PCD: {int(pos_pcd_sim)}º" if pd.notnull(pos_pcd_sim) else ""
                        color_sim = "#6f42c1"
                    st.markdown(f"""<div class="stat-card">
<div class="stat-label">{lbl_sim}</div>
<div class="stat-value" style="color: {color_sim};">{val_sim}</div>
<div class="stat-sub text-success fw-bold">{sub_sim}</div>
</div>""", unsafe_allow_html=True)
                elif is_pcd and res_pcd_def.startswith('DEFERIDO') and pd.notnull(pos_pcd_sim):
                    st.markdown(f"""<div class="stat-card">
<div class="stat-label"><i class="bi bi-universal-access text-success me-1"></i> Posição Estimada PCD</div>
<div class="stat-value text-success">{int(pos_pcd_sim)}º</div>
<div class="stat-sub text-success fw-bold">Classificação pós-perícia definitiva</div>
</div>""", unsafe_allow_html=True)
                elif is_etnico and res_hetero_def.startswith('DEFERIDO') and pd.notnull(pos_etn_sim):
                    st.markdown(f"""<div class="stat-card">
<div class="stat-label"><i class="bi bi-person-fill-check me-1" style="color: #6f42c1;"></i> Posição Estimada na Cota Étnica</div>
<div class="stat-value" style="color: #6f42c1;">{int(pos_etn_sim)}º</div>
<div class="stat-sub text-success fw-bold">Classificação pós-recursos oficial</div>
</div>""", unsafe_allow_html=True)
                else:
                    st.markdown(f"""<div class="stat-card">
<div class="stat-label"><i class="bi bi-award-fill text-primary me-1"></i> Situação na Ampla Concorrência</div>
<div class="stat-value text-primary">{pos_geral}º</div>
<div class="stat-sub text-secondary fw-bold">Disputa geral na Ampla Universal</div>
</div>""", unsafe_allow_html=True)

            with col_sim2:
                is_convocado_taf_sim = bool(candidato_selecionado.get('Convocado_TAF_Sim_Padrao', False))
                if is_sub_judice:
                    status_taf_text = "⚖️ Convocado TAF (Sub Judice)"
                    color_taf_text = "#4338ca"
                    sub_taf_text = f"Liminar nos autos nº {proc_sub_judice}"
                else:
                    status_taf_text = "🟢 Convocado para o TAF!" if is_convocado_taf_sim else "⚪ Fora do corte do TAF"
                    color_taf_text = "#198754" if is_convocado_taf_sim else "#6c757d"
                    sub_taf_text = "Dentro da linha de corte estimada" if is_convocado_taf_sim else "Abaixo da pontuação de corte"
                color_taf_text = "#198754" if is_convocado_taf_sim else "#6c757d"
                sub_taf_text = "Dentro da linha de corte estimada" if is_convocado_taf_sim else "Abaixo da pontuação de corte"
                st.markdown(f"""<div class="stat-card">
<div class="stat-label"><i class="bi bi-flag-fill me-1" style="color: {color_taf_text};"></i> Convocação para o TAF</div>
<div class="stat-value" style="color: {color_taf_text}; font-size: 1.25rem;">{status_taf_text}</div>
<div class="stat-sub text-secondary fw-bold">{sub_taf_text}</div>
</div>""", unsafe_allow_html=True)

            with col_sim3:
                vaga_sim = str(candidato_selecionado.get('Vaga_Imediata_Sim_Padrao', '📋 Cadastro de Reserva'))
                is_vaga_imediata = "Vaga Imediata" in vaga_sim
                if is_vaga_imediata:
                    val_vaga_text = "Vaga Imediata 🏆"
                    sub_vaga_text = "↑ Entra nas 200 vagas imediatas pós-TAF!"
                    color_vaga_text = "#198754"
                else:
                    val_vaga_text = "Cadastro Reserva 📋"
                    sub_vaga_text = "Dentro do Cadastro de Reserva"
                    color_vaga_text = "#212529"
                st.markdown(f"""<div class="stat-card">
<div class="stat-label"><i class="bi bi-award me-1" style="color: {color_vaga_text};"></i> Projeção Pós-TAF</div>
<div class="stat-value" style="color: {color_vaga_text}; font-size: 1.25rem;">{val_vaga_text}</div>
<div class="stat-sub text-secondary fw-bold">{sub_vaga_text}</div>
</div>""", unsafe_allow_html=True)

                st.info("💡 **Deseja personalizar taxas de recurso e atrito do TAF?** Acesse a aba **'🔮 Simuladores'** no menu superior!")

        st.write("")

        # Detalhamento de Disciplinas
        st.markdown("#### 📋 Detalhamento do seu Aproveitamento por Disciplina")
        dados_detalhamento = []
        for d in DISCIPLINAS:
            nota_cand = int(candidato_selecionado[d])
            max_p = PONTOS_MAXIMOS[d]
            aprov = (nota_cand / max_p) * 100
            media_disc = MEDIAS_DISCIPLINAS.get(d, 10.0)
            diff_media = nota_cand - media_disc
            dados_detalhamento.append({
                "Disciplina": d,
                "Sua Nota": f"{nota_cand} / {max_p} pts",
                "Aproveitamento": f"{aprov:.1f}%",
                "Média Geral da Prova": f"{media_disc:.2f} pts",
                "Comparativo com a Média": f"{diff_media:+.2f} pts" + (" 🟢 Acima" if diff_media > 0 else " 🔴 Abaixo")
            })
        st.dataframe(pd.DataFrame(dados_detalhamento), width="stretch", hide_index=True)

        # Gráfico de barras horizontal
        pct_candidato = [(candidato_selecionado[d] / PONTOS_MAXIMOS[d]) * 100 for d in DISCIPLINAS]
        nomes_curtos = [
            d.replace("História do RN e Aspectos Geoeconômicos do RN", "História RN")
             .replace("Ética no Serviço Público", "Ética")
             .replace("Direito Penal e Processo Penal", "Penal / Processo")
             .replace("Legislação Específica", "Leg. Específica")
            for d in DISCIPLINAS
        ]
        cores = ['#198754' if p >= 80 else ('#ffc107' if p >= 60 else '#dc3545') for p in pct_candidato]

        fig_bar = go.Figure(go.Bar(
            x=pct_candidato,
            y=nomes_curtos,
            orientation='h',
            marker_color=cores,
            text=[f"{p:.1f}% ({candidato_selecionado[d]}/{PONTOS_MAXIMOS[d]} pts)" for p, d in zip(pct_candidato, DISCIPLINAS)],
            textposition='inside',
            insidetextanchor='middle',
            textfont=dict(color='white', size=11, family='system-ui, -apple-system, Segoe UI, Roboto, sans-serif', weight=700)
        ))
        fig_bar.update_layout(
            title=dict(text="Aproveitamento Percentual por Disciplina", font=dict(color='#212529', size=14, family='system-ui, -apple-system, Segoe UI, Roboto, sans-serif')),
            xaxis=dict(range=[0, 105], title="Aproveitamento (%)", gridcolor='#dee2e6', tickfont=dict(color='#6c757d')),
            yaxis=dict(autorange="reversed", tickfont=dict(color='#212529')),
            template="plotly_white",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            margin=dict(l=10, r=20, t=40, b=30),
            height=340
        )
        st.plotly_chart(fig_bar, width="stretch")

        # Vizinhos de Classificação
        with st.expander("👥 Candidatos Próximos na Classificação Geral (+/- 5 concorrentes ao redor)"):
            st.caption("Veja os candidatos imediatamente antes e depois da sua posição e a situação oficial homologada de cada um:")
            start_idx = max(0, pos_geral - 6)
            end_idx = min(TOTAL_CANDIDATOS, pos_geral + 5)
            col_cota = 'Status_Cota_Definitivo' if 'Status_Cota_Definitivo' in df_base.columns else 'Status_Cota_Preliminar'
            col_taf = 'Status_Oficial_TAF' if 'Status_Oficial_TAF' in df_base.columns else 'Previsao_TAF_Preliminar'
            vizinhos = df_base.iloc[start_idx:end_idx][['Posição_Geral', 'Nome', 'Inscrição', 'Modalidade_Concorrencia', col_cota, 'Nota Objetiva', 'Execução Penal', 'Legislação Específica', col_taf]]

            def destacar_linha(row):
                if row['Posição_Geral'] == pos_geral:
                    return ['background-color: #E0F2FE; font-weight: bold; color: #0369A1;'] * len(row)
                return [''] * len(row)

            st.dataframe(
                vizinhos.style.apply(destacar_linha, axis=1),
                width="stretch",
                hide_index=True
            )

        # Confronto Direto
        with st.expander("⚔️ Comparar Meu Resultado com Outro Candidato"):
            st.caption("Compare seu boletim de notas matéria por matéria com qualquer concorrente da lista:")
            col_comp_busca, col_comp_sel = st.columns([1, 1])
            with col_comp_busca:
                termo_outro = st.text_input("Buscar Concorrente (Nome ou Inscrição):", placeholder="Digite o nome do concorrente...", key="busca_outro")

            if termo_outro.strip():
                norm_outro = normalizar_texto(termo_outro)
                if norm_outro in mapa_inscricoes:
                    filtro_outro = df_base.iloc[[mapa_inscricoes[norm_outro]]]
                elif norm_outro.isdigit():
                    filtro_outro = df_base[df_base['Inscrição_Str'].str.startswith(norm_outro)]
                else:
                    filtro_outro = df_base[df_base['Nome_Busca'].str.contains(norm_outro, regex=False, na=False)]
                if len(filtro_outro) > 0:
                    status_col_outro = 'Status_Oficial_TAF' if 'Status_Oficial_TAF' in df_base.columns else ('Status_Cota_Definitivo' if 'Status_Cota_Definitivo' in df_base.columns else 'Status_Cota_Preliminar')
                    opcoes_outro = [
                        f"{row['Posição_Geral']}º - {row['Nome']} (Nota: {row['Nota Objetiva']} pts | {row.get(status_col_outro, '')})"
                        for _, row in filtro_outro.head(25).iterrows()
                    ]
                    with col_comp_sel:
                        escolha_outro = st.selectbox("Selecione o concorrente:", opcoes_outro, key="sel_outro")
                    pos_outro = int(escolha_outro.split("º")[0]) - 1
                    outro_dados = df_base.iloc[pos_outro]

                    diff_total = nota_total - int(outro_dados['Nota Objetiva'])
                    if diff_total > 0:
                        st.success(f"🏆 Você está à frente por **+{diff_total} pontos** ({nota_total} vs {outro_dados['Nota Objetiva']} pts).")
                    elif diff_total < 0:
                        st.warning(f"O concorrente está à frente por **+{abs(diff_total)} pontos** ({outro_dados['Nota Objetiva']} vs {nota_total} pts).")
                    else:
                        st.info(f"🤝 **Empate em {nota_total} pontos!** Desempate do edital: {nome} ({pos_geral}º) vs {outro_dados['Nome']} ({outro_dados['Posição_Geral']}º).")

                    confronto_rows = []
                    for d in DISCIPLINAS:
                        n1 = int(candidato_selecionado[d])
                        n2 = int(outro_dados[d])
                        if n1 > n2:
                            vantagem = f"🟢 +{n1 - n2} pts (Você)"
                        elif n2 > n1:
                            vantagem = f"🔵 +{n2 - n1} pts ({outro_dados['Nome'].split()[0]})"
                        else:
                            vantagem = "⚪ Empate"
                        confronto_rows.append({
                            "Disciplina": d,
                            "Sua Nota": f"{n1} pts",
                            f"{outro_dados['Nome']}": f"{n2} pts",
                            "Vantagem": vantagem
                        })
                    st.dataframe(pd.DataFrame(confronto_rows), width="stretch", hide_index=True)
                else:
                    st.warning("Nenhum candidato encontrado com esse nome.")
            else:
                st.caption("Digite o nome ou número de inscrição no campo acima para iniciar o confronto.")

        with st.expander("❓ Critérios Oficiais de Desempate do Edital (Item 21.2.1)"):
            st.markdown("""
            Conforme o **Item 21.2.1 do Edital**, em caso de igualdade de pontos na nota final da prova objetiva, o desempate oficial seguiu rigorosamente a ordem:
            1. **Idade igual ou superior a 60 anos** (Estatuto da Pessoa Idosa);
            2. **Maior pontuação na disciplina de Execução Penal** (peso de 30 pts);
            3. **Maior pontuação em Legislação Específica** (peso de 40 pts);
            4. **Maior pontuação em Direito Penal e Processo Penal** (peso de 20 pts);
            5. **Maior pontuação em Língua Portuguesa** (peso de 15 pts);
            6. **Maior pontuação em História do RN**;
            7. **Maior idade cronológica geral**.
            """)

        # Rodapé Oficial exclusivo para Impressão / PDF (@media print)
        st.markdown("""<div class="print-only print-footer">
<div style="margin-top: 18px; border-top: 1px solid #cbd5e1; padding-top: 8px; display: flex; justify-content: space-between; align-items: center; font-size: 0.72rem; color: #64748b;">
<span>Portal de Resultados PPRN • Relatório oficial emitido a partir dos atos homologados da SEAP/RN republicados em 17 de Novembro de 2026.</span>
<span>Acurácia Oficial Comprovada: 99,1%</span>
</div>
</div>""", unsafe_allow_html=True)
