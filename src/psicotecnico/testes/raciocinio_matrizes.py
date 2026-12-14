"""
Motor Autoral de Inteligência Geral & Raciocínio Não-Verbal (Tabela 15.1 — INTELIGÊNCIA GERAL).
Gera algoritmicamente 36 Matrizes Lógicas Visuais 3×3 inéditas em SVG vetorial nítido,
organizadas em 3 Séries de complexidade progressiva (mecânica inspirada na literatura
clássica de matrizes progressivas não-verbais, G-36, R-1 e lógica espacial, 100% original):
- Série A (Itens 1 a 12): Progressão Quantitativa, Rotação Angular e Continuidade Espacial
- Série B (Itens 13 a 24): Permutação Matricial ( Quadrado Latino Visual) e Simetria Composta
- Série C (Itens 25 a 36): Álgebra Visual Booleana (Soma, Subtração e XOR de Traços Geométricos)

Inclui cronômetro regressivo em tempo real, bloqueio por esgotamento de tempo,
navegador de Folha de Respostas e Gabarito Comentado passo a passo!
"""

import random
import time
import streamlit as st
import streamlit.components.v1 as components


def _svg_cell_box(inner_svg: str, size: int = 84, is_missing: bool = False, bg: str = "#ffffff") -> str:
    if is_missing:
        return (
            f'<svg width="{size}" height="{size}" viewBox="0 0 100 100">'
            f'<rect x="3" y="3" width="94" height="94" rx="10" fill="#eef4ff" stroke="#0d6efd" stroke-width="3" stroke-dasharray="7,5"/>'
            f'<text x="50" y="61" text-anchor="middle" font-size="36" font-weight="800" fill="#0d6efd">?</text>'
            f'</svg>'
        )
    return (
        f'<svg width="{size}" height="{size}" viewBox="0 0 100 100">'
        f'<rect x="3" y="3" width="94" height="94" rx="8" fill="{bg}" stroke="#adb5bd" stroke-width="2"/>'
        f'{inner_svg}</svg>'
    )


def _draw_shape_primitive(shape: str, fill_mode: str, count: int = 1, rot: int = 0, extra_dot: bool = False) -> str:
    """Desenha formas geométricas vetoriais limpas para compor células 3x3."""
    color = "#181c20"
    fill = color if fill_mode == "solid" else ("#ced4da" if fill_mode == "gray" else "none")
    stroke_w = "3.2"

    def single(cx, cy, r):
        if shape == "circle":
            s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{color}" stroke-width="{stroke_w}"/>'
        elif shape == "square":
            s = f'<rect x="{cx-r}" y="{cy-r}" width="{2*r}" height="{2*r}" fill="{fill}" stroke="{color}" stroke-width="{stroke_w}"/>'
        elif shape == "diamond":
            s = f'<polygon points="{cx},{cy-r-2} {cx+r+2},{cy} {cx},{cy+r+2} {cx-r-2},{cy}" fill="{fill}" stroke="{color}" stroke-width="{stroke_w}"/>'
        elif shape == "triangle":
            s = f'<polygon points="{cx},{cy-r-2} {cx+r+2},{cy+r} {cx-r-2},{cy+r}" fill="{fill}" stroke="{color}" stroke-width="{stroke_w}"/>'
        else:  # arrow
            s = (
                f'<line x1="{cx}" y1="{cy+r}" x2="{cx}" y2="{cy-r}" stroke="{color}" stroke-width="4" stroke-linecap="round"/>'
                f'<polyline points="{cx-10},{cy-r+11} {cx},{cy-r} {cx+10},{cy-r+11}" fill="none" stroke="{color}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
            )
        return s

    positions = {
        1: [(50, 50, 22)],
        2: [(33, 50, 14), (67, 50, 14)],
        3: [(50, 30, 12), (31, 66, 12), (69, 66, 12)],
        4: [(33, 33, 12), (67, 33, 12), (33, 67, 12), (67, 67, 12)],
        5: [(30, 30, 10), (70, 30, 10), (50, 50, 10), (30, 70, 10), (70, 70, 10)],
    }
    pts = positions.get(max(1, min(5, count)), positions[1])
    svg = "".join(single(cx, cy, r) for cx, cy, r in pts)
    if extra_dot:
        svg += '<circle cx="82" cy="18" r="6" fill="#0d6efd"/>'
    if rot != 0:
        svg = f'<g transform="rotate({rot} 50 50)">{svg}</g>'
    return svg


