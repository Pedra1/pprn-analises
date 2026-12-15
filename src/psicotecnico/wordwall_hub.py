"""
Hub de Prática Externa e Visualizador Integrado das 17 Atividades Wordwall,
pareadas diretamente com os simuladores nativos cronometrados equivalentes da estação.
"""

import streamlit as st
import streamlit.components.v1 as components


WORDWALL_CATALOGO = [
    {
        "id": "g38",
        "codigo": "G-38",
        "titulo": "G-38 — Teste Não-Verbal de Inteligência",
        "grupo": "Matrizes e Fator G",
        "url": "https://wordwall.net/pt/resource/35833479/g-38",
        "resource_id": "35833479",
        "nativo_key": ("raciocinio_nv", "g38"),
        "resumo": "38 matrizes figurais com lacuna '(   )' e 6 opções numeradas.",
    },
    {
        "id": "og36",
        "codigo": "OG-36",
        "titulo": "OG-36 (G-36) — Matrizes Não-Verbais",
        "grupo": "Matrizes e Fator G",
        "url": "https://wordwall.net/play/34028/481/338",
        "resource_id": "34028481",
        "nativo_key": ("raciocinio_nv", "g36"),
        "resumo": "36 problemas visuais progressivos de identidade, analogia e decomposição.",
    },
    {
        "id": "raven",
        "codigo": "RAVEN",
        "titulo": "Matrizes Progressivas de Raven (Escala Geral)",
        "grupo": "Matrizes e Fator G",
        "url": "https://wordwall.net/play/33972/579/746",
        "resource_id": "33972579",
        "nativo_key": ("raciocinio_nv", "raven"),
        "resumo": "Séries A a E de completamento de padrões contínuos e permutação matricial.",
    },
    {
        "id": "wmt2",
        "codigo": "WMT-2",
        "titulo": "WMT-2 — Matrizes de Viena 2",
        "grupo": "Matrizes e Fator G",
        "url": "https://wordwall.net/play/33968/410/847",
        "resource_id": "33968410",
        "nativo_key": ("raciocinio_nv", "wmt2"),
        "resumo": "18 matrizes 3×3 condensadas com 8 alternativas figurais.",
    },
    {
        "id": "mig",
        "codigo": "MIG",
        "titulo": "MIG — Medida de Inteligência Geral",
        "grupo": "Matrizes e Fator G",
        "url": "https://wordwall.net/play/33973/590/421",
        "resource_id": "33973590",
        "nativo_key": ("raciocinio_nv", "mig"),
        "resumo": "28 problemas não-verbais de sequências e matrizes analógicas em 15 minutos.",
    },
    {
        "id": "tignv",
        "codigo": "TIG-NV",
        "titulo": "TIG-NV — Teste de Inteligência Geral Não-Verbal",
        "grupo": "Matrizes e Fator G",
        "url": "https://wordwall.net/play/33998/416/46",
        "resource_id": "33998416",
        "nativo_key": ("raciocinio_nv", "tig_nv"),
        "resumo": "Classificação conceitual e invariância topológica em tríades figurais.",
    },
    {
        "id": "beta3",
        "codigo": "BETA-3",
        "titulo": "BETA-III — Raciocínio Matricial",
        "grupo": "Matrizes e Fator G",
        "url": "https://wordwall.net/play/33931/004/825",
        "resource_id": "33931004",
        "nativo_key": ("raciocinio_nv", "beta3"),
        "resumo": "25 quadros matriciais rápidos 2×2 com 5 alternativas (5 minutos).",
    },
    {
        "id": "r1b",
        "codigo": "R1-B",
        "titulo": "R-1 (Forma B) — Inteligência Não-Verbal",
        "grupo": "Matrizes e Fator G",
        "url": "https://wordwall.net/play/34357/290/568",
        "resource_id": "34357290",
        "nativo_key": ("raciocinio_nv", "r1_b"),
        "resumo": "40 itens figurais progredindo de simetria/textura a matrizes lógicas.",
    },
    {
        "id": "d70",
        "codigo": "D-70",
        "titulo": "D-70 — Teste dos Dominós",
        "grupo": "Dominós e Relógios",
        "url": "https://wordwall.net/play/34336/826/778",
        "resource_id": "34336826",
        "nativo_key": ("raciocinio_nv", "d70"),
        "resumo": "44 problemas de séries, matrizes e estrelas de dominós em base 7 (0 a 6).",
    },
    {
        "id": "relogios",
        "codigo": "REL-C",
        "titulo": "Relógios (Forma C — BGFM-4)",
        "grupo": "Dominós e Relógios",
        "url": "https://wordwall.net/play/34115/007/706",
        "resource_id": "34115007",
        "nativo_key": ("raciocinio_nv", "relogios_c"),
        "resumo": "Progressão independente de ponteiros de hora e minuto em relógios analógicos.",
    },
    {
        "id": "bpr5_rv",
        "codigo": "BPR5-RV",
        "titulo": "BPR-5 — Raciocínio Verbal (RV)",
        "grupo": "Bateria BPR-5 e Inferência",
        "url": "https://wordwall.net/pt/resource/34226482/bpr-5-rv",
        "resource_id": "34226482",
        "nativo_key": ("bpr_tsp", "bpr5_rv"),
        "resumo": "25 analogias verbais de 4 termos em 10 minutos.",
    },
    {
        "id": "bpr5_re",
        "codigo": "BPR5-RE",
        "titulo": "BPR-5 — Raciocínio Espacial (RE — Cubos)",
        "grupo": "Bateria BPR-5 e Inferência",
        "url": "https://wordwall.net/pt/resource/35347498/bor-5-re",
        "resource_id": "35347498",
        "nativo_key": ("bpr_tsp", "bpr5_re"),
        "resumo": "20 problemas de montagem e rotação tridimensional de cubos planificados.",
    },
    {
        "id": "bpr5_ra",
        "codigo": "BPR5-RA",
        "titulo": "BPR-5 — Raciocínio Abstrato (RA)",
        "grupo": "Bateria BPR-5 e Inferência",
        "url": "https://wordwall.net/pt/resource/34247846/bpr5-ra",
        "resource_id": "34247846",
        "nativo_key": ("bpr_tsp", "bpr5_ra"),
        "resumo": "25 analogias geométricas de transformação A -> B :: C -> ? em 12 minutos.",
    },
    {
        "id": "tri",
        "codigo": "TRI",
        "titulo": "TRI — Teste de Raciocínio Inferencial",
        "grupo": "Bateria BPR-5 e Inferência",
        "url": "https://wordwall.net/pt/resource/94678798/tri",
        "resource_id": "94678798",
        "nativo_key": ("bpr_tsp", "tri"),
        "resumo": "Dedução lógica formal, condicionais e conclusões necessárias.",
    },
    {
        "id": "tsp_memo_estudo",
        "codigo": "TSP-EST",
        "titulo": "TSP Memória — Estudo de Rostos e Nomes",
        "grupo": "Memória Fisionômica e Rostos",
        "url": "https://wordwall.net/play/33622/964/944",
        "resource_id": "33622964",
        "nativo_key": ("memoria", "tsp_rostos"),
        "resumo": "Prancha de memorização de retratos associados a nomes e sobrenomes.",
    },
    {
        "id": "tsp_memo_teste",
        "codigo": "TSP-TST",
        "titulo": "TSP Memória — Caderno de Reconhecimento",
        "grupo": "Memória Fisionômica e Rostos",
        "url": "https://wordwall.net/play/34029/098/525",
        "resource_id": "34029098",
        "nativo_key": ("memoria", "tsp_rostos"),
        "resumo": "36 itens de reconhecimento fisionômico com 4 nomes + 'Não foi mostrado'.",
    },
    {
        "id": "mvr",
        "codigo": "MVR",
        "titulo": "MVR — Memória Visual de Rostos",
        "grupo": "Memória Fisionômica e Rostos",
        "url": "https://wordwall.net/play/34028/976/768",
        "resource_id": "34028976",
        "nativo_key": ("memoria", "mvr_faces"),
        "resumo": "Memorização e reconhecimento de faces sob mudança de contexto e ângulo.",
    },
]


