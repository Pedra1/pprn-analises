"""
Motor Central de Baterias Sequenciais e Catálogo Direto de Testes Psicotécnicos:
- Execução sequencial encadeada de Baterias Prontas (Padrão PPRN, Clássica Policial,
  Expressa Diária e Sob Pressão) e Baterias Personalizadas Sob Medida.
- Catálogo Direto de 58 Instrumentos Interativos (+ Palográfico = 59 modos) agrupados por família cognitiva/comportamental,
  com ajuste fino de tempo, quantidade de itens, modo caneta, modo planilha Excel e percentil de corte.
"""

import random
import pandas as pd
import streamlit as st

from src.psicotecnico.config_psico import BATERIAS_PRESETS
from src.psicotecnico.testes.atencao_html import SUBTIPOS_ATENCAO_INFO, render_simulador_atencao
from src.psicotecnico.testes.memoria_html import SUBTIPOS_MEMORIA_INFO, render_simulador_memoria
from src.psicotecnico.testes.palografico_html import render_fiscal_palografico
from src.psicotecnico.testes.personalidade import SUBTIPOS_PERSONALIDADE, render_simulador_personalidade
from src.psicotecnico.testes.raciocinio_bpr_tsp import SUBTIPOS_BPR_TSP, render_simulador_bpr_tsp
from src.psicotecnico.testes.raciocinio_matrizes import SUBTIPOS_RACIOCINIO_NV, render_simulador_raciocinio


FAMILIAS_CATALOGO = [
    ("personalidade", "Planilhas de Personalidade: BFP, IPHEXA, NEO-PI-R, IFP-II, EFN-R, CPS, IHS, BDEFS, ESAVI e EATA (13 instrumentos)"),
    ("atencao", "Atenção, d2-R, TEACO/TEADI/TEALT, TECON, FDT, Rotas e Códigos (16 instrumentos)"),
    ("raciocinio_nv", "Matrizes, G-38, Raven, WMT-2, TRI, TRL, Dominós e Relógios (12 instrumentos)"),
    ("bpr_tsp", "Bateria BPR-5 Completa (RA/RE/RM/RN/RV), TSP (Blocos/Julg./Fluência) e V-47 (10 instrumentos)"),
    ("memoria", "Memória de Faces (MVR), TSP-Memória, TMR, TEM-R-2, Memória F e TEPIC-M (7 instrumentos)"),
]


def _despachar_etapa(etapa: dict, corte: int, seed_etapa: int, kp: str, callback):
    """Encaminha a etapa ativa para o respectivo motor HTML5/SVG."""
    tp = etapa["tipo"]
    sub = etapa["subtipo"]

    if tp == "atencao":
        render_simulador_atencao(
            subtipo=sub,
            tempo_seg=etapa["tempo_seg"],
            qtd_itens=etapa["qtd_itens"],
            permitir_anulacao=etapa.get("permitir_anulacao", True),
            corte_percentil=corte,
            seed=seed_etapa,
            key_prefix=kp,
            modo_bateria=True,
            on_registro_callback=callback,
        )
    elif tp == "memoria":
        render_simulador_memoria(
            subtipo=sub,
            tempo_memo_seg=etapa.get("tempo_memo_seg", 120),
            tempo_evoc_seg=etapa.get("tempo_evoc_seg", 180),
            qtd_itens=etapa["qtd_itens"],
            corte_percentil=corte,
            seed=seed_etapa,
            key_prefix=kp,
            modo_bateria=True,
            on_registro_callback=callback,
        )
    elif tp in ("raciocinio", "raciocinio_nv"):
        render_simulador_raciocinio(
            subtipo=sub,
            qtd_itens=etapa["qtd_itens"],
            tempo_seg=etapa["tempo_seg"],
            corte_percentil=corte,
            seed=seed_etapa,
            key_prefix=kp,
            modo_bateria=True,
            on_registro_callback=callback,
        )
    elif tp == "bpr_tsp":
        render_simulador_bpr_tsp(
            subtipo=sub,
            qtd_itens=etapa["qtd_itens"],
            tempo_seg=etapa["tempo_seg"],
            corte_percentil=corte,
            seed=seed_etapa,
            key_prefix=kp,
            modo_bateria=True,
            on_registro_callback=callback,
        )
    elif tp == "palografico":
        render_fiscal_palografico(
            modo_bateria=True,
            key_prefix=kp,
            on_registro_callback=callback,
        )
    elif tp == "personalidade":
        render_simulador_personalidade(
            subtipo=sub,
            qtd_itens=etapa["qtd_itens"],
            tempo_seg=etapa["tempo_seg"],
            key_prefix=kp,
            modo_bateria=True,
            on_registro_callback=callback,
        )