def _draw_boolean_segments(mask: int) -> str:
    """
    Desenha um subconjunto de 8 segmentos geométricos (Álgebra Visual Booleana: União, Interseção e XOR).
    Bits 0..7 controlam linhas/arcos independentes dentro da célula 100x100.
    """
    segs = [
        '<line x1="20" y1="20" x2="80" y2="20" stroke="#181c20" stroke-width="4.5" stroke-linecap="round"/>',  # 1 topo
        '<line x1="20" y1="80" x2="80" y2="80" stroke="#181c20" stroke-width="4.5" stroke-linecap="round"/>',  # 2 base
        '<line x1="20" y1="20" x2="20" y2="80" stroke="#181c20" stroke-width="4.5" stroke-linecap="round"/>',  # 4 esq
        '<line x1="80" y1="20" x2="80" y2="80" stroke="#181c20" stroke-width="4.5" stroke-linecap="round"/>',  # 8 dir
        '<line x1="20" y1="20" x2="80" y2="80" stroke="#0d6efd" stroke-width="4" stroke-linecap="round"/>',    # 16 diag1
        '<line x1="80" y1="20" x2="20" y2="80" stroke="#0d6efd" stroke-width="4" stroke-linecap="round"/>',    # 32 diag2
        '<circle cx="50" cy="50" r="14" fill="none" stroke="#181c20" stroke-width="3.5"/>',                    # 64 anel central
        '<circle cx="50" cy="50" r="5.5" fill="#dc3545"/>',                                                    # 128 núcleo
    ]
    out = []
    for bit in range(8):
        if mask & (1 << bit):
            out.append(segs[bit])
    if not out:
        out.append('<circle cx="50" cy="50" r="2.5" fill="#adb5bd"/>')
    return "".join(out)


