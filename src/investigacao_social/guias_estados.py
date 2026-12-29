"""
Guia Detalhado por Estado (RN, CE, PB e PE) para a Investigação Social da Polícia Penal RN.
Destaca peculiaridades críticas locais, restrições de RG de outro estado, prazos curtos de validade (ex.: 30 dias TJPB),
unificação de antecedentes no TJRN e procedimentos presenciais quando o sistema online bloqueia a emissão.
"""

import os
import pandas as pd
import streamlit as st

from src.investigacao_social.dados_is import DADOS_ESTADOS_IS, LINK_SISCERT_PCRN, OFICIO_PCIRN_ITEP_PATH


QUADRO_COMPARATIVO_ESTADOS = [
    {
        "Exigência do Edital (Item 17.3.1)": "Justiça Estadual — Cível, Criminal, Execução Penal e Interdição/Tutela (d, e, f)",
        "RN (Rio Grande do Norte)": "App oficial Justiç@RN (TJRN) — 100% gratuito",
        "CE (Ceará)": "Portal SIRECE (TJCE — 1º e 2º graus) — gratuito",
        "PB (Paraíba)": "Sistema CERTO / App TJPB Cidadão — gratuito (ATENÇÃO: validade 30 dias!)",
        "PE (Pernambuco)": "Portal Certidões Unificadas TJPE (1º e 2º graus) — gratuito",
    },
    {
        "Exigência do Edital (Item 17.3.1)": "Justiça Militar Estadual — Auditoria Militar (e, h)",
        "RN (Rio Grande do Norte)": "App Justiç@RN (TJRN — Vara da Auditoria Militar)",
        "CE (Ceará)": "Portal SIRECE (TJCE — Auditoria Militar)",
        "PB (Paraíba)": "Sistema CERTO (TJPB — opção Militar)",
        "PE (Pernambuco)": "Certidão Criminal Unificada 1º/2º Graus (TJPE)",
    },
    {
        "Exigência do Edital (Item 17.3.1)": "Antecedentes Polícia Civil e Instituto de Identificação (g, j)",
        "RN (Rio Grande do Norte)": "PCRN (SISCERT online) + Ofício PCIRN/ITEP (Portaria 013/2018) + Certidão TJRN",
        "CE (Ceará)": "Online na SSPDS/PEFOCE (exige RG-CE); sem RG-CE: presencial no Vapt Vupt / PEFOCE",
        "PB (Paraíba)": "Portal PCPB ou presencial nos postos do IPC nas Casas da Cidadania (suporte: geicc@ssp.pb.gov.br)",
        "PE (Pernambuco)": "Online na SDS-PE/IITB (exige RG-PE); sem RG-PE: presencial no Expresso Cidadão / Sede IITB",
    },
    {
        "Exigência do Edital (Item 17.3.1)": "Esfera Polícia Militar / Corregedoria Estadual (g)",
        "RN (Rio Grande do Norte)": "Civis: Auditoria Militar TJRN + Decl. 'l' | Militares: DP/Corregedoria PMRN",
        "CE (Ceará)": "Civis: Auditoria Militar TJCE + Decl. 'l' | Servidores Seg.: Certidão online CGD-CE",
        "PB (Paraíba)": "Civis: Certidão Militar CERTO/TJPB + Decl. 'l' | Militares: Corregedoria PMPB",
        "PE (Pernambuco)": "Civis: Certidão Criminal/Militar TJPE + Decl. 'l' | Servidores Seg.: Corregedoria SDS-PE",
    },
    {
        "Exigência do Edital (Item 17.3.1)": "Justiça Federal — 1º e 2º Graus Cível e Criminal (e)",
        "RN (Rio Grande do Norte)": "TRF5 Regional (certidoes.trf5.jus.br) — cobre RN, CE, PB e PE juntos!",
        "CE (Ceará)": "TRF5 Regional (certidoes.trf5.jus.br) — cobre RN, CE, PB e PE juntos!",
        "PB (Paraíba)": "TRF5 Regional (certidoes.trf5.jus.br) — cobre RN, CE, PB e PE juntos!",
        "PE (Pernambuco)": "TRF5 Regional (certidoes.trf5.jus.br) — cobre RN, CE, PB e PE juntos!",
    },
    {
        "Exigência do Edital (Item 17.3.1)": "Cartórios de Protesto de Títulos — últimos 5 anos (d)",
        "RN (Rio Grande do Norte)": "CENPROT (certidão PDF 5 anos) ou Central IEPTB-RN (cartoriosdeprotestorn.com.br)",
        "CE (Ceará)": "CENPROT / IEPTB-CE ou Distribuidor Ossian Araripe (em Fortaleza)",
        "PB (Paraíba)": "CENPROT (marcar todos os cartórios da cidade; ex.: 1º e 2º Protesto em João Pessoa)",
        "PE (Pernambuco)": "CENPROT (marcar todos os tabelionatos da comarca; ex.: ofícios do Recife / Interior)",
    },
]


