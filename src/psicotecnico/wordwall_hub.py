"""
Hub de Prática Externa e Visualizador Oficial Embutido (/embed/) das Atividades Wordwall,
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
        "embed_url": "https://wordwall.net/pt/embed/66c30c7f4e4e40f98dd42a2d2155d14d?themeId=26&ref=oembed",
        "nativo_key": ("raciocinio_nv", "g38"),
        "resumo": "38 matrizes figurais com lacuna '(   )' e 6 opções numeradas.",
    },
    {
        "id": "og36",
        "codigo": "OG-36",
        "titulo": "OG-36 (G-36) — Matrizes Não-Verbais",
        "grupo": "Matrizes e Fator G",
        "url": "https://wordwall.net/play/34028/481/338",
        "embed_url": "https://wordwall.net/embed/play/34028/481/338?ref=oembed",
        "nativo_key": ("raciocinio_nv", "g36"),
        "resumo": "36 problemas visuais progressivos de identidade, analogia e decomposição.",
    },
    {
        "id": "raven",
        "codigo": "RAVEN",
        "titulo": "Matrizes Progressivas de Raven (Escala Geral)",
        "grupo": "Matrizes e Fator G",
        "url": "https://wordwall.net/play/33972/579/746",
        "embed_url": "https://wordwall.net/embed/play/33972/579/746?ref=oembed",
        "nativo_key": ("raciocinio_nv", "raven"),
        "resumo": "Séries A a E de completamento de padrões contínuos e permutação matricial.",
    },
    {
        "id": "wmt2",
        "codigo": "WMT-2",
        "titulo": "WMT-2 — Matrizes de Viena 2",
        "grupo": "Matrizes e Fator G",
        "url": "https://wordwall.net/play/33968/410/847",
        "embed_url": "https://wordwall.net/embed/play/33968/410/847?ref=oembed",
        "nativo_key": ("raciocinio_nv", "wmt2"),
        "resumo": "18 matrizes 3×3 condensadas com 8 alternativas figurais.",
    },
    {
        "id": "mig",
        "codigo": "MIG",
        "titulo": "MIG — Medida de Inteligência Geral",
        "grupo": "Matrizes e Fator G",
        "url": "https://wordwall.net/play/33973/590/421",
        "embed_url": "https://wordwall.net/embed/play/33973/590/421?ref=oembed",
        "nativo_key": ("raciocinio_nv", "mig"),
        "resumo": "28 problemas não-verbais de sequências e matrizes analógicas em 15 minutos.",
    },
    {
        "id": "tignv",
        "codigo": "TIG-NV",
        "titulo": "TIG-NV — Teste de Inteligência Geral Não-Verbal",
        "grupo": "Matrizes e Fator G",
        "url": "https://wordwall.net/play/33998/416/46",
        "embed_url": None,
        "nativo_key": ("raciocinio_nv", "tig_nv"),
        "resumo": "Classificação conceitual em tríades figurais (link Wordwall indisponível/404 — use o simulador nativo).",
    },
    {
        "id": "beta3",
        "codigo": "BETA-3",
        "titulo": "BETA-III — Raciocínio Matricial",
        "grupo": "Matrizes e Fator G",
        "url": "https://wordwall.net/play/33931/004/825",
        "embed_url": "https://wordwall.net/embed/play/33931/004/825?ref=oembed",
        "nativo_key": ("raciocinio_nv", "beta3"),
        "resumo": "25 quadros matriciais rápidos 2×2 com 5 alternativas (5 minutos).",
    },
    {
        "id": "r1b",
        "codigo": "R1-B",
        "titulo": "R-1 (Forma B) — Inteligência Não-Verbal",
        "grupo": "Matrizes e Fator G",
        "url": "https://wordwall.net/play/34357/290/568",
        "embed_url": "https://wordwall.net/embed/play/34357/290/568?ref=oembed",
        "nativo_key": ("raciocinio_nv", "r1_b"),
        "resumo": "40 itens figurais progredindo de simetria/textura a matrizes lógicas.",
    },
    {
        "id": "tri",
        "codigo": "TRI",
        "titulo": "TRI — Teste Rápido de Inteligência (Matrizes 5 min)",
        "grupo": "Matrizes e Fator G",
        "url": "https://wordwall.net/pt/resource/94678798/tri",
        "embed_url": "https://wordwall.net/pt/embed/e64129494c9d4c328f00285c8894e2b1?themeId=1&ref=oembed",
        "nativo_key": ("raciocinio_nv", "tri_visual"),
        "resumo": "15 matrizes rápidas visuais com 4 alternativas (a–d) em 5 minutos.",
    },
    {
        "id": "d70",
        "codigo": "D-70",
        "titulo": "D-70 — Teste dos Dominós",
        "grupo": "Dominós e Relógios",
        "url": "https://wordwall.net/play/34336/826/778",
        "embed_url": "https://wordwall.net/embed/play/34336/826/778?ref=oembed",
        "nativo_key": ("raciocinio_nv", "d70"),
        "resumo": "44 problemas de séries, matrizes e estrelas de dominós em base 7 (0 a 6).",
    },
    {
        "id": "relogios",
        "codigo": "REL-C",
        "titulo": "Relógios (Forma C — BGFM-4)",
        "grupo": "Dominós e Relógios",
        "url": "https://wordwall.net/play/34115/007/706",
        "embed_url": "https://wordwall.net/embed/play/34115/007/706?ref=oembed",
        "nativo_key": ("raciocinio_nv", "relogios_c"),
        "resumo": "Progressão independente de ponteiros de hora e minuto em relógios analógicos.",
    },
    {
        "id": "bpr5_rv",
        "codigo": "BPR5-RV",
        "titulo": "BPR-5 — Raciocínio Verbal (RV)",
        "grupo": "Bateria BPR-5",
        "url": "https://wordwall.net/pt/resource/34226482/bpr-5-rv",
        "embed_url": "https://wordwall.net/pt/embed/10c6e988eaa6455d9289bfeb75b090dd?themeId=1&ref=oembed",
        "nativo_key": ("bpr_tsp", "bpr5_rv"),
        "resumo": "25 analogias verbais de 4 termos em 10 minutos.",
    },
    {
        "id": "bpr5_re",
        "codigo": "BPR5-RE",
        "titulo": "BPR-5 — Raciocínio Espacial (RE — Cubos 3D)",
        "grupo": "Bateria BPR-5",
        "url": "https://wordwall.net/pt/resource/35347498/bor-5-re",
        "embed_url": None,
        "nativo_key": ("bpr_tsp", "bpr5_re"),
        "resumo": "20 cubos 3D planificados (link Wordwall indisponível/404 — use o simulador nativo 3D).",
    },
    {
        "id": "bpr5_ra",
        "codigo": "BPR5-RA",
        "titulo": "BPR-5 — Raciocínio Abstrato (RA)",
        "grupo": "Bateria BPR-5",
        "url": "https://wordwall.net/pt/resource/34247846/bpr5-ra",
        "embed_url": "https://wordwall.net/pt/embed/9b86c1ffe87349ed9a2c5e2e4a37bb65?themeId=1&ref=oembed",
        "nativo_key": ("bpr_tsp", "bpr5_ra"),
        "resumo": "25 analogias geométricas de transformação A -> B :: C -> ? em 12 minutos.",
    },
    {
        "id": "tsp_memo_estudo",
        "codigo": "TSP-EST",
        "titulo": "TSP Memória — Estudo de Rostos e Nomes",
        "grupo": "Memória Fisionômica e Rostos",
        "url": "https://wordwall.net/play/33622/964/944",
        "embed_url": "https://wordwall.net/embed/play/33622/964/944?ref=oembed",
        "nativo_key": ("memoria", "tsp_rostos"),
        "resumo": "Prancha de memorização de retratos associados a nomes e sobrenomes.",
    },
    {
        "id": "tsp_memo_teste",
        "codigo": "TSP-TST",
        "titulo": "TSP Memória — Caderno de Reconhecimento",
        "grupo": "Memória Fisionômica e Rostos",
        "url": "https://wordwall.net/play/34029/098/525",
        "embed_url": "https://wordwall.net/embed/play/34029/098/525?ref=oembed",
        "nativo_key": ("memoria", "tsp_rostos"),
        "resumo": "36 itens de reconhecimento fisionômico com 4 nomes + 'Não foi mostrado'.",
    },
    {
        "id": "mvr",
        "codigo": "MVR",
        "titulo": "MVR — Memória Visual de Rostos",
        "grupo": "Memória Fisionômica e Rostos",
        "url": "https://wordwall.net/play/34028/976/768",
        "embed_url": "https://wordwall.net/embed/play/34028/976/768?ref=oembed",
        "nativo_key": ("memoria", "mvr_faces"),
        "resumo": "Memorização e reconhecimento de faces sob mudança de contexto e ângulo.",
    },
]


def render_secao_wordwall():
    """Renderiza o Hub com player oficial /embed/ do Wordwall e salto em 1 clique ao simulador nativo."""
    ativos = sum(1 for x in WORDWALL_CATALOGO if x.get("embed_url"))
    st.markdown(
        f"""
        <div class="ws-panel">
            <div class="ws-panel-header">
                <span class="ws-panel-title">Prática Wordwall (Player Oficial Embutido) + Simuladores Nativos</span>
                <span class="ws-code">{ativos} EMBUTIDOS ATIVOS</span>
            </div>
            <div style="font-size:0.84rem; color:#334155; line-height:1.5;">
                As atividades públicas do Wordwall estão conectadas via endpoints oficiais <code>/embed/</code>
                para execução direta dentro desta página sem bloqueio de janela. Para os 2 links removidos na origem
                (<code>TIG-NV</code> e <code>BPR5-RE</code>) ou para treino ilimitado com cronômetro rigoroso de sala,
                utilize o botão do <strong>Simulador Nativo Equivalente</strong>.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    c_grp, c_item, c_embed = st.columns([1.2, 2.0, 1.0])
    grupos = ["Todos os Grupos"] + sorted(list({x["grupo"] for x in WORDWALL_CATALOGO}))
    with c_grp:
        grp_sel = st.selectbox("Filtrar por família:", options=grupos, key="ww_grp_filter")

    filtrados = [
        x for x in WORDWALL_CATALOGO if grp_sel == "Todos os Grupos" or x["grupo"] == grp_sel
    ]
    with c_item:
        item_sel = st.selectbox(
            "Atividade selecionada:",
            options=filtrados,
            format_func=lambda x: f"[{x['codigo']}] {x['titulo']}" + (" (404 no Wordwall)" if not x.get("embed_url") else ""),
            key="ww_item_sel",
        )
    with c_embed:
        st.write("")
        modo_player = st.toggle("Player embutido", value=True, key="ww_toggle_iframe")

    a1, a2 = st.columns(2)
    with a1:
        st.link_button(
            f"Abrir {item_sel['codigo']} em Nova Guia no Wordwall ↗",
            url=item_sel["url"],
            width="stretch",
        )
    with a2:
        if st.button(
            f"Abrir Simulador Nativo Cronometrado ({item_sel['codigo']}) →",
            key=f"ww_jump_native_{item_sel['id']}",
            type="primary",
            width="stretch",
        ):
            suite, sub = item_sel["nativo_key"]
            st.session_state["psico_catalogo_preset"] = (suite, sub)
            st.session_state["psico_secao_ativa"] = "catalogo"
            st.rerun()

    if modo_player:
        embed_u = item_sel.get("embed_url")
        if embed_u:
            html_frame = f"""
            <div style="border:1px solid #cbd5e1; border-radius:6px; overflow:hidden; background:#0f172a;">
                <div style="padding:7px 12px; background:#0f172a; color:#cbd5e1; font-family:sans-serif; font-size:12px; display:flex; justify-content:space-between; align-items:center;">
                    <span><strong>{item_sel['codigo']}</strong> — {item_sel['titulo']}</span>
                    <a href="{item_sel['url']}" target="_blank" rel="noopener" style="color:#93c5fd; text-decoration:none; font-weight:600;">Tela cheia no Wordwall ↗</a>
                </div>
                <iframe src="{embed_u}" width="100%" height="560" style="border:0; background:#ffffff; display:block;" frameborder="0" allowfullscreen></iframe>
            </div>
            """
            components.html(html_frame, height=605, scrolling=False)
        else:
            st.warning(
                f"O link externo de **{item_sel['codigo']}** retornou erro 404 (atividade removida ou privada no Wordwall). "
                "Clique no botão azul acima para executar o **Simulador Nativo Cronometrado** equivalente agora mesmo."
            )

    st.markdown("##### Índice Completo das 17 Atividades")
    cols = st.columns(2)
    for idx, it in enumerate(filtrados):
        with cols[idx % 2]:
            status_tag = (
                '<span class="ws-code" style="background:#dcfce7;color:#14532d;">EMBED OK</span>'
                if it.get("embed_url")
                else '<span class="ws-code" style="background:#fee2e2;color:#991b1b;">USAR NATIVO</span>'
            )
            st.markdown(
                f"""
                <div class="ws-panel" style="padding:0.75rem 0.95rem; margin-bottom:0.55rem;">
                    <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
                        <div>
                            <span class="ws-code">{it['codigo']}</span>
                            <strong style="font-size:0.87rem; margin-left:6px; color:#0f172a;">{it['titulo']}</strong>
                        </div>
                        <div style="display:flex; align-items:center; gap:6px;">
                            {status_tag}
                            <a href="{it['url']}" target="_blank" rel="noopener" style="font-size:0.76rem; font-weight:700; color:#2563eb; text-decoration:none;">↗</a>
                        </div>
                    </div>
                    <div style="font-size:0.79rem; color:#475569; margin-top:4px;">{it['resumo']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