def gerar_banco_matrizes(qtd: int = 18, seed: int = 20270117) -> list[dict]:
    """
    Gera um caderno estruturado e determinístico (por seed) de `qtd` matrizes 3x3 inéditas,
    distribuídas equilibradamente entre Série A (Progressão/Rotação), Série B (Permutação/Analogia)
    e Série C (Lógica Booleana Visual XOR/Soma/Subtração), cada uma com 6 alternativas (A..F).
    """
    rng = random.Random(seed)
    shapes_all = ["circle", "square", "triangle", "diamond", "arrow"]
    fills_all = ["hollow", "gray", "solid"]
    questoes = []

    for idx in range(qtd):
        frac = idx / max(1, qtd)
        if frac < 0.34:
            serie = "Série A • Progressão & Rotação"
            regra_tipo = idx % 3
            if regra_tipo == 0:
                # Progressão aritmética de quantidade nas linhas e colunas
                sh = shapes_all[idx % 4]
                fl = fills_all[idx % 3]
                cells = []
                for r in range(3):
                    for c in range(3):
                        cnt = 1 + r + c  # 1..5
                        cells.append(_draw_shape_primitive(sh, fl, count=cnt))
                ans_svg = cells[8]
                wrong_svgs = [
                    _draw_shape_primitive(sh, fl, count=4),
                    _draw_shape_primitive(sh, fl, count=3),
                    _draw_shape_primitive(sh, fills_all[(idx + 1) % 3], count=5),
                    _draw_shape_primitive(shapes_all[(idx + 1) % 4], fl, count=5),
                    _draw_shape_primitive(sh, fl, count=2),
                ]
                explicacao = (
                    "Progressão quantitativa bidimensional: a cada passo para a direita (+1) "
                    "e para baixo (+1), o número de elementos aumenta em 1 unidade (Linha 3: 3 → 4 → 5 elementos)."
                )
            elif regra_tipo == 1:
                # Rotação angular constante (+45° ou +90° por coluna e por linha)
                step = 90 if idx % 2 == 0 else 45
                base_rot = (idx * 45) % 360
                fl = fills_all[idx % 3]
                cells = []
                for r in range(3):
                    for c in range(3):
                        ang = (base_rot + (r + c) * step) % 360
                        cells.append(_draw_shape_primitive("arrow", fl, count=1, rot=ang))
                ans_svg = cells[8]
                ans_ang = (base_rot + 4 * step) % 360
                wrong_svgs = [
                    _draw_shape_primitive("arrow", fl, count=1, rot=(ans_ang + 90) % 360),
                    _draw_shape_primitive("arrow", fl, count=1, rot=(ans_ang + 180) % 360),
                    _draw_shape_primitive("arrow", fl, count=1, rot=(ans_ang + 270) % 360),
                    _draw_shape_primitive("arrow", fl, count=1, rot=(ans_ang + 45) % 360, extra_dot=True),
                    _draw_shape_primitive("arrow", fl, count=2, rot=ans_ang),
                ]
                explicacao = (
                    f"Rotação vetorial progressiva: o vetor gira +{step}° no sentido horário a cada "
                    f"coluna para a direita e +{step}° a cada linha para baixo."
                )
            else:
                # Forma constante por linha + preenchimento constante por coluna
                row_shapes = rng.sample(["circle", "square", "triangle", "diamond"], 3)
                col_fills = rng.sample(fills_all, 3)
                cnt = 1 + (idx % 3)
                cells = []
                for r in range(3):
                    for c in range(3):
                        cells.append(_draw_shape_primitive(row_shapes[r], col_fills[c], count=cnt))
                ans_svg = cells[8]
                wrong_svgs = [
                    _draw_shape_primitive(row_shapes[2], col_fills[0], count=cnt),
                    _draw_shape_primitive(row_shapes[2], col_fills[1], count=cnt),
                    _draw_shape_primitive(row_shapes[1], col_fills[2], count=cnt),
                    _draw_shape_primitive(row_shapes[0], col_fills[2], count=cnt),
                    _draw_shape_primitive(row_shapes[2], col_fills[2], count=(cnt % 4) + 1),
                ]
                explicacao = (
                    "Cruzamento de atributos linha × coluna: cada linha mantém a mesma figura geométrica "
                    "e cada coluna mantém o mesmo padrão de preenchimento."
                )

        elif frac < 0.68:
            serie = "Série B • Permutação & Quadrado Latino"
            # Quadrado Latino 3x3 duplo (Forma + Preenchimento + Quantidade nunca se repetem na linha/coluna)
            s3 = rng.sample(["circle", "square", "triangle", "diamond"], 3)
            f3 = rng.sample(fills_all, 3)
            c3 = rng.sample([1, 2, 3, 4], 3)
            dual_count = (idx % 2 == 1)
            cells = []
            for r in range(3):
                for c in range(3):
                    sh = s3[(r + c) % 3]
                    fl = f3[(r + 2 * c) % 3]
                    cnt = c3[(2 * r + c) % 3] if dual_count else 1
                    cells.append(_draw_shape_primitive(sh, fl, count=cnt))
            ans_svg = cells[8]
            ans_sh = s3[(2 + 2) % 3]
            ans_fl = f3[(2 + 4) % 3]
            ans_cnt = c3[(4 + 2) % 3] if dual_count else 1
            wrong_svgs = [
                _draw_shape_primitive(s3[0], ans_fl, count=ans_cnt),
                _draw_shape_primitive(ans_sh, f3[1], count=ans_cnt),
                _draw_shape_primitive(s3[2], f3[2], count=(ans_cnt % 3) + 1),
                _draw_shape_primitive(s3[1], f3[0], count=ans_cnt),
                _draw_shape_primitive(ans_sh, ans_fl, count=ans_cnt, extra_dot=True),
            ]
            explicacao = (
                "Permutação em Quadrado Latino: em cada linha e em cada coluna aparecem exatamente "
                "uma vez cada uma das 3 formas e cada um dos 3 preenchimentos"
                + (" (além das 3 quantidades distintas)." if dual_count else ".")
            )

        else:
            serie = "Série C • Álgebra Visual Booleana"
            op_mode = idx % 3  # 0: União (OR), 1: Diferença Simétrica (XOR), 2: Interseção (AND)
            cells = []
            row_masks = []
            for r in range(3):
                m1 = rng.randint(5, 190)
                m2 = rng.randint(5, 190)
                if m1 == m2:
                    m2 ^= 0b00110101
                if op_mode == 0:
                    m3 = m1 | m2
                elif op_mode == 1:
                    m3 = m1 ^ m2
                    if m3 == 0:
                        m2 ^= 0b01000100
                        m3 = m1 ^ m2
                else:
                    m1 |= 0b00001111
                    m2 |= 0b00000101
                    m3 = m1 & m2
                row_masks.append((m1, m2, m3))
                for m in (m1, m2, m3):
                    cells.append(_draw_boolean_segments(m))

            ans_mask = row_masks[2][2]
            ans_svg = cells[8]
            cand_masks = []
            for delta in [0b00010000, 0b00100000, 0b01000001, 0b10000010, 0b00001100, 0b00110001]:
                cm = ans_mask ^ delta
                if cm != ans_mask and cm not in cand_masks:
                    cand_masks.append(cm)
            wrong_svgs = [_draw_boolean_segments(cm) for cm in cand_masks[:5]]
            nomes_op = {
                0: "Superposição Aditiva (União OR): a 3ª coluna resulta da soma visual de todos os traços presentes na 1ª e na 2ª colunas.",
                1: "Diferença Simétrica (Regra XOR): na 3ª coluna permanecem APENAS os traços que aparecem na 1ª OU na 2ª coluna, anulando-se os traços repetidos em ambas!",
                2: "Filtro de Interseção (Regra AND): na 3ª coluna permanecem APENAS os traços comuns que aparecem simultaneamente na 1ª e na 2ª colunas.",
            }
            explicacao = nomes_op[op_mode]

        # Garantir 6 alternativas únicas (1 correta + 5 distratores distintos)
        unique_wrongs = []
        for w in wrong_svgs:
            if w != ans_svg and w not in unique_wrongs:
                unique_wrongs.append(w)
        while len(unique_wrongs) < 5:
            extra = _draw_boolean_segments(rng.randint(1, 254))
            if extra != ans_svg and extra not in unique_wrongs:
                unique_wrongs.append(extra)

        opcoes_raw = [(ans_svg, True)] + [(w, False) for w in unique_wrongs[:5]]
        rng.shuffle(opcoes_raw)
        letras = ["A", "B", "C", "D", "E", "F"]
        gabarito_letra = "A"
        opcoes_fmt = []
        for l_idx, (svg_inner, is_ok) in enumerate(opcoes_raw):
            if is_ok:
                gabarito_letra = letras[l_idx]
            opcoes_fmt.append({"letra": letras[l_idx], "svg": _svg_cell_box(svg_inner, size=74)})

        matriz_html = (
            '<div style="display:inline-grid; grid-template-columns:repeat(3, 86px); gap:6px; '
            'padding:12px; background:#f8f9fa; border:2px solid #dee2e6; border-radius:10px;">'
            + "".join(_svg_cell_box(cells[i], size=84, is_missing=(i == 8)) for i in range(9))
            + "</div>"
        )

        questoes.append({
            "num": idx + 1,
            "serie": serie,
            "matriz_html": matriz_html,
            "opcoes": opcoes_fmt,
            "gabarito": gabarito_letra,
            "explicacao": explicacao,
        })

    return questoes