def _render_painel_uf(uf: str):
    est = DADOS_ESTADOS_IS[uf]

    st.markdown(
        f"""
        <div class="ws-panel" style="border-left: 4px solid #0f172a;">
            <div class="ws-panel-header">
                <span class="ws-panel-title">{est['nome']} ({uf}) — Panorama e Peculiaridades Locais</span>
                <span class="ws-code">{est['trf']}</span>
            </div>
            <div style="font-size:0.83rem; color:#334155; margin-bottom:8px;">
                <strong>Capital e principais comarcas:</strong> {est['principais_polos']}<br>
                <strong>Regra crítica de validade neste Estado:</strong> <span style="color:#991b1b; font-weight:600;">{est['validade_critica']}</span>
            </div>
            <div style="background:#fffbeb; border:1px solid #fde68a; border-radius:5px; padding:9px 12px; font-size:0.82rem; color:#78350f; line-height:1.55;">
                <strong>Peculiaridades de {est['nome']} que você precisa observar antes de emitir:</strong>
                <ul style="margin:5px 0 0 0; padding-left:18px;">
                    {''.join(f'<li style="margin-bottom:4px; color:#78350f;">{p}</li>' for p in est['resumo_peculiaridades'])}
                </ul>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    for doc in est["documentos"]:
        st.markdown(
            f"""
            <div class="ws-panel" style="padding:0.85rem 1.05rem; margin-bottom:0.45rem;">
                <div class="ws-panel-header" style="margin-bottom:0.45rem; padding-bottom:0.4rem;">
                    <div>
                        <span class="ws-tag ws-tag-dark">{doc['alinea']}</span>
                        <strong style="margin-left:6px; font-size:0.93rem; color:#0f172a;">{doc['titulo']}</strong>
                    </div>
                    <div style="display:flex; gap:6px; flex-wrap:wrap;">
                        <span class="ws-code">{doc['canal']}</span>
                        <span class="ws-tag">{doc['custo']}</span>
                    </div>
                </div>
                <div style="font-size:0.82rem; color:#475569; margin-bottom:6px;">
                    <strong>Órgão:</strong> {doc['orgao']} • <strong>Validade:</strong> {doc['validade_regra']}
                </div>
                <div style="font-size:0.83rem; color:#1e293b; line-height:1.55; white-space:pre-line; background:#f8fafc; border:1px solid #e2e8f0; border-radius:4px; padding:8px 10px;">
                    {doc['como_obter']}
                </div>
                <div style="font-size:0.8rem; color:#991b1b; margin-top:6px;">
                    <strong>Atenção:</strong> {doc['alerta']}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        c1, c2 = st.columns(2)
        with c1:
            if doc.get("url_primaria"):
                st.link_button(f"{doc['label_url_primaria']} ↗", url=doc["url_primaria"], width="stretch")
        with c2:
            if doc.get("url_secundaria"):
                st.link_button(f"{doc['label_url_secundaria']} ↗", url=doc["url_secundaria"], width="stretch")
        if doc["id"] == "rn_itep_pcrn_unificacao" and os.path.exists(OFICIO_PCIRN_ITEP_PATH):
            with open(OFICIO_PCIRN_ITEP_PATH, "rb") as f_itep:
                st.download_button(
                    "Baixar Ofício Circular nº 23/2026 PCIRN/ITEP (Cita Portaria nº 013/2018-GDG-ITEP) [.PDF]",
                    data=f_itep.read(),
                    file_name="Oficio_Circular_23_2026_PCIRN_ITEP_Portaria_013_2018.pdf",
                    mime="application/pdf",
                    key=f"dl_itep_uf_{uf}",
                    width="stretch",
                )
        st.markdown('<div style="height:6px;"></div>', unsafe_allow_html=True)


def render_secao_estados():
    """Renderiza o guia estado por estado (RN, CE, PB e PE) e matriz comparativa interestadual."""
    st.markdown(
        """
        <div class="ws-panel" style="border-left: 4px solid #16a34a;">
            <div class="ws-panel-header">
                <span class="ws-panel-title">Vantagem Regional para Candidatos de RN, CE, PB e PE: Justiça Federal Unificada (TRF5)</span>
                <span class="ws-code">5ª REGIÃO</span>
            </div>
            <div style="font-size:0.84rem; color:#1e293b; line-height:1.55;">
                Os quatro estados (<strong>Rio Grande do Norte, Ceará, Paraíba e Pernambuco</strong>) estão sob jurisdição do mesmo
                <strong>Tribunal Regional Federal da 5ª Região (TRF5)</strong>. Isso significa que, ao emitir a
                <strong>Certidão Regional Cível</strong> e a <strong>Certidão Regional Criminal</strong> em
                <code>certidoes.trf5.jus.br</code>, o documento já certifica simultaneamente o 2º Grau (TRF5) e todas as Seções Judiciárias
                dos 4 estados (JFRN, JFCE, JFPB e JFPE)!
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    uf_qp = str(st.query_params.get("uf", "")).strip().upper()
    mapa_tabs = [
        ("RN", "Rio Grande do Norte (RN)"),
        ("CE", "Ceará (CE)"),
        ("PB", "Paraíba (PB)"),
        ("PE", "Pernambuco (PE)"),
        ("COMP", "Comparativo RN × CE × PB × PE"),
    ]
    if uf_qp in ("RN", "CE", "PB", "PE"):
        mapa_tabs.sort(key=lambda item: 0 if item[0] == uf_qp else 1)

    tabs = st.tabs([lbl for _, lbl in mapa_tabs])
    for tab_obj, (codigo, _) in zip(tabs, mapa_tabs):
        with tab_obj:
            if codigo != "COMP":
                _render_painel_uf(codigo)
                continue
            st.markdown("##### Matriz Comparativa de Órgãos Emissores e Peculiaridades (RN, CE, PB e PE)")
            st.dataframe(pd.DataFrame(QUADRO_COMPARATIVO_ESTADOS), width="stretch", hide_index=True)

            st.markdown(
                """
                <div class="ws-panel" style="margin-top:0.75rem;">
                    <div class="ws-panel-header">
                        <span class="ws-panel-title">Protocolo Prático quando o Site Online Bloqueia por Homônimo ou RG de Outra UF</span>
                        <span class="ws-code">PLANO DE CONTINGÊNCIA</span>
                    </div>
                    <div style="font-size:0.83rem; color:#334155; line-height:1.6;">
                        <strong>1. Teste todas as emissões gratuitas imediatamente:</strong> Se o seu nome tiver homônimo em algum Tribunal de Justiça,
                        a emissão automática é bloqueada e a certidão passa para conferência manual de servidor (prazo médio de 2 a 7 dias úteis).<br>
                        <strong>2. Morou em CE, PB ou PE, mas seu RG foi emitido em outro estado:</strong> Os sistemas online da
                        <strong>SSPDS/PEFOCE-CE</strong> e da <strong>SDS/IITB-PE</strong> validam o dígito da carteira local. Sem RG daquele estado,
                        você precisará solicitar presencialmente (Vapt Vupt/PEFOCE no CE; Expresso Cidadão/IITB em PE; Casa da Cidadania/IPC na PB) ou via canal oficial de identificação criminal.<br>
                        <strong>3. Morou em mais de uma cidade/estado nos últimos 5 anos:</strong> Como o formulário da banca Avalia disponibiliza um campo de upload PDF por alínea,
                        <strong>unifique todas as certidões referentes àquela mesma alínea em um único arquivo PDF multipágina</strong>, na ordem cronológica das residências declaradas na Alínea <code>m</code>, garantindo que o PDF final abra sem senha.
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