def render_secao_wordwall():
    """Renderiza o Hub das 17 atividades Wordwall com player embutido e salto para simulador nativo."""
    st.markdown(
        """
        <div class="ws-panel">
            <div class="ws-panel-header">
                <span class="ws-panel-title">Repositório de Prática Wordwall + Equivalentes Nativos Cronometrados</span>
                <span class="ws-code">17 INSTRUMENTOS</span>
            </div>
            <div style="font-size:0.84rem; color:#334155; line-height:1.5;">
                Abaixo estão organizados todos os 17 cadernos públicos do Wordwall por construto cognitivo.
                Você pode <strong>executar a atividade diretamente no quadro interativo abaixo</strong>, abrir em guia dedicada
                no navegador ou acionar em 1 clique o <strong>Simulador Nativo Cronometrado</strong> correspondente desta plataforma
                (com geração ilimitada de novas folhas, cronômetro regressivo de sala e cálculo de percentil).
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    c_grp, c_item, c_embed = st.columns([1.2, 2.0, 1.1])
    grupos = ["Todos os Grupos"] + sorted(list({x["grupo"] for x in WORDWALL_CATALOGO}))
    with c_grp:
        grp_sel = st.selectbox("Filtrar por família:", options=grupos, key="ww_grp_filter")

    filtrados = [
        x for x in WORDWALL_CATALOGO if grp_sel == "Todos os Grupos" or x["grupo"] == grp_sel
    ]
    with c_item:
        item_sel = st.selectbox(
            "Atividade selecionada para visualização:",
            options=filtrados,
            format_func=lambda x: f"[{x['codigo']}] {x['titulo']}",
            key="ww_item_sel",
        )
    with c_embed:
        st.write("")
        modo_player = st.toggle("Carregar player embutido", value=True, key="ww_toggle_iframe")

    # Barra de ações da atividade ativa
    a1, a2 = st.columns(2)
    with a1:
        st.link_button(
            f"Abrir {item_sel['codigo']} Direto no Wordwall ↗",
            url=item_sel["url"],
            width="stretch",
        )
    with a2:
        if st.button(
            f"Treinar {item_sel['codigo']} no Simulador Nativo Cronometrado →",
            key=f"ww_jump_native_{item_sel['id']}",
            type="primary",
            width="stretch",
        ):
            suite, sub = item_sel["nativo_key"]
            st.session_state["psico_catalogo_preset"] = (suite, sub)
            st.session_state["psico_secao_ativa"] = "catalogo"
            st.rerun()

    if modo_player:
        # Wordwall aceita carregamento direto da URL /play/ ou /pt/resource/ quando o navegador do usuário tem acesso externo
        url_frame = item_sel["url"]
        html_frame = f"""
        <div style="border:1px solid #cbd5e1; border-radius:6px; overflow:hidden; background:#0f172a;">
            <div style="padding:6px 12px; background:#0f172a; color:#cbd5e1; font-family:sans-serif; font-size:12px; display:flex; justify-content:space-between;">
                <span><strong>{item_sel['codigo']}</strong> — {item_sel['titulo']}</span>
                <a href="{url_frame}" target="_blank" rel="noopener" style="color:#93c5fd; text-decoration:none; font-weight:600;">Abrir em tela cheia ↗</a>
            </div>
            <iframe src="{url_frame}" width="100%" height="520" style="border:0; background:#ffffff;" allowfullscreen></iframe>
        </div>
        """
        components.html(html_frame, height=565, scrolling=False)
        st.caption(
            "Nota: Caso o navegador bloqueie cookies de terceiros no quadro embutido do Wordwall, "
            "utilize o botão 'Abrir Direto no Wordwall ↗' acima para tela cheia."
        )

    st.markdown("##### Índice Completo das 17 Atividades")
    cols = st.columns(2)
    for idx, it in enumerate(filtrados):
        with cols[idx % 2]:
            st.markdown(
                f"""
                <div class="ws-panel" style="padding:0.75rem 0.95rem; margin-bottom:0.55rem;">
                    <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
                        <div>
                            <span class="ws-code">{it['codigo']}</span>
                            <strong style="font-size:0.88rem; margin-left:6px; color:#0f172a;">{it['titulo']}</strong>
                        </div>
                        <a href="{it['url']}" target="_blank" rel="noopener" style="font-size:0.78rem; font-weight:700; color:#2563eb; text-decoration:none;">Wordwall ↗</a>
                    </div>
                    <div style="font-size:0.79rem; color:#475569; margin-top:4px;">{it['resumo']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