def _executar_etapa_ativa(bat_state_key: str):
    """Renderiza a etapa corrente de uma bateria sequencial."""
    b_state = st.session_state[bat_state_key]
    etapas = b_state["etapas"]
    idx = b_state["etapa_idx"]
    total = len(etapas)

    if idx >= total:
        _render_boletim_final_bateria(bat_state_key)
        return

    etapa = etapas[idx]
    st.markdown(
        f"""
        <div class="ws-panel" style="padding:0.75rem 1rem;">
            <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
                <div>
                    <span class="ws-tag ws-tag-dark">ETAPA {idx + 1} DE {total}</span>
                    <strong style="margin-left:8px; font-size:0.95rem;">{etapa['titulo']}</strong>
                </div>
                <div>
                    <span class="ws-tag">Bateria: {b_state['nome']}</span>
                    <span class="ws-tag">Corte: P{b_state['corte_percentil']}</span>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    c_prog, c_skip, c_abort = st.columns([3.4, 1, 1])
    with c_prog:
        st.progress(idx / total, text=f"{idx} de {total} provas concluídas • Competência: {etapa['competencia_edital']}")
    with c_skip:
        if st.button("Pular Prova", key=f"{bat_state_key}_skip_{idx}", width="stretch"):
            b_state["resultados"].append({
                "etapa": etapa["titulo"],
                "categoria": etapa["competencia_edital"],
                "pontos": 0,
                "percentil": 0,
                "apto": False,
                "pulado": True,
            })
            b_state["etapa_idx"] += 1
            st.rerun()
    with c_abort:
        if st.button("Encerrar Sessão", key=f"{bat_state_key}_abort", width="stretch"):
            del st.session_state[bat_state_key]
            st.rerun()

    def _avancar_com_resultado(reg: dict):
        b_state["resultados"].append({
            "etapa": etapa["titulo"],
            "categoria": etapa["competencia_edital"],
            "pontos": reg.get("pontos", 0),
            "percentil": reg.get("percentil", 0),
            "acertos": reg.get("acertos", 0),
            "erros": reg.get("erros", 0),
            "omissoes": reg.get("omissoes", 0),
            "apto": reg.get("apto", False),
            "detalhe": reg.get("detalhe_extra", ""),
            "pulado": False,
        })
        b_state["etapa_idx"] += 1
        st.rerun()

    _despachar_etapa(
        etapa=etapa,
        corte=b_state["corte_percentil"],
        seed_etapa=b_state["seed_base"] + idx * 977,
        kp=f"{bat_state_key}_e{idx}",
        callback=_avancar_com_resultado,
    )


def _render_boletim_final_bateria(bat_state_key: str):
    """Boletim técnico consolidado ao término da bateria."""
    b_state = st.session_state[bat_state_key]
    resultados = b_state["resultados"]
    total = len(resultados)
    aptos = sum(1 for r in resultados if r.get("apto"))
    media_pct = round(sum(r.get("percentil", 0) for r in resultados) / max(1, total), 1)
    apto_global = (aptos == total) and total > 0

    tag_cls = "ws-tag-dark" if apto_global else "ws-tag-alert"
    parecer = "APTO EM TODAS AS PROVAS" if apto_global else f"REQUER REFORÇO ({aptos}/{total} DENTRO DO CORTE)"

    st.markdown(
        f"""
        <div class="ws-panel">
            <div class="ws-panel-header">
                <span class="ws-panel-title">Síntese Integrada da Bateria ({b_state['nome']})</span>
                <span class="ws-tag {tag_cls}">{parecer}</span>
            </div>
            <div style="font-size:0.84rem; color:#334155;">
                Análise conjunta nos moldes do Item 15.2.4 do Edital PPRN (exige atingimento simultâneo
                do percentil mínimo cognitivo e adequação nos parâmetros expressivos e comportamentais).
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    k1, k2, k3 = st.columns(3)
    k1.metric("Provas no Perfil", f"{aptos} de {total}")
    k2.metric("Percentil Médio", f"P{media_pct:.0f}", f"Corte P{b_state['corte_percentil']}")
    k3.metric("Situação Final", "APTO" if apto_global else "TREINAR")

    linhas = []
    for i, r in enumerate(resultados, start=1):
        linhas.append({
            "#": f"{i:02d}",
            "Prova": r["etapa"],
            "Competência (Tabela 15.1)": r["categoria"],
            "Escore": "Pulado" if r.get("pulado") else str(r.get("pontos", 0)),
            "Percentil": "—" if r.get("pulado") else f"P{r.get('percentil', 0)}",
            "Resultado": "PULADO" if r.get("pulado") else ("APTO" if r.get("apto") else "ABAIXO DO CORTE"),
        })
    st.dataframe(pd.DataFrame(linhas), width="stretch", hide_index=True)

    if st.button("Voltar às Baterias de Simulado", type="primary", width="stretch", key=f"{bat_state_key}_reset_all"):
        del st.session_state[bat_state_key]
        st.rerun()


def render_secao_baterias():
    """Seção 1 da Estação: Baterias Oficiais Prontas + Construtor Livre Multi-Exames."""
    for active_k in ("psico_bateria_padrao_ativa", "psico_bateria_custom_ativa"):
        if active_k in st.session_state:
            _executar_etapa_ativa(active_k)
            return

    # Sugestão direta de próximo treino com base no histórico da sessão
    hist_sessao = st.session_state.get("psico_historico", [])
    with st.container(border=True):
        if not hist_sessao:
            sg1, sg2 = st.columns([3.2, 1.3], vertical_alignment="center")
            with sg1:
                st.markdown(
                    """
                    <div style="font-size:0.86rem; color:#0f172a; line-height:1.45;">
                        <strong>Sugestão de treino rápido:</strong>
                        comece pela <strong>BAT-03</strong> (18 min, 4 provas) para testar o ritmo de tela e cronômetro,
                        ou avance direto para a <strong>BAT-01</strong> se quiser simular a sequência completa de sala.
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            with sg2:
                if "expressa_diaria" in BATERIAS_PRESETS and st.button(
                    "Iniciar BAT-03 (18 min)",
                    key="btn_quick_start_bat03",
                    type="primary",
                    width="stretch",
                ):
                    preset_q = BATERIAS_PRESETS["expressa_diaria"]
                    st.session_state["psico_bateria_padrao_ativa"] = {
                        "nome": preset_q["nome"],
                        "corte_percentil": preset_q["corte_percentil"],
                        "etapas": [dict(e) for e in preset_q["etapas"]],
                        "etapa_idx": 0,
                        "resultados": [],
                        "seed_base": random.randint(100000, 9999999),
                    }
                    st.rerun()
        else:
            eixos_alvo = [
                ("CAPACIDADE ATENCIONAL", ("atencao", "concentrada"), "Atenção Concentrada (BPA-2)"),
                ("INTELIGÊNCIA GERAL", ("raciocinio_nv", "g38"), "G-38 Matrizes Não-Verbais"),
                ("MEMÓRIA", ("memoria", "mvr_faces"), "MVR Memória de Faces"),
                ("PERSONALIDADE", ("personalidade", "ic_pprn"), "Inventário PPRN (Tabela 15.1)"),
            ]
            notas_por_eixo: dict[str, list[float]] = {}
            for reg in hist_sessao:
                cat = str(reg.get("categoria", "")).upper()
                pct_val = float(reg.get("percentil", 0) or 0)
                for nome_eixo, _, _ in eixos_alvo:
                    if nome_eixo.split()[0] in cat:
                        notas_por_eixo.setdefault(nome_eixo, []).append(pct_val)
            nao_praticados = [e for e in eixos_alvo if e[0] not in notas_por_eixo]
            if nao_praticados:
                alvo_eixo, alvo_preset, alvo_label = nao_praticados[0]
                motivo = f"eixo ainda não praticado nesta sessão ({alvo_eixo.title()})"
            else:
                alvo_eixo, alvo_preset, alvo_label = min(
                    eixos_alvo,
                    key=lambda e: sum(notas_por_eixo[e[0]]) / len(notas_por_eixo[e[0]]),
                )
                media_eixo = sum(notas_por_eixo[alvo_eixo]) / len(notas_por_eixo[alvo_eixo])
                motivo = f"menor média até agora em {alvo_eixo.title()} (P{media_eixo:.0f})"
            sg1, sg2 = st.columns([3.2, 1.3], vertical_alignment="center")
            with sg1:
                st.markdown(
                    f"""
                    <div style="font-size:0.86rem; color:#0f172a; line-height:1.45;">
                        <strong>Próximo treino sugerido:</strong>
                        {alvo_label} — {motivo}.
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            with sg2:
                if st.button("Abrir no Catálogo", key="btn_quick_go_cat", width="stretch"):
                    st.session_state["psico_catalogo_preset"] = alvo_preset
                    st.session_state["psico_secao_ativa"] = "catalogo"
                    st.rerun()

    modo = st.radio(
        "Modo de bateria:",
        options=["Baterias Estruturadas (Prontas para Iniciar)", "Montar Bateria Sob Medida"],
        horizontal=True,
        label_visibility="collapsed",
        key="bat_top_mode",
    )

    if modo.startswith("Baterias"):
        preset_list = list(BATERIAS_PRESETS.items())
        for row_start in range(0, len(preset_list), 2):
            row_items = preset_list[row_start:row_start + 2]
            cols = st.columns(2, gap="medium")
            for col_idx, (pid, preset) in enumerate(row_items):
                with cols[col_idx]:
                    with st.container(border=True):
                        etapas_resumo = "".join(
                            f"<div class='eq-card-row'>"
                            f"<code>{et['tempo_seg']//60}m{et['tempo_seg']%60:02d}s</code> — {et['titulo']}</div>"
                            for et in preset["etapas"]
                        )
                        st.markdown(
                            f"""
                            <div class="eq-card-body">
                                <div class="ws-panel-header">
                                    <span class="ws-panel-title">{preset['nome']}</span>
                                    <span class="ws-code">{preset['codigo']}</span>
                                </div>
                                <div style="margin-bottom:6px; display:flex; flex-wrap:wrap; gap:5px;">
                                    <span class="ws-tag">{preset['tag']}</span>
                                    <span class="ws-tag">{preset['tempo_estimado']}</span>
                                    <span class="ws-tag">Corte P{preset['corte_percentil']}</span>
                                </div>
                                <p style="font-size:0.82rem; color:#475569; margin-bottom:10px; line-height:1.45;">{preset['descricao']}</p>
                                <div class="eq-card-list">
                                    {etapas_resumo}
                                </div>
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )
                        if st.button(
                            f"Iniciar {preset['codigo']} ({len(preset['etapas'])} provas)",
                            key=f"btn_start_preset_{pid}",
                            type="primary" if pid == "padrao_avalia" else "secondary",
                            width="stretch",
                        ):
                            st.session_state["psico_bateria_padrao_ativa"] = {
                                "nome": preset["nome"],
                                "corte_percentil": preset["corte_percentil"],
                                "etapas": [dict(e) for e in preset["etapas"]],
                                "etapa_idx": 0,
                                "resultados": [],
                                "seed_base": random.randint(100000, 9999999),
                            }
                            st.rerun()
        return

    # CONSTRUTOR LIVRE MULTI-PROVAS
    st.markdown(
        """
        <div class="ws-panel">
            <div class="ws-panel-header">
                <span class="ws-panel-title">Construtor Livre de Bateria Sequencial</span>
                <span class="ws-code">CUSTOM</span>
            </div>
            <div style="font-size:0.83rem; color:#475569;">
                Selecione os instrumentos na ordem em que deseja executá-los e defina o regime de tempo e corte.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    opcoes_construtor = [
        ("att_bpa_ac", "BPA-2 • Atenção Concentrada (2m)", "atencao", "concentrada", 120, 400, "CAPACIDADE ATENCIONAL", True),
        ("att_rota_c", "Rotas de Atenção — Rota C Concentrada (2m)", "atencao", "rota_c", 120, 240, "CAPACIDADE ATENCIONAL", False),
        ("att_rota_a", "Rotas de Atenção — Rota A Alternada (2m30s)", "atencao", "rota_a", 150, 240, "CAPACIDADE ATENCIONAL", True),
        ("att_rota_d", "Rotas de Atenção — Rota D Dividida (3m30s)", "atencao", "rota_d", 210, 240, "CAPACIDADE ATENCIONAL", False),
        ("att_ac_vet", "AC Clássico Setas 21×21 (5m)", "atencao", "ac_vetor", 300, 441, "CAPACIDADE ATENCIONAL", False),
        ("att_teadi", "TEADI • Atenção Dividida Serpenteada (5m)", "atencao", "teadi", 300, 450, "CAPACIDADE ATENCIONAL", False),
        ("att_teaco", "TEACO-FF • Atenção Vertical ↓/↑ (4m)", "atencao", "teaco_ff", 240, 360, "CAPACIDADE ATENCIONAL", False),
        ("att_tealt", "TEALT • Atenção Alternada por Linha (2m30s)", "atencao", "tealt", 150, 352, "CAPACIDADE ATENCIONAL", False),
        ("att_d2r", "Teste d2-R • Letra 'd' com 2 Traços (4m)", "atencao", "d2_r", 240, 420, "CAPACIDADE ATENCIONAL", False),
        ("att_tecon", "TECON • Atenção Concentrada Complexa (3m30s)", "atencao", "tecon", 210, 360, "CAPACIDADE ATENCIONAL", False),
        ("att_fdt", "FDT / TEDIF • Cinco Dígitos Inibitório (2m)", "atencao", "fdt_flex", 120, 100, "CAPACIDADE ATENCIONAL", False),
        ("att_toul", "Toulouse-Piéron • Quadrados Orientados (5m)", "atencao", "toulouse", 300, 400, "CAPACIDADE ATENCIONAL", False),
        ("att_bcod", "BETA-III Códigos • Velocidade (2m)", "atencao", "beta3_cod", 120, 120, "CAPACIDADE ATENCIONAL", False),
        ("att_tdo", "TAC / TDO • Diferenciação de Pares (2m)", "atencao", "diferenciacao", 120, 80, "CAPACIDADE ATENCIONAL", False),
        ("mem_mvr", "MVR • Memória de Faces (3m + 4m)", "memoria", "mvr_faces", 420, 36, "MEMÓRIA", True),
        ("mem_tsp", "TSP • Memória Rostos e Nomes (3m + 5m)", "memoria", "tsp_rostos", 480, 36, "MEMÓRIA", False),
        ("mem_tmr", "BGFM-4 TMR • Memória Geométrica Colorida (1m + 2m)", "memoria", "bgfm_tmr", 180, 12, "MEMÓRIA", False),
        ("mem_temr2", "TEM-R-2 • Memória Ponderada +1/+2 e -3 (1m + 1m)", "memoria", "tem_r2", 120, 16, "MEMÓRIA", False),
        ("mem_memf", "Memória F / TMV • Objetos e Detalhes (2m + 2m)", "memoria", "memoria_f", 240, 20, "MEMÓRIA", False),
        ("mem_pic", "TEPIC-M • Memória Pictórica (1m + 2m)", "memoria", "pictorica", 180, 36, "MEMÓRIA", False),
        ("rac_g38", "G-38 • Matrizes Não-Verbais (20 itens • 15m)", "raciocinio", "g38", 900, 20, "INTELIGÊNCIA GERAL", True),
        ("rac_tri", "TRI • Teste Rápido de Inteligência (15 itens • 5m)", "raciocinio", "tri_visual", 300, 15, "INTELIGÊNCIA GERAL", False),
        ("rac_trl", "TRL • Raciocínio Lógico (15 tarefas • 10m)", "raciocinio", "trl", 600, 15, "INTELIGÊNCIA GERAL", False),
        ("rac_raven", "Raven • Matrizes Progressivas (24 itens • 18m)", "raciocinio", "raven", 1080, 24, "INTELIGÊNCIA GERAL", False),
        ("rac_d70", "D-70 • Dominós (22 itens • 13m)", "raciocinio", "d70", 780, 22, "INTELIGÊNCIA GERAL", False),
        ("rac_rel", "Relógios Forma C (20 itens • 12m)", "raciocinio", "relogios_c", 720, 20, "INTELIGÊNCIA GERAL", False),
        ("bpr_tspb", "TSP • Blocos 3D Isométricos (24 pilhas • 5m)", "bpr_tsp", "tsp_blocos", 300, 24, "INTELIGÊNCIA GERAL", False),
        ("bpr_tspj", "TSP • Julgamento Rápido (54 itens • 5m)", "bpr_tsp", "tsp_julgamento", 300, 54, "INTELIGÊNCIA GERAL", False),
        ("bpr_tspf", "TSP • Fluência Verbal Cronometrada (4m)", "bpr_tsp", "tsp_fluencia", 240, 40, "INTELIGÊNCIA GERAL", False),
        ("bpr_re", "BPR-5 RE • Cubos Espaciais 3D (15 itens • 14m)", "bpr_tsp", "bpr5_re", 840, 15, "INTELIGÊNCIA GERAL", False),
        ("bpr_ra", "BPR-5 RA • Raciocínio Abstrato (20 itens • 10m)", "bpr_tsp", "bpr5_ra", 600, 20, "INTELIGÊNCIA GERAL", False),
        ("bpr_rm", "BPR-5 RM • Raciocínio Mecânico (20 itens • 15m)", "bpr_tsp", "bpr5_rm", 900, 20, "INTELIGÊNCIA GERAL", False),
        ("bpr_rn", "BPR-5 RN • Séries Numéricas Duplas (20 itens • 18m)", "bpr_tsp", "bpr5_rn", 1080, 20, "INTELIGÊNCIA GERAL", False),
        ("bpr_rv", "BPR-5 RV • Raciocínio Verbal (20 itens • 8m)", "bpr_tsp", "bpr5_rv", 480, 20, "INTELIGÊNCIA GERAL", False),
        ("bpr_v47", "V-47 / TIV • Compreensão Verbal (25 itens • 10m)", "bpr_tsp", "v47", 600, 25, "INTELIGÊNCIA GERAL", False),
        ("palo_5", "Palográfico • 5 Tempos de 1 Minuto", "palografico", "padrao_5min", 300, 5, "CONTROLE EMOCIONAL", False),
        ("per_bfp", "Planilha BFP • Big Five (102 itens • 17 Facetas • 1–7)", "personalidade", "bfp", 1800, 102, "PERFIL COMPORTAMENTAL", False),
        ("per_iphexa", "Planilha IPHEXA • HEXACO (85 itens • 17 Facetas • 1–5)", "personalidade", "iphexa", 1500, 85, "PERFIL COMPORTAMENTAL", False),
        ("per_neo", "Planilha NEO-PI-R / NEO-FFI-R (60 itens • Escore T)", "personalidade", "neopir", 1500, 60, "PERFIL COMPORTAMENTAL", False),
        ("per_ifp", "Planilha IFP-II • 13 Necessidades (52 itens • 1–7)", "personalidade", "ifp2", 1200, 52, "PERFIL COMPORTAMENTAL", False),
        ("per_efnr", "Planilha EFN-R • Neuroticismo Revisado (50 itens)", "personalidade", "efnr", 1200, 50, "CONTROLE EMOCIONAL", False),
        ("per_cps", "Planilha CPS • Escala de Comrey (50 itens • 1–7)", "personalidade", "cps", 1200, 50, "PERFIL COMPORTAMENTAL", False),
        ("per_ihs", "Planilha IHS-2 • Habilidades Sociais (38 itens • A–E)", "personalidade", "ihs", 1080, 38, "RELACIONAMENTO INTERPESSOAL", False),
        ("per_bdefs", "Planilha BDEFS • Funções Executivas (40 itens • 1–4)", "personalidade", "bdefs", 900, 40, "CONTROLE DE IMPULSOS", False),
        ("per_esavi", "Planilha ESAVI-B • Impulsividade (31 itens)", "personalidade", "esavi", 720, 31, "CONTROLE DE IMPULSOS", False),
        ("per_eata", "Planilha EATA • Tendência à Agressividade (40 itens)", "personalidade", "eata", 720, 40, "AGRESSIVIDADE CONTROLADA", False),
        ("per_bai", "Planilha BAI • Controle de Ansiedade (21 itens)", "personalidade", "beck_bai", 600, 21, "ANSIEDADE SOB CONTROLE", False),
        ("per_icspp", "Planilha ICSPP-RN • Tabela 15.1 PPRN (66 itens)", "personalidade", "completo_66", 1080, 66, "PERFIL COMPORTAMENTAL", True),
    ]

    cols_ck = st.columns(3)
    selecionados = []
    for idx, item in enumerate(opcoes_construtor):
        with cols_ck[idx % 3]:
            if st.checkbox(item[1], value=item[7], key=f"cb_free_{item[0]}"):
                selecionados.append(item)

    c1, c2, c3 = st.columns(3)
    with c1:
        fator_t = st.selectbox(
            "Regime de Tempo:",
            options=[(0.8, "Pressão Alta (-20% tempo)"), (1.0, "Tempo Padrão Oficial (1,0×)"), (1.25, "Adaptação (+25% tempo)")],
            index=1,
            format_func=lambda x: x[1],
            key="free_ft",
        )[0]
    with c2:
        corte_c = st.select_slider("Percentil de Corte:", options=[20, 25, 30, 35, 40, 45, 50], value=30, key="free_corte")
    with c3:
        st.write("")
        anul_c = st.toggle("Permitir anulação na Atenção", value=True, key="free_anul")

    if not selecionados:
        st.warning("Marque ao menos um instrumento acima.")
        return

    etapas_custom = []
    for ordem, (_, nome_it, tp, sub, t_base, q_base, comp, _) in enumerate(selecionados, start=1):
        t_adj = max(45, int(t_base * fator_t))
        et = {
            "ordem": ordem,
            "tipo": tp,
            "subtipo": sub,
            "titulo": f"{ordem:02d} • {nome_it}",
            "tempo_seg": t_adj,
            "qtd_itens": q_base,
            "permitir_anulacao": anul_c,
            "competencia_edital": comp,
        }
        if tp == "memoria":
            tm = max(30, int(t_adj * 0.38))
            et["tempo_memo_seg"] = tm
            et["tempo_evoc_seg"] = max(45, t_adj - tm)
        etapas_custom.append(et)

    min_tot = round(sum(e["tempo_seg"] for e in etapas_custom) / 60.0, 1)
    if st.button(
        f"Iniciar Bateria Personalizada ({len(etapas_custom)} provas • ~{min_tot} min)",
        type="primary",
        width="stretch",
        key="btn_launch_free_bat",
    ):
        st.session_state["psico_bateria_custom_ativa"] = {
            "nome": f"Simulado Sob Medida ({len(etapas_custom)} provas)",
            "corte_percentil": corte_c,
            "etapas": etapas_custom,
            "etapa_idx": 0,
            "resultados": [],
            "seed_base": random.randint(100000, 9999999),
        }
        st.rerun()


def render_secao_catalogo():
    """Seção 2 da Estação: Catálogo Direto com Execução Imediata de Todos os 41 Modos (+ Palográfico)."""
    preset_jump = st.session_state.pop("psico_catalogo_preset", None)
    if preset_jump:
        st.session_state["cat_fam_sel"] = preset_jump[0]
        st.session_state[f"cat_sub_{preset_jump[0]}"] = preset_jump[1]

    f_col, i_col, p_col = st.columns([1.35, 1.85, 0.9])
    fam_ids = [f[0] for f in FAMILIAS_CATALOGO]
    fam_labels = dict(FAMILIAS_CATALOGO)

    with f_col:
        fam = st.selectbox(
            "Família de Instrumentos:",
            options=fam_ids,
            format_func=lambda k: fam_labels[k],
            key="cat_fam_sel",
        )

    mapa_subtipos = {
        "atencao": SUBTIPOS_ATENCAO_INFO,
        "raciocinio_nv": SUBTIPOS_RACIOCINIO_NV,
        "bpr_tsp": SUBTIPOS_BPR_TSP,
        "memoria": SUBTIPOS_MEMORIA_INFO,
        "personalidade": SUBTIPOS_PERSONALIDADE,
    }[fam]

    sub_keys = list(mapa_subtipos.keys())
    with i_col:
        sub = st.selectbox(
            "Teste / Paradigma:",
            options=sub_keys,
            format_func=lambda k: f"[{mapa_subtipos[k]['sigla']}] {mapa_subtipos[k]['nome']}",
            key=f"cat_sub_{fam}",
        )

    with p_col:
        corte = st.select_slider(
            "Corte (Percentil):",
            options=[20, 25, 30, 35, 40, 45, 50],
            value=30,
            key="cat_corte_global",
        )

    info = mapa_subtipos[sub]

    # Controles compactos em 1 linha acima da folha de prova
    if fam == "atencao":
        c1, c2, c3 = st.columns([1.4, 1.4, 1.2])
        with c1:
            t_seg = st.slider("Tempo (segundos):", 45, 420, int(info["tempo_padrao"]), 15, key=f"p_t_{sub}")
        with c2:
            if sub == "diferenciacao":
                q_it = st.slider("Qtd. de pares:", 40, 120, 80, 10, key="p_q_tdo")
            elif sub.startswith("rota_"):
                q_it = st.select_slider("Posições na rota:", options=[120, 160, 200, 240, 280], value=240, key=f"p_q_{sub}")
            elif sub == "teaco_ff" or sub == "tecon":
                q_it = st.select_slider("Estímulos (18 col.):", options=[216, 288, 360, 432], value=360, key=f"p_q_{sub}")
            elif sub == "tealt":
                q_it = st.select_slider("Estímulos (16 col.):", options=[224, 288, 352, 416], value=352, key="p_q_tealt")
            elif sub == "teadi":
                q_it = st.select_slider("Estímulos (15 col. serpenteadas):", options=[300, 375, 450], value=450, key="p_q_teadi")
            elif sub == "beta3_cod" or sub == "fdt_flex":
                def_c = 100 if sub == "fdt_flex" else 120
                q_it = st.select_slider("Caixas rápidas (teclado):", options=[60, 80, 100, 120, 140], value=def_c, key=f"p_q_{sub}")
            elif sub == "ac_vetor" or sub == "d2_r":
                def_v = 420 if sub == "d2_r" else 441
                q_it = st.select_slider("Estímulos (21 col.):", options=[210, 315, 420, 441], value=def_v, key=f"p_q_{sub}")
            else:
                q_it = st.select_slider("Estímulos (20 col.):", options=[200, 300, 400, 500], value=400, key=f"p_q_{sub}")
        with c3:
            st.write("")
            anul = st.toggle("Anular c/ 2º clique", value=True, key=f"p_an_{sub}")

        render_simulador_atencao(
            subtipo=sub,
            tempo_seg=t_seg,
            qtd_itens=q_it,
            permitir_anulacao=anul,
            corte_percentil=corte,
            key_prefix=f"cat_att_{sub}_{t_seg}_{q_it}_{int(anul)}",
        )

    elif fam == "raciocinio_nv":
        c1, c2 = st.columns(2)
        q_def = int(info["qtd_padrao"])
        t_def_min = max(3, int(round(info["tempo_padrao"] / 60)))
        with c1:
            q_it = st.slider("Quantidade de itens:", min_value=8, max_value=max(44, q_def), value=q_def, step=1, key=f"p_q_{sub}")
        with c2:
            t_min = st.slider("Tempo limite (minutos):", min_value=3, max_value=45, value=t_def_min, step=1, key=f"p_tm_{sub}")

        render_simulador_raciocinio(
            subtipo=sub,
            qtd_itens=q_it,
            tempo_seg=t_min * 60,
            corte_percentil=corte,
            key_prefix=f"cat_rnv_{sub}_{q_it}_{t_min}",
        )

    elif fam == "bpr_tsp":
        c1, c2 = st.columns(2)
        q_def = int(info["qtd_padrao"])
        t_def_min = max(3, int(round(info["tempo_padrao"] / 60)))
        max_map = {
            "tsp_julgamento": 54,
            "tsp_fluencia": 40,
            "tsp_blocos": 30,
            "bpr5_rv": 28,
            "bpr5_ra": 25,
            "bpr5_re": 20,
            "bpr5_rm": 20,
            "bpr5_rn": 25,
            "v47": 25,
            "tri": 20,
        }
        max_q = max_map.get(sub, 25)
        with c1:
            lbl_q = "Meta de palavras válidas (referência):" if sub == "tsp_fluencia" else "Quantidade de questões:"
            q_it = st.slider(lbl_q, min_value=9, max_value=max_q, value=min(q_def, max_q), step=1, key=f"p_qb_{sub}")
        with c2:
            t_min = st.slider("Tempo limite (minutos):", min_value=2, max_value=30, value=t_def_min, step=1, key=f"p_tb_{sub}")

        render_simulador_bpr_tsp(
            subtipo=sub,
            qtd_itens=q_it,
            tempo_seg=t_min * 60,
            corte_percentil=corte,
            key_prefix=f"cat_bpr_{sub}_{q_it}_{t_min}",
        )

    elif fam == "memoria":
        c1, c2, c3 = st.columns(3)
        with c1:
            tm = st.slider("Fase 1 • Estudo (seg):", 20, 300, int(info["tempo_memo"]), 10, key=f"p_mm_{sub}")
        with c2:
            te = st.slider("Fase 2 • Teste (seg):", 45, 420, int(info["tempo_evoc"]), 15, key=f"p_me_{sub}")
        with c3:
            if sub == "operacional":
                qm = 10
                st.caption("Quadro fixo: 10 questões de plantão")
            elif sub == "bgfm_tmr":
                qm = st.select_slider("Figuras geométricas alvo:", options=[8, 12, 16, 20], value=12, key="p_mq_tmr")
            elif sub == "tem_r2":
                qm = st.select_slider("Símbolos memorizados (+1/+2 pts):", options=[10, 14, 16, 20], value=16, key="p_mq_temr2")
            elif sub == "memoria_f":
                qm = st.select_slider("Objetos na prancha:", options=[12, 16, 20, 24], value=20, key="p_mq_memf")
            else:
                qm = st.select_slider("Itens / Faces:", options=[16, 24, 30, 36, 48], value=int(info["qtd_padrao"]), key=f"p_mq_{sub}")

        render_simulador_memoria(
            subtipo=sub,
            tempo_memo_seg=tm,
            tempo_evoc_seg=te,
            qtd_itens=qm,
            corte_percentil=corte,
            key_prefix=f"cat_mem_{sub}_{tm}_{te}_{qm}",
        )

    else:
        t_def_min = max(5, int(round(info["tempo_padrao"] / 60)))
        if sub == "bfp":
            c1, c2 = st.columns(2)
            with c1:
                q_bfp = st.select_slider(
                    "Extensão do Caderno BFP (17 Facetas):",
                    options=[34, 51, 68, 102],
                    value=102,
                    format_func=lambda v: f"{v} itens ({v // 17} por faceta)" + (" — Completo" if v == 102 else ""),
                    key="p_q_bfp_17f",
                )
            with c2:
                t_min = st.slider("Tempo máximo de preenchimento (minutos):", 5, 45, t_def_min, 1, key=f"p_tp_{sub}")
            render_simulador_personalidade(
                subtipo=sub,
                qtd_itens=int(q_bfp),
                tempo_seg=t_min * 60,
                key_prefix=f"cat_per_{sub}_{q_bfp}_{t_min}",
            )
        else:
            t_min = st.slider("Tempo máximo de preenchimento (minutos):", 5, 35, t_def_min, 1, key=f"p_tp_{sub}")
            render_simulador_personalidade(
                subtipo=sub,
                qtd_itens=int(info["qtd_padrao"]),
                tempo_seg=t_min * 60,
                key_prefix=f"cat_per_{sub}_{t_min}",
            )
