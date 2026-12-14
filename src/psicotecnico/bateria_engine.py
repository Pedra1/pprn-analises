"""
Orquestrador de Baterias Sequenciais de Simulado Psicotécnico PPRN:
1. Bateria Padrão Mais Provável (Padrão Instituto Avalia — 7 Exames), Expressa (4 Exames) e Hardcore (6 Exames)
2. Construtor Completo de Simulado Personalizado (escolha livre de exames, tempo, quantidade de itens,
   nota de corte e modo caneta) + Modo de Treino Isolado por Exame.
3. Emissão de Boletim Pedagógico Integrado (APTO / INAPTO SIMULADO) ao final da bateria.
"""

import random
import pandas as pd
import streamlit as st

from src.psicotecnico.config_psico import BATERIAS_PRESETS
from src.psicotecnico.testes.atencao_html import SUBTIPOS_ATENCAO_INFO, render_simulador_atencao
from src.psicotecnico.testes.memoria_html import SUBTIPOS_MEMORIA_INFO, render_simulador_memoria
from src.psicotecnico.testes.palografico_html import render_fiscal_palografico
from src.psicotecnico.testes.raciocinio_matrizes import render_simulador_raciocinio
from src.psicotecnico.testes.personalidade import render_simulador_personalidade


def _executar_etapa_ativa(bat_state_key: str):
    """Renderiza a etapa atual de uma bateria sequencial ativa (Padrão ou Personalizada)."""
    b_state = st.session_state[bat_state_key]
    etapas = b_state["etapas"]
    idx = b_state["etapa_idx"]
    total = len(etapas)

    # Cabeçalho de progresso da bateria
    st.markdown(f"""
    <div class="card bg-white border-top border-4 border-primary p-3 rounded-3 shadow-sm mb-3">
        <div class="d-flex flex-wrap justify-content-between align-items-center gap-2">
            <div>
                <span class="badge bg-primary text-white rounded-pill px-2 py-1" style="font-size:0.76rem;">
                    SESSÃO DE BATERIA EM ANDAMENTO • ETAPA {min(idx + 1, total)} DE {total}
                </span>
                <h4 class="mb-0 mt-1 fw-bold" style="font-size:1.15rem;">{b_state['nome']}</h4>
            </div>
            <div class="text-end">
                <span class="badge bg-secondary-subtle text-secondary-emphasis border px-2 py-1">
                    Régua de Corte: Percentil P{b_state['corte_percentil']}
                </span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    if idx >= total:
        _render_boletim_final_bateria(bat_state_key)
        return

    st.progress((idx) / total, text=f"Progresso da Bateria: {idx} de {total} exames concluídos")

    etapa = etapas[idx]
    c_info, c_skip, c_abort = st.columns([3.2, 1, 1])
    with c_info:
        st.markdown(
            f"##### 🧪 {etapa['titulo']}  \n"
            f"<span class='text-secondary' style='font-size:0.85rem;'>Competência do Edital (Tabela 15.1): **{etapa['competencia_edital']}**</span>",
            unsafe_allow_html=True,
        )
    with c_skip:
        if st.button("⏭️ Pular Etapa", key=f"{bat_state_key}_skip_{idx}", width="stretch"):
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
        if st.button("✖️ Encerrar Bateria", key=f"{bat_state_key}_abort", width="stretch"):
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

    seed_etapa = b_state["seed_base"] + idx * 977
    kp = f"{bat_state_key}_e{idx}"
    corte = b_state["corte_percentil"]

    if etapa["tipo"] == "atencao":
        render_simulador_atencao(
            subtipo=etapa["subtipo"],
            tempo_seg=etapa["tempo_seg"],
            qtd_itens=etapa["qtd_itens"],
            permitir_anulacao=etapa.get("permitir_anulacao", True),
            corte_percentil=corte,
            seed=seed_etapa,
            key_prefix=kp,
            modo_bateria=True,
            on_registro_callback=_avancar_com_resultado,
        )
    elif etapa["tipo"] == "memoria":
        render_simulador_memoria(
            subtipo=etapa["subtipo"],
            tempo_memo_seg=etapa.get("tempo_memo_seg", 60),
            tempo_evoc_seg=etapa.get("tempo_evoc_seg", 120),
            qtd_itens=etapa["qtd_itens"],
            corte_percentil=corte,
            seed=seed_etapa,
            key_prefix=kp,
            modo_bateria=True,
            on_registro_callback=_avancar_com_resultado,
        )
    elif etapa["tipo"] == "raciocinio":
        render_simulador_raciocinio(
            qtd_itens=etapa["qtd_itens"],
            tempo_seg=etapa["tempo_seg"],
            corte_percentil=corte,
            seed=seed_etapa,
            key_prefix=kp,
            modo_bateria=True,
            on_registro_callback=_avancar_com_resultado,
        )
    elif etapa["tipo"] == "palografico":
        render_fiscal_palografico(
            modo_bateria=True,
            key_prefix=kp,
            on_registro_callback=_avancar_com_resultado,
        )
    elif etapa["tipo"] == "personalidade":
        render_simulador_personalidade(
            qtd_itens=etapa["qtd_itens"],
            tempo_seg=etapa["tempo_seg"],
            key_prefix=kp,
            modo_bateria=True,
            on_registro_callback=_avancar_com_resultado,
        )


def _render_boletim_final_bateria(bat_state_key: str):
    """Exibe o Laudo Pedagógico Integrado consolidando todas as etapas da bateria."""
    b_state = st.session_state[bat_state_key]
    resultados = b_state["resultados"]
    total = len(resultados)
    aptos = sum(1 for r in resultados if r.get("apto"))
    media_pct = round(sum(r.get("percentil", 0) for r in resultados) / max(1, total), 1)
    apto_global = (aptos == total) and total > 0

    cor = "success" if apto_global else ("warning" if aptos >= max(1, total - 1) else "danger")
    parecer = (
        "✅ PARECER SIMULADO: APTO EM TODAS AS ETAPAS DA BATERIA"
        if apto_global
        else f"⚠️ PARECER SIMULADO: REQUER REFORÇO ({aptos}/{total} exames dentro do perfil)"
    )

    st.markdown(f"""
    <div class="card border-start border-4 border-{cor} p-4 rounded-3 shadow-sm mb-3 bg-white">
        <div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-2">
            <h4 class="mb-0 fw-bold">📜 Boletim Integrado da Bateria Psicotécnica</h4>
            <span class="badge bg-{cor} px-3 py-2 rounded-pill" style="font-size:0.9rem;">{parecer}</span>
        </div>
        <div class="text-secondary" style="font-size:0.9rem;">
            Conforme o <strong>Item 15.2.4 do Edital PPRN</strong>, a avaliação oficial realiza análise técnica integrada de todos os instrumentos.
            Na prática, o candidato precisa atingir o corte mínimo nos testes cognitivos (Atenção, Memória e Raciocínio) <strong>E</strong> apresentar
            compatibilidade nos instrumentos expressivos/personalidade, sem incidir nos indicadores restritivos do Item 15.10.1.
        </div>
    </div>
    """, unsafe_allow_html=True)

    k1, k2, k3 = st.columns(3)
    k1.metric("Exames Aprovados", f"{aptos} de {total}", "100% exigido p/ aptidão plena")
    k2.metric("Percentil Médio Global", f"P{media_pct:.0f}", f"Corte aplicado: P{b_state['corte_percentil']}")
    k3.metric("Modalidade Executada", b_state["nome"][:28] + "...")

    linhas = []
    for i, r in enumerate(resultados, start=1):
        linhas.append({
            "Ordem": f"{i}º",
            "Exame Aplicado": r["etapa"],
            "Competência (Tabela 15.1)": r["categoria"],
            "Pontos / Escore": "Pulado" if r.get("pulado") else str(r.get("pontos", 0)),
            "Percentil Est.": "—" if r.get("pulado") else f"P{r.get('percentil', 0)}",
            "Situação": "⏭️ Pulado" if r.get("pulado") else ("✅ Apto" if r.get("apto") else "⚠️ Abaixo do Corte"),
        })
    st.dataframe(pd.DataFrame(linhas), width="stretch", hide_index=True)

    if st.button("🔄 Iniciar Nova Bateria de Simulado", type="primary", width="stretch", key=f"{bat_state_key}_reset_all"):
        del st.session_state[bat_state_key]
        st.rerun()


def render_aba_bateria_padrao():
    """Aba 1: Simulado Oficial (Bateria Padrão Mais Provável no Dia 17/01/2027)."""
    bat_key = "psico_bateria_padrao_ativa"
    if bat_key in st.session_state:
        _executar_etapa_ativa(bat_key)
        return

    st.subheader("🎯 Simulado Oficial • Bateria Padrão Mais Provável (Dia 17/01/2027)")
    st.markdown("""
    <div class="card bg-primary-subtle border-start border-4 border-primary p-3 rounded-3 mb-3">
        <div class="fw-bold text-primary-emphasis mb-1">
            <i class="bi bi-stars me-1"></i> Não faz ideia de como será no dia da Avaliação Psicológica? Comece por aqui!
        </div>
        <div style="font-size:0.9rem; color:#084298; line-height:1.55;">
            Cruzando as <strong>11 características da Tabela 15.1 do Edital nº 002/2026 (Instituto Avalia)</strong> com as baterias
            atualmente favoráveis no <strong>SATEPSI/CFP</strong> mais aplicadas em concursos de <strong>Polícia Penal</strong>,
            estruturamos abaixo a <strong>Bateria Padrão Completa</strong> na mesma ordem real de aplicação coletiva (iniciando pelos testes
            velozes de atenção sob tensão, passando por memória e matrizes lógicas, até ritmo expressivo e inventário de personalidade).
        </div>
    </div>
    """, unsafe_allow_html=True)

    for pid, preset in BATERIAS_PRESETS.items():
        cor = preset["cor"]
        st.markdown(f"""
        <div class="card border-top border-4 border-{cor} p-3 rounded-3 shadow-sm mb-3 bg-white">
            <div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-1">
                <h5 class="mb-0 fw-bold">{preset['nome']}</h5>
                <span class="badge bg-{cor}-subtle text-{cor}-emphasis border border-{cor}-subtle px-2 py-1 rounded-pill">
                    {preset['badge']}
                </span>
            </div>
            <p class="text-secondary mb-2" style="font-size:0.9rem;">{preset['descricao']}</p>
            <div style="font-size:0.83rem; color:#495057;">
                <strong>⏱️ Duração estimada:</strong> {preset['tempo_estimado']} &nbsp;•&nbsp;
                <strong>🎯 Linha de Corte:</strong> Percentil P{preset['corte_percentil']} &nbsp;•&nbsp;
                <strong>📚 Quantidade de Exames:</strong> {len(preset['etapas'])} etapas sequenciais
            </div>
        </div>
        """, unsafe_allow_html=True)

        with st.expander(f"📋 Ver os {len(preset['etapas'])} exames incluídos em '{preset['nome']}'", expanded=(pid == "padrao_avalia")):
            for et in preset["etapas"]:
                mins = et["tempo_seg"] // 60
                segs = et["tempo_seg"] % 60
                t_str = f"{mins}m{segs:02d}s" if segs else f"{mins} min"
                st.markdown(f"- **{et['titulo']}** — `{t_str}` *(Avalia: {et['competencia_edital']})*")

        if st.button(
            f"🚀 Iniciar {preset['nome']}",
            key=f"btn_start_preset_{pid}",
            type="primary" if pid == "padrao_avalia" else "secondary",
            width="stretch",
        ):
            st.session_state[bat_key] = {
                "nome": preset["nome"],
                "corte_percentil": preset["corte_percentil"],
                "etapas": [dict(e) for e in preset["etapas"]],
                "etapa_idx": 0,
                "resultados": [],
                "seed_base": random.randint(100000, 9999999),
            }
            st.rerun()
        st.write("")


def render_aba_simulado_personalizado():
    """Aba 2: Construtor de Simulado Sob Medida + Treino Isolado por Exame."""
    bat_custom_key = "psico_bateria_custom_ativa"
    if bat_custom_key in st.session_state:
        _executar_etapa_ativa(bat_custom_key)
        return

    st.subheader("⚙️ Simulado Personalizado & Treino Isolado por Teste")

    modo_uso = st.radio(
        "Escolha como deseja treinar agora:",
        options=[
            "🎯 Treinar 1 Exame Isolado (Escolha o teste, tempo e tamanho agora)",
            "🛠️ Montar Minha Bateria Personalizada (Vários exames em sequência)",
        ],
        horizontal=True,
        key="psico_custom_mode_radio",
    )

    st.divider()

    if modo_uso.startswith("🎯"):
        c_sel, c_corte = st.columns([2.2, 1])
        with c_sel:
            exame_escolhido = st.selectbox(
                "Selecione o instrumento preparatório:",
                options=[
                    "1. Atenção Concentrada (Foco Sustentado — 3 Alvos Fixos)",
                    "2. Atenção Alternada (Mudança de Alvo a Cada Linha)",
                    "3. Atenção Dividida (Busca Simultânea Multi-Critério)",
                    "4. Diferenciação Perceptual de Pares (= ou ≠)",
                    "5. Memória Visual Categorizada (Exposição + Evocação)",
                    "6. Memória Operacional de Plantão Policial Penal",
                    "7. Inteligência Geral — Matrizes Lógicas Não-Verbais (SVG)",
                    "8. Inventário de Perfil Profissiográfico PPRN + Escalas V/DS",
                ],
                key="solo_exam_select",
            )
        with c_corte:
            corte_solo = st.select_slider(
                "Régua de Corte (Percentil):",
                options=[20, 25, 30, 35, 40, 50, 60],
                value=30,
                key="solo_corte_slider",
            )

        idx_op = int(exame_escolhido.split(".")[0])

        if idx_op in (1, 2, 3, 4):
            mapa_sub = {1: "concentrada", 2: "alternada", 3: "dividida", 4: "diferenciacao"}
            sub = mapa_sub[idx_op]
            info = SUBTIPOS_ATENCAO_INFO[sub]
            p1, p2, p3 = st.columns(3)
            with p1:
                t_seg = st.slider(
                    "Tempo limite (segundos):",
                    min_value=45,
                    max_value=360,
                    value=info["tempo_padrao"],
                    step=15,
                    key=f"solo_t_{sub}",
                )
            with p2:
                if sub == "diferenciacao":
                    q_it = st.slider("Quantidade de pares:", 30, 120, 80, 10, key="solo_q_dif")
                else:
                    q_it = st.select_slider("Tamanho da Folha (estímulos):", options=[200, 300, 400, 440, 500], value=400, key=f"solo_q_{sub}")
            with p3:
                anul = st.toggle("Permitir anular erro c/ círculo (2º clique)", value=True, key=f"solo_an_{sub}")

            render_simulador_atencao(
                subtipo=sub,
                tempo_seg=t_seg,
                qtd_itens=q_it,
                permitir_anulacao=anul,
                corte_percentil=corte_solo,
                seed=20270117 + idx_op * 31,
                key_prefix=f"solo_att_{sub}_{t_seg}_{q_it}_{int(anul)}",
            )

        elif idx_op in (5, 6):
            sub = "pictorica" if idx_op == 5 else "operacional"
            p1, p2, p3 = st.columns(3)
            with p1:
                t_m = st.slider("Tempo de Memorização (segundos):", 20, 150, 60, 10, key=f"solo_tm_{sub}")
            with p2:
                t_e = st.slider("Tempo de Evocação (segundos):", 45, 240, 120, 15, key=f"solo_te_{sub}")
            with p3:
                if sub == "pictorica":
                    q_m = st.select_slider("Qtd. de figuras no painel:", options=[18, 24, 30, 36, 42, 48], value=36, key="solo_qm_pic")
                else:
                    q_m = 10
                    st.info("10 questões sobre o Quadro Tático")

            render_simulador_memoria(
                subtipo=sub,
                tempo_memo_seg=t_m,
                tempo_evoc_seg=t_e,
                qtd_itens=q_m,
                corte_percentil=corte_solo,
                key_prefix=f"solo_mem_{sub}_{t_m}_{t_e}_{q_m}",
            )

        elif idx_op == 7:
            p1, p2 = st.columns(2)
            with p1:
                q_mat = st.select_slider("Quantidade de Matrizes 3×3:", options=[9, 12, 18, 24, 30, 36], value=18, key="solo_q_mat")
            with p2:
                t_min = st.slider("Tempo total (minutos):", min_value=5, max_value=45, value=max(8, int(q_mat * 0.85)), key="solo_t_mat")

            render_simulador_raciocinio(
                qtd_itens=q_mat,
                tempo_seg=t_min * 60,
                corte_percentil=corte_solo,
                key_prefix=f"solo_rac_{q_mat}_{t_min}",
            )

        else:
            p1, p2 = st.columns(2)
            with p1:
                mod_inv = st.radio("Extensão do Inventário:", options=[36, 66], format_func=lambda x: f"{x} Afirmações ({'Compacto' if x==36 else 'Completo Oficial'})", horizontal=True, key="solo_q_pers")
            with p2:
                t_inv = st.slider("Tempo máximo (minutos):", 5, 35, 12 if mod_inv == 36 else 20, key="solo_t_pers")

            render_simulador_personalidade(
                qtd_itens=mod_inv,
                tempo_seg=t_inv * 60,
                key_prefix=f"solo_pers_{mod_inv}_{t_inv}",
            )
        return

    # MODO CONSTRUTOR DE BATERIA PERSONALIZADA
    st.markdown("#### 🛠️ Configure Sua Bateria Multi-Exames Sob Medida")
    st.caption("Marque os exames que deseja encadear, ajuste o fator de tempo, densidade de questões e linha de corte:")

    catalogo_opcoes = [
        ("ac", "Atenção Concentrada (3 Alvos Fixos)", True),
        ("aa", "Atenção Alternada (Alvo por Linha)", True),
        ("ad", "Atenção Dividida (4 Mostradores Multi-Critério)", False),
        ("tdo", "Diferenciação Perceptual de Pares (= ou ≠)", False),
        ("mem_v", "Memória Visual Categorizada (3 Setores)", True),
        ("mem_op", "Memória Operacional de Plantão Penal", False),
        ("mat", "Matrizes Lógicas Não-Verbais (Raciocínio)", True),
        ("palo", "Expressivo / Ritmo Psicomotor (5×1 min)", False),
        ("pers", "Inventário de Perfil Profissiográfico PPRN", True),
    ]

    cols_chk = st.columns(3)
    escolhidos = []
    for idx_c, (cid, cnome, padrao_on) in enumerate(catalogo_opcoes):
        with cols_chk[idx_c % 3]:
            if st.checkbox(cnome, value=padrao_on, key=f"chk_bat_{cid}"):
                escolhidos.append(cid)

    st.write("")
    cfg1, cfg2, cfg3, cfg4 = st.columns(4)
    with cfg1:
        fator_tempo = st.selectbox(
            "⏱️ Regime de Tempo:",
            options=[
                (0.80, "Pressão Alta (−20% tempo)"),
                (1.00, "Padrão Oficial SATEPSI (1,0×)"),
                (1.25, "Modo Adaptação (+25% tempo)"),
                (1.50, "Treino Estendido (+50% tempo)"),
            ],
            index=1,
            format_func=lambda x: x[1],
            key="custom_bat_ftempo",
        )[0]
    with cfg2:
        escala_itens = st.selectbox(
            "📏 Extensão das Provas:",
            options=[
                ("curta", "Compacta (Treino Rápido)"),
                ("padrao", "Padrão Oficial de Sala"),
                ("longa", "Estendida (Resistência)"),
            ],
            index=1,
            format_func=lambda x: x[1],
            key="custom_bat_ext",
        )[0]
    with cfg3:
        corte_bat = st.select_slider(
            "🎯 Corte Mínimo (Percentil):",
            options=[20, 25, 30, 35, 40, 45, 50],
            value=30,
            key="custom_bat_corte",
        )
    with cfg4:
        caneta_anul = st.toggle(
            "Permitir anular erro na Atenção",
            value=True,
            key="custom_bat_anul",
        )

    if not escolhidos:
        st.warning("Selecione ao menos 1 exame acima para montar sua bateria personalizada.")
        return

    mapa_qtd = {
        "curta": {"att": 240, "tdo": 50, "mem": 24, "mat": 12, "pers": 36},
        "padrao": {"att": 400, "tdo": 80, "mem": 36, "mat": 18, "pers": 66},
        "longa": {"att": 480, "tdo": 100, "mem": 48, "mat": 30, "pers": 66},
    }[escala_itens]

    etapas_montadas = []
    ordem = 1
    for cid in escolhidos:
        if cid == "ac":
            etapas_montadas.append({"ordem": ordem, "tipo": "atencao", "subtipo": "concentrada", "titulo": f"Exame {ordem} • Atenção Concentrada", "tempo_seg": int(120 * fator_tempo), "qtd_itens": mapa_qtd["att"], "permitir_anulacao": caneta_anul, "competencia_edital": "CAPACIDADE ATENCIONAL"})
        elif cid == "aa":
            etapas_montadas.append({"ordem": ordem, "tipo": "atencao", "subtipo": "alternada", "titulo": f"Exame {ordem} • Atenção Alternada", "tempo_seg": int(150 * fator_tempo), "qtd_itens": mapa_qtd["att"], "permitir_anulacao": caneta_anul, "competencia_edital": "CAPACIDADE ATENCIONAL / ADAPTABILIDADE"})
        elif cid == "ad":
            etapas_montadas.append({"ordem": ordem, "tipo": "atencao", "subtipo": "dividida", "titulo": f"Exame {ordem} • Atenção Dividida", "tempo_seg": int(240 * fator_tempo), "qtd_itens": mapa_qtd["att"], "permitir_anulacao": caneta_anul, "competencia_edital": "CAPACIDADE ATENCIONAL"})
        elif cid == "tdo":
            etapas_montadas.append({"ordem": ordem, "tipo": "atencao", "subtipo": "diferenciacao", "titulo": f"Exame {ordem} • Diferenciação de Pares", "tempo_seg": int(120 * fator_tempo), "qtd_itens": mapa_qtd["tdo"], "permitir_anulacao": caneta_anul, "competencia_edital": "CAPACIDADE ATENCIONAL"})
        elif cid == "mem_v":
            tm = int(60 * fator_tempo)
            te = int(120 * fator_tempo)
            etapas_montadas.append({"ordem": ordem, "tipo": "memoria", "subtipo": "pictorica", "titulo": f"Exame {ordem} • Memória Visual Categorizada", "tempo_seg": tm + te, "tempo_memo_seg": tm, "tempo_evoc_seg": te, "qtd_itens": mapa_qtd["mem"], "competencia_edital": "MEMÓRIA"})
        elif cid == "mem_op":
            tm = int(60 * fator_tempo)
            te = int(120 * fator_tempo)
            etapas_montadas.append({"ordem": ordem, "tipo": "memoria", "subtipo": "operacional", "titulo": f"Exame {ordem} • Memória Operacional Policial", "tempo_seg": tm + te, "tempo_memo_seg": tm, "tempo_evoc_seg": te, "qtd_itens": 10, "competencia_edital": "MEMÓRIA"})
        elif cid == "mat":
            qm = mapa_qtd["mat"]
            etapas_montadas.append({"ordem": ordem, "tipo": "raciocinio", "subtipo": "matrizes", "titulo": f"Exame {ordem} • Matrizes Lógicas ({qm} itens)", "tempo_seg": int(qm * 50 * fator_tempo), "qtd_itens": qm, "competencia_edital": "INTELIGÊNCIA GERAL"})
        elif cid == "palo":
            etapas_montadas.append({"ordem": ordem, "tipo": "palografico", "subtipo": "padrao_5min", "titulo": f"Exame {ordem} • Ritmo Psicomotor (5×1 min)", "tempo_seg": 300, "qtd_itens": 5, "competencia_edital": "CONTROLE EMOCIONAL / INICIATIVA"})
        elif cid == "pers":
            qp = mapa_qtd["pers"]
            etapas_montadas.append({"ordem": ordem, "tipo": "personalidade", "subtipo": "custom", "titulo": f"Exame {ordem} • Inventário de Perfil PPRN ({qp} itens)", "tempo_seg": int((600 if qp == 36 else 1200) * fator_tempo), "qtd_itens": qp, "competencia_edital": "PERFIL COMPORTAMENTAL (TABELA 15.1)"})
        ordem += 1

    tempo_total_min = round(sum(e["tempo_seg"] for e in etapas_montadas) / 60.0, 1)
    st.info(
        f"📦 **Resumo da Sua Bateria Personalizada:** **{len(etapas_montadas)} exames** selecionados • "
        f"Tempo total de cronômetro: **~{tempo_total_min} minutos** • Corte: **Percentil P{corte_bat}**"
    )

    if st.button("🚀 INICIAR MINHA BATERIA PERSONALIZADA AGORA", type="primary", width="stretch", key="btn_go_custom_bat"):
        st.session_state[bat_custom_key] = {
            "nome": f"Bateria Personalizada ({len(etapas_montadas)} Exames)",
            "corte_percentil": corte_bat,
            "etapas": etapas_montadas,
            "etapa_idx": 0,
            "resultados": [],
            "seed_base": random.randint(100000, 9999999),
        }
        st.rerun()