def render_simulador_raciocinio(
    qtd_itens: int = 18,
    tempo_seg: int = 900,
    corte_percentil: int = 30,
    seed: int = 20270117,
    key_prefix: str = "rac_solo",
    modo_bateria: bool = False,
    on_registro_callback=None,
):
    """Renderiza o caderno cronometrado de Matrizes Lógicas Não-Verbais em SVG."""
    state_key = f"{key_prefix}_state"
    if state_key not in st.session_state:
        st.session_state[state_key] = {
            "status": "setup",  # setup | running | finished
            "seed": seed,
            "start_ts": 0.0,
            "idx_atual": 0,
            "respostas": {},
            "questoes": [],
        }

    st_data = st.session_state[state_key]

    if st_data["status"] == "setup":
        st.markdown(f"""
        <div class="card bg-light border-start border-4 border-primary p-3 rounded-3 mb-3">
            <div class="fw-bold text-primary mb-1">
                <i class="bi bi-grid-3x3-gap-fill me-1"></i> Prova de Inteligência Geral & Raciocínio Não-Verbal ({qtd_itens} Matrizes Progressivas)
            </div>
            <div style="font-size:0.9rem; line-height:1.55;">
                • <strong>O que avalia (Tabela 15.1 do Edital PPRN):</strong> Raciocínio lógico-abstrato, observação sistemática, dedução de padrões espaciais e álgebra visual.<br>
                • <strong>Tempo rigoroso:</strong> <strong>{tempo_seg // 60} min {tempo_seg % 60:02d}s</strong> para resolver <strong>{qtd_itens} matrizes 3×3</strong> (Séries A, B e C em ordem crescente de dificuldade).<br>
                • Não há desconto por erro em testes de raciocínio (diferente da atenção): se o tempo estiver acabando, não deixe questões em branco!
            </div>
        </div>
        """, unsafe_allow_html=True)

        c1, c2 = st.columns([2, 1])
        with c1:
            if st.button("▶️ INICIAR CADERNO DE MATRIZES AGORA", type="primary", width="stretch", key=f"{key_prefix}_start"):
                st_data["questoes"] = gerar_banco_matrizes(qtd=qtd_itens, seed=st_data["seed"])
                st_data["respostas"] = {}
                st_data["idx_atual"] = 0
                st_data["start_ts"] = time.time()
                st_data["status"] = "running"
                st.rerun()
        with c2:
            if st.button("🔄 Gerar Matrizes Inéditas", width="stretch", key=f"{key_prefix}_reseed"):
                st_data["seed"] = random.randint(100000, 9999999)
                st.toast("Novo caderno inédito sorteado!")
        return

    if st_data["status"] == "running":
        elapsed = time.time() - st_data["start_ts"]
        rem_sec = int(max(0, tempo_seg - elapsed))
        if rem_sec <= 0:
            st_data["status"] = "finished"
            st_data["elapsed_final"] = tempo_seg
            st.rerun()

        # Cronômetro visual ao vivo no topo
        components.html(f"""
        <div style="display:flex; justify-content:space-between; align-items:center; background:#e7f1ff; border:2px solid #0d6efd; border-radius:8px; padding:8px 14px; font-family:system-ui,sans-serif;">
          <span style="font-weight:800; color:#084298; font-size:0.9rem;">⏱️ CRONÔMETRO OFICIAL EM ANDAMENTO ({len(st_data['respostas'])}/{qtd_itens} respondidas)</span>
          <span id="liveClk" style="font-weight:900; font-size:1.3rem; color:#084298; font-variant-numeric:tabular-nums;">--:--</span>
        </div>
        <script>
          let r = {rem_sec};
          const el = document.getElementById("liveClk");
          function tick() {{
            const m = String(Math.floor(r/60)).padStart(2,'0');
            const s = String(r%60).padStart(2,'0');
            el.textContent = m + ":" + s;
            if (r <= 60) el.style.color = "#dc3545";
            if (r > 0) r--;
          }}
          tick(); setInterval(tick, 1000);
        </script>
        """, height=58)

        questoes = st_data["questoes"]
        q_idx = st_data["idx_atual"]
        q = questoes[q_idx]

        col_mat, col_opts = st.columns([1.15, 1.35])
        with col_mat:
            st.markdown(
                f"**Questão {q['num']} de {qtd_itens}** &nbsp;•&nbsp; "
                f"<span class='badge bg-primary-subtle text-primary-emphasis'>{q['serie']}</span>",
                unsafe_allow_html=True,
            )
            st.markdown(q["matriz_html"], unsafe_allow_html=True)

        with col_opts:
            st.markdown("**Qual peça completa logicamente o espaço `?` da matriz?**")
            marked_let = st_data["respostas"].get(q["num"])
            opt_cols = st.columns(3)
            for i, op in enumerate(q["opcoes"]):
                with opt_cols[i % 3]:
                    border = "3px solid #0d6efd" if marked_let == op["letra"] else "1px solid #dee2e6"
                    bg = "#e7f1ff" if marked_let == op["letra"] else "#ffffff"
                    st.markdown(
                        f'<div style="text-align:center; padding:6px; border:{border}; background:{bg}; border-radius:8px; margin-bottom:4px;">'
                        f'<div style="font-weight:800; font-size:0.82rem; margin-bottom:2px;">Opção {op["letra"]}</div>'
                        f'{op["svg"]}</div>',
                        unsafe_allow_html=True,
                    )
                    btn_t = "primary" if marked_let == op["letra"] else "secondary"
                    if st.button(f"Marcar {op['letra']}", key=f"{key_prefix}_q{q['num']}_{op['letra']}", type=btn_t, width="stretch"):
                        st_data["respostas"][q["num"]] = op["letra"]
                        if q_idx < qtd_itens - 1:
                            st_data["idx_atual"] = q_idx + 1
                        st.rerun()

        st.write("")
        nav1, nav2, nav3 = st.columns([1, 1, 1.3])
        with nav1:
            if st.button("⬅️ Questão Anterior", disabled=(q_idx == 0), width="stretch", key=f"{key_prefix}_prev"):
                st_data["idx_atual"] = max(0, q_idx - 1)
                st.rerun()
        with nav2:
            if st.button("Próxima Questão ➡️", disabled=(q_idx >= qtd_itens - 1), width="stretch", key=f"{key_prefix}_next"):
                st_data["idx_atual"] = min(qtd_itens - 1, q_idx + 1)
                st.rerun()
        with nav3:
            if st.button("✅ Finalizar e Entregar Caderno", type="primary", width="stretch", key=f"{key_prefix}_finish"):
                st_data["elapsed_final"] = int(min(tempo_seg, time.time() - st_data["start_ts"]))
                st_data["status"] = "finished"
                st.rerun()

        # Grade rápida da Folha de Respostas
        with st.expander(f"🗂️ Mapa da Folha de Respostas ({len(st_data['respostas'])}/{qtd_itens} marcadas)", expanded=False):
            g_cols = st.columns(min(9, qtd_itens))
            for i, qi in enumerate(questoes):
                resp = st_data["respostas"].get(qi["num"], "—")
                with g_cols[i % len(g_cols)]:
                    if st.button(f"{qi['num']}:{resp}", key=f"{key_prefix}_jmp_{i}", width="stretch"):
                        st_data["idx_atual"] = i
                        st.rerun()
        return

    # STATUS == FINISHED
    questoes = st_data["questoes"]
    respostas = st_data["respostas"]
    acertos = sum(1 for q in questoes if respostas.get(q["num"]) == q["gabarito"])
    brancos = sum(1 for q in questoes if q["num"] not in respostas)
    erros = qtd_itens - acertos - brancos
    taxa = acertos / max(1, qtd_itens)

    tabela_pct = [
        (0.25, 10), (0.38, 20), (0.48, 30), (0.55, 40), (0.62, 50),
        (0.70, 65), (0.77, 75), (0.84, 85), (0.91, 95), (0.97, 99)
    ]
    pct = 5
    for lim, pv in tabela_pct:
        if taxa >= lim:
            pct = pv
    apto = pct >= corte_percentil

    if not st_data.get("registrado"):
        st_data["registrado"] = True
        reg = {
            "categoria": "Inteligência Geral",
            "exame": f"Matrizes Lógicas Não-Verbais ({qtd_itens} itens)",
            "subtipo": "matrizes",
            "acertos": acertos,
            "erros": erros,
            "omissoes": brancos,
            "pontos": acertos,
            "percentil": pct,
            "tempo_seg": st_data.get("elapsed_final", tempo_seg),
            "apto": apto,
            "corte_percentil": corte_percentil,
        }
        st.session_state.setdefault("psico_historico", []).append(reg)
        st_data["last_reg"] = reg

    cor_st = "success" if apto else "danger"
    txt_st = f"✅ APTO NO SIMULADO (Percentil P{pct} ≥ P{corte_percentil})" if apto else f"⚠️ ABAIXO DO CORTE (Percentil P{pct} < P{corte_percentil})"
    st.markdown(f"""
    <div class="card border-start border-4 border-{cor_st} p-3 rounded-3 mb-3 bg-white">
        <div class="d-flex flex-wrap justify-content-between align-items-center gap-2">
            <strong style="font-size:1.08rem;">🧠 Resultado • Inteligência Geral (Matrizes Progressivas)</strong>
            <span class="badge bg-{cor_st} px-3 py-2 rounded-pill">{txt_st}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Acertos", f"{acertos}/{qtd_itens}", f"{taxa*100:.1f}%")
    k2.metric("Erros", str(erros))
    k3.metric("Em Branco", str(brancos))
    k4.metric("Percentil Estimado", f"P{pct}", f"Tempo: {st_data.get('elapsed_final', 0)}s")

    with st.expander("📖 Ver Gabarito Comentado Lógica por Lógica", expanded=False):
        for q in questoes:
            marc = respostas.get(q["num"], "Em branco")
            ok = marc == q["gabarito"]
            icone = "✅" if ok else "❌"
            st.markdown(
                f"{icone} **Questão {q['num']} ({q['serie']})** — Sua resposta: `{marc}` | "
                f"**Gabarito: `{q['gabarito']}`**  \n"
                f"<span class='text-secondary' style='font-size:0.86rem;'>💡 *Regra lógica:* {q['explicacao']}</span>",
                unsafe_allow_html=True,
            )

    b1, b2 = st.columns(2)
    with b1:
        if modo_bateria and on_registro_callback:
            if st.button("➡️ Avançar para a Próxima Etapa da Bateria", type="primary", width="stretch", key=f"{key_prefix}_adv_bat"):
                on_registro_callback(st_data["last_reg"])
        else:
            if st.button("🔁 Realizar Novo Simulado de Matrizes", type="primary", width="stretch", key=f"{key_prefix}_restart"):
                st_data["seed"] = random.randint(100000, 9999999)
                st_data["status"] = "setup"
                st_data["registrado"] = False
                st.rerun()
