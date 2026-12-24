"""
Estação HTML5 / SVG / JS de Baixa Latência para Testes Não-Verbais de Inteligência,
Matrizes, Tríades Figurais, Dominós e Relógios:

1. G-36 / G-38 (Paradigma Boccalandro — Quadro com lacuna tracejada '(   )' e 6 opções 1..6)
2. RAVEN (Paradigma Matrizes Progressivas — Peça chanfrada em 5 séries A–E, 6/8 opções)
3. WMT-2 (Wiener Matrizen-Test 2 — 18 matrizes 3x3 de alta abstração, 8 opções, 25 min)
4. BETA-III Matricial (25 matrizes rápidas 2x2 em 5 minutos, 5 opções)
5. MIG (Medida de Inteligência Geral — 28 itens progressivos em 15 minutos, 5 opções)
6. R-1 Forma B (40 itens de completamento de padrões a matrizes compostas, 30 min, 6 opções)
7. TIG-NV (30 itens de classificação conceitual e invariância em tríades figurais, 20 min, 6 opções)
8. D-70 Dominós (44 itens em 25 min — aritmética base 7 [0..6] em grade, espiral e estrela radial,
   com entrada fiel das metades Superior [0..6] e Inferior [0..6])
9. Relógios Forma C (35 itens em 20 min — relógios analógicos SVG com regras independentes
   para ponteiro das horas e dos minutos, 4 alternativas analógicas A..D)
"""

import json
import streamlit.components.v1 as components

from src.psicotecnico.testes.atencao_html import render_barra_sincronizacao


SUBTIPOS_RACIOCINIO_NV = {
    "g38": {
        "nome": "G-38 / G-36 — Teste Não-Verbal de Inteligência",
        "sigla": "G-38",
        "qtd_padrao": 38,
        "tempo_padrao": 1800,
        "opcoes": 6,
        "descricao": "38 itens progressivos (identidade, analogia 2×2, rotação posicional 3×3 e álgebra de traços) com lacuna '(   )' e 6 alternativas numeradas.",
    },
    "g36": {
        "nome": "OG-36 (G-36) — Matrizes Não-Verbais",
        "sigla": "G-36",
        "qtd_padrao": 36,
        "tempo_padrao": 1800,
        "opcoes": 6,
        "descricao": "36 problemas não-verbais em ordem crescente de complexidade com 6 alternativas numeradas (1 a 6).",
    },
    "raven": {
        "nome": "Matrizes Progressivas (Séries A a E)",
        "sigla": "RAVEN",
        "qtd_padrao": 36,
        "tempo_padrao": 1800,
        "opcoes": 8,
        "descricao": "Padrão matricial contínuo com recorte chanfrado inferior direito: Séries A–B (6 peças) e Séries C–E (8 peças).",
    },
    "wmt2": {
        "nome": "WMT-2 — Matrizes de Viena (Forma Curta Superior)",
        "sigla": "WMT-2",
        "qtd_padrao": 18,
        "tempo_padrao": 1500,
        "opcoes": 8,
        "descricao": "18 matrizes 3×3 de maior densidade lógica (permutação multi-atributo e lógica booleana visual) com 8 alternativas.",
    },
    "beta3": {
        "nome": "BETA-III — Raciocínio Matricial Sob Velocidade",
        "sigla": "BETA-3",
        "qtd_padrao": 25,
        "tempo_padrao": 300,
        "opcoes": 5,
        "descricao": "Subteste rápido de 5 minutos com 25 quadros matriciais 2×2 e 5 alternativas figurais.",
    },
    "mig": {
        "nome": "MIG — Medida de Inteligência Geral",
        "sigla": "MIG",
        "qtd_padrao": 28,
        "tempo_padrao": 900,
        "opcoes": 5,
        "descricao": "28 problemas visuais combinando séries geométricas e matrizes analógicas em 15 minutos (5 opções).",
    },
    "r1_b": {
        "nome": "R-1 (Forma B) — Inteligência Não-Verbal",
        "sigla": "R1-B",
        "qtd_padrao": 40,
        "tempo_padrao": 1800,
        "opcoes": 6,
        "descricao": "40 questões progredindo de completamento de texturas/simetrias simples até matrizes de dupla transformação.",
    },
    "tig_nv": {
        "nome": "TIG-NV — Classificação e Tríades Não-Verbais",
        "sigla": "TIG-NV",
        "qtd_padrao": 30,
        "tempo_padrao": 1200,
        "opcoes": 6,
        "descricao": "Identifique a regra estrutural comum às 3 figuras da tríade superior e escolha a única alternativa pertencente à mesma classe.",
    },
    "d70": {
        "nome": "D-70 — Teste dos Dominós",
        "sigla": "D-70",
        "qtd_padrao": 44,
        "tempo_padrao": 1500,
        "opcoes": 0,
        "descricao": "44 problemas de lógica em base 7 (0 a 6 pontos) dispostos em grades, espirais e estrelas. Indique o topo [0–6] e a base [0–6] da pedra tracejada.",
    },
    "relogios_c": {
        "nome": "Relógios (Forma C — BGFM-4)",
        "sigla": "REL-C",
        "qtd_padrao": 35,
        "tempo_padrao": 1200,
        "opcoes": 4,
        "descricao": "Analise a lei de movimento independente do ponteiro curto (horas) e do ponteiro longo (minutos) e assinale o próximo relógio (A a D).",
    },
    "tri_visual": {
        "nome": "TRI — Teste Rápido de Inteligência (Matrizes 5 min)",
        "sigla": "TRI-VIS",
        "qtd_padrao": 15,
        "tempo_padrao": 300,
        "opcoes": 4,
        "descricao": "15 matrizes rápidas visuais (2×2 e 3×3) em apenas 5 minutos com 4 alternativas (a, b, c, d), fiel ao formato clássico do Teste Rápido de Inteligência.",
    },
    "trl": {
        "nome": "TRL — Teste de Raciocínio Lógico (15 Tarefas / 10 min)",
        "sigla": "TRL",
        "qtd_padrao": 15,
        "tempo_padrao": 600,
        "opcoes": 6,
        "descricao": "15 tarefas visuais 3×3 de progressão e permutação em faixas de símbolos (estrelas, polígonos e vetores) com 6 alternativas (A a F) em 10 minutos.",
    },
}


def render_simulador_raciocinio(
    subtipo: str = "g38",
    qtd_itens: int | None = None,
    tempo_seg: int | None = None,
    corte_percentil: int = 30,
    seed: int = 20270117,
    key_prefix: str = "rac_solo",
    modo_bateria: bool = False,
    on_registro_callback=None,
):
    """Renderiza a estação interativa HTML5/SVG para qualquer teste não-verbal da suíte."""
    if subtipo == "matrizes":
        subtipo = "g38"
    info = SUBTIPOS_RACIOCINIO_NV.get(subtipo, SUBTIPOS_RACIOCINIO_NV["g38"])
    q_final = int(qtd_itens if qtd_itens is not None else info["qtd_padrao"])
    t_final = int(tempo_seg if tempo_seg is not None else info["tempo_padrao"])

    cfg_js = json.dumps({
        "subtipo": subtipo,
        "nome": info["nome"],
        "sigla": info["sigla"],
        "descricao": info["descricao"],
        "qtd": q_final,
        "tempoSeg": t_final,
        "cortePercentil": int(corte_percentil),
        "seed": int(seed),
        "modoBateria": bool(modo_bateria),
    })

    html_app = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<style>
  * {{ box-sizing: border-box; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }}
  body {{ margin: 0; padding: 4px; background: #f8fafc; color: #0f172a; user-select: none; }}
  .ws {{ background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; overflow: hidden; }}
  .cmd-bar {{
    background: #0f172a; color: #f8fafc; padding: 10px 14px;
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px;
  }}
  .code-pill {{
    background: #1e293b; color: #93c5fd; border: 1px solid #334155;
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-size: 0.74rem; font-weight: 700; padding: 3px 8px; border-radius: 4px;
  }}
  .clock {{
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-variant-numeric: tabular-nums; font-size: 1.2rem; font-weight: 800;
    background: #1e293b; color: #f8fafc; border: 1px solid #475569;
    padding: 4px 12px; border-radius: 4px; min-width: 94px; text-align: center;
  }}
  .clock.warn {{ background: #7f1d1d; border-color: #ef4444; color: #fecaca; }}
  .btn {{
    cursor: pointer; border-radius: 4px; font-weight: 600; font-size: 0.81rem;
    padding: 6px 12px; border: 1px solid transparent; transition: all 0.12s;
  }}
  .btn-primary {{ background: #2563eb; color: #ffffff; }}
  .btn-primary:hover {{ background: #1d4ed8; }}
  .btn-danger {{ background: #dc2626; color: #ffffff; }}
  .btn-ghost {{ background: #1e293b; color: #cbd5e1; border-color: #334155; }}
  .btn-ghost:hover {{ background: #334155; color: #ffffff; }}
  .btn-nav {{ background: #f1f5f9; color: #0f172a; border-color: #cbd5e1; }}
  .btn-nav:hover {{ background: #e2e8f0; }}

  .layout {{ display: grid; grid-template-columns: 1fr 220px; min-height: 500px; }}
  @media (max-width: 760px) {{ .layout {{ grid-template-columns: 1fr; }} }}

  .stage {{ padding: 14px 16px; border-right: 1px solid #e2e8f0; display: flex; flex-direction: column; justify-content: space-between; }}
  .q-head {{
    display: flex; justify-content: space-between; align-items: center;
    padding-bottom: 8px; border-bottom: 1px solid #e2e8f0; margin-bottom: 12px;
  }}
  .q-num {{ font-size: 0.92rem; font-weight: 800; color: #0f172a; }}
  .q-serie {{ font-size: 0.76rem; color: #64748b; font-weight: 600; text-transform: uppercase; }}

  .stimulus-frame {{
    background: #fcfcfd; border: 1.5px solid #0f172a; border-radius: 4px;
    padding: 14px; margin: 0 auto 14px auto; display: flex; align-items: center;
    justify-content: center; min-height: 235px; width: 100%; max-width: 490px;
  }}

  .opts-label {{ font-size: 0.74rem; font-weight: 700; color: #475569; text-transform: uppercase; margin-bottom: 6px; }}
  .opts-grid {{
    display: grid; grid-template-columns: repeat(auto-fit, minmax(84px, 1fr));
    gap: 8px; max-width: 540px; margin: 0 auto; width: 100%;
  }}
  .opt-card {{
    border: 1.5px solid #cbd5e1; border-radius: 4px; background: #ffffff;
    padding: 6px 4px; display: flex; flex-direction: column; align-items: center;
    cursor: pointer; transition: all 0.1s; position: relative;
  }}
  .opt-card:hover {{ border-color: #475569; background: #f8fafc; }}
  .opt-card.sel {{ border-color: #2563eb; background: #eff6ff; box-shadow: 0 0 0 1px #2563eb; }}
  .opt-card.ok {{ border-color: #16a34a !important; background: #dcfce7 !important; }}
  .opt-card.bad {{ border-color: #dc2626 !important; background: #fee2e2 !important; }}
  .opt-tag {{
    font-family: ui-monospace, monospace; font-size: 0.74rem; font-weight: 800;
    color: #334155; margin-bottom: 3px;
  }}

  /* Seletor fiel do D-70 (Metade Superior 0..6 e Inferior 0..6) */
  .dom-picker {{
    max-width: 430px; margin: 0 auto; border: 1px solid #cbd5e1; border-radius: 6px;
    padding: 10px 12px; background: #f8fafc;
  }}
  .dom-row {{ display: flex; align-items: center; justify-content: space-between; gap: 6px; margin-bottom: 6px; }}
  .dom-lbl {{ font-size: 0.76rem; font-weight: 700; color: #334155; width: 112px; }}
  .dom-btn {{
    width: 34px; height: 30px; border: 1px solid #94a3b8; border-radius: 4px;
    background: #ffffff; font-family: ui-monospace, monospace; font-weight: 800;
    font-size: 0.86rem; cursor: pointer;
  }}
  .dom-btn.sel {{ background: #0f172a; color: #ffffff; border-color: #0f172a; }}

  .nav-strip {{
    display: flex; justify-content: space-between; align-items: center;
    padding-top: 12px; margin-top: 12px; border-top: 1px solid #e2e8f0;
  }}

  /* Coluna lateral de mapa de questões */
  .palette {{ padding: 12px; background: #f8fafc; display: flex; flex-direction: column; gap: 10px; }}
  .pal-title {{ font-size: 0.72rem; font-weight: 800; text-transform: uppercase; color: #475569; letter-spacing: 0.04em; }}
  .pal-grid {{ display: grid; grid-template-columns: repeat(5, 1fr); gap: 4px; }}
  .p-dot {{
    height: 28px; border: 1px solid #cbd5e1; border-radius: 3px; background: #ffffff;
    font-family: ui-monospace, monospace; font-size: 0.73rem; font-weight: 700;
    cursor: pointer; color: #334155;
  }}
  .p-dot.cur {{ border: 2px solid #0f172a; font-weight: 800; }}
  .p-dot.ans {{ background: #dbeafe; border-color: #3b82f6; color: #1e3a8a; }}
  .p-dot.ok {{ background: #dcfce7; border-color: #16a34a; color: #14532d; }}
  .p-dot.bad {{ background: #fee2e2; border-color: #dc2626; color: #7f1d1d; }}

  .explain-box {{
    display: none; margin-top: 10px; padding: 8px 10px; border-radius: 4px;
    background: #f1f5f9; border-left: 3px solid #0f172a; font-size: 0.8rem; color: #1e293b;
  }}
  .res-bar {{
    display: none; border-top: 2px solid #0f172a; background: #f1f5f9; padding: 12px 14px;
  }}
  .proto-bar {{ display: flex; gap: 6px; margin-top: 8px; }}
  .proto-in {{
    flex: 1; font-family: ui-monospace, monospace; font-size: 0.76rem;
    padding: 5px 8px; border: 1px solid #cbd5e1; border-radius: 4px; background: #fff;
  }}
</style>
</head>
<body>
<div class="ws">
  <div class="cmd-bar">
    <div style="display:flex; align-items:center; gap:10px; flex-wrap:wrap;">
      <span class="code-pill" id="uiSigla"></span>
      <span style="font-size:0.93rem; font-weight:700;" id="uiNome"></span>
    </div>
    <div style="display:flex; align-items:center; gap:8px;">
      <div class="clock" id="uiClock">00:00</div>
      <button class="btn btn-primary" id="btnBegin" onclick="startExam()">Iniciar Caderno</button>
      <button class="btn btn-danger" id="btnFinish" onclick="finishExam(false)" style="display:none;">Finalizar</button>
      <button class="btn btn-ghost" onclick="newSeed()">Novo Caderno</button>
    </div>
  </div>

  <div id="preCover" style="padding:26px 20px; text-align:center; background:#ffffff;">
    <div style="max-width:540px; margin:0 auto;">
      <div style="font-size:0.75rem; font-weight:700; text-transform:uppercase; color:#64748b; letter-spacing:0.06em;">Instruções de Aplicação</div>
      <h3 style="margin:6px 0 8px 0; font-size:1.1rem; color:#0f172a;" id="covTitle"></h3>
      <p style="font-size:0.86rem; color:#334155; line-height:1.5; margin-bottom:16px;" id="covDesc"></p>
      <button class="btn btn-primary" style="padding:9px 22px; font-size:0.88rem;" onclick="startExam()">Abrir Caderno e Iniciar Cronômetro</button>
    </div>
  </div>

  <div class="layout" id="examBody" style="display:none;">
    <div class="stage">
      <div>
        <div class="q-head">
          <span class="q-num" id="qNum">Item 1</span>
          <span class="q-serie" id="qSerie"></span>
        </div>
        <div class="stimulus-frame" id="stimFrame"></div>
        <div class="opts-label" id="optsLabel">Selecione a alternativa correta (atalhos de teclado 1–8):</div>
        <div id="optsArea"></div>
        <div class="explain-box" id="explainBox"></div>
      </div>

      <div class="nav-strip">
        <button class="btn btn-nav" onclick="goQ(curIdx - 1)">← Anterior</button>
        <span style="font-size:0.78rem; color:#64748b; font-family:ui-monospace,monospace;" id="ansCount">0 respondidas</span>
        <button class="btn btn-nav" onclick="goQ(curIdx + 1)">Próxima →</button>
      </div>
    </div>

    <div class="palette">
      <div class="pal-title">Folha de Respostas</div>
      <div class="pal-grid" id="palGrid"></div>
      <div style="font-size:0.74rem; color:#64748b; line-height:1.4; margin-top:auto;">
        Dica: resolva primeiro os itens diretos e avance sem travar mais de 45s no mesmo problema.
      </div>
    </div>
  </div>

  <div class="res-bar" id="resBar">
    <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
      <strong id="resSummary" style="font-size:0.9rem;"></strong>
      <span class="code-pill" id="resVerdict"></span>
    </div>
    <div style="font-size:0.78rem; color:#334155; margin-top:4px;">
      Clique em qualquer número na Folha de Respostas para revisar o item e ler a regra lógica comentada.
    </div>
    <div class="proto-bar">
      <input type="text" class="proto-in" id="protoOut" readonly />
      <button class="btn btn-primary" onclick="copyProto(this)">Copiar Código</button>
    </div>
  </div>
</div>

<script>
const CFG = {cfg_js};
let seedVal = CFG.seed || 20270117;
function rand() {{
  seedVal = (seedVal * 1664525 + 1013904223) % 4294967296;
  return seedVal / 4294967296;
}}
function randInt(n) {{ return Math.floor(rand() * n); }}
function shuffle(arr) {{
  const a = arr.slice();
  for (let i = a.length - 1; i > 0; i--) {{
    const j = randInt(i + 1);
    [a[i], a[j]] = [a[j], a[i]];
  }}
  return a;
}}

// Chave visual canônica de drawPrim considerando exatamente a simetria rotacional de cada forma + arranjo
function primVisualKey(shape, fillMode, count, rot, dotCorner=-1) {{
  const c = Math.max(1, Math.min(5, count));
  const r = ((rot % 360) + 360) % 360;
  let effRot = r;
  if (shape === 0) {{
    if (c === 1) effRot = 0;
    else if (c === 2) effRot = r % 180;
    else if (c === 4 || c === 5) effRot = r % 90;
  }} else if (shape === 1 || shape === 3) {{
    if (c === 1 || c === 4 || c === 5) effRot = r % 90;
    else if (c === 2) effRot = r % 180;
  }}
  const dc = dotCorner >= 0 ? (dotCorner % 4) : -1;
  return `${{shape}}|${{fillMode}}|${{c}}|${{effRot}}|${{dc}}`;
}}

// Primitivas SVG para Matrizes (G-36/G-38, Raven, WMT-2, BETA-3, MIG, R-1, TIG-NV)
function drawPrim(shape, fillMode, count, rot, dotCorner=-1, sz=68) {{
  const stroke = '#0f172a';
  const fill = fillMode === 2 ? '#0f172a' : (fillMode === 1 ? '#cbd5e1' : 'none');
  const posMap = {{
    1: [[50,50,21]],
    2: [[33,50,13],[67,50,13]],
    3: [[50,29,11],[31,66,11],[69,66,11]],
    4: [[32,32,11],[68,32,11],[32,68,11],[68,68,11]],
    5: [[29,29,9.5],[71,29,9.5],[50,50,9.5],[29,71,9.5],[71,71,9.5]]
  }};
  const pts = posMap[Math.max(1, Math.min(5, count))] || posMap[1];
  let g = '';
  for (const [cx, cy, r] of pts) {{
    if (shape === 0) g += `<circle cx="${{cx}}" cy="${{cy}}" r="${{r}}" fill="${{fill}}" stroke="${{stroke}}" stroke-width="2.8"/>`;
    else if (shape === 1) g += `<rect x="${{cx-r}}" y="${{cy-r}}" width="${{2*r}}" height="${{2*r}}" fill="${{fill}}" stroke="${{stroke}}" stroke-width="2.8"/>`;
    else if (shape === 2) g += `<polygon points="${{cx}},${{cy-r-2}} ${{cx+r+2}},${{cy+r}} ${{cx-r-2}},${{cy+r}}" fill="${{fill}}" stroke="${{stroke}}" stroke-width="2.8"/>`;
    else if (shape === 3) g += `<polygon points="${{cx}},${{cy-r-2}} ${{cx+r+2}},${{cy}} ${{cx}},${{cy+r+2}} ${{cx-r-2}},${{cy}}" fill="${{fill}}" stroke="${{stroke}}" stroke-width="2.8"/>`;
    else {{
      const hw = r * 0.36;
      const ah = r * 0.78;
      g += `<polygon points="${{cx}},${{cy-r}} ${{cx+ah}},${{cy-r*0.05}} ${{cx+hw}},${{cy-r*0.05}} ${{cx+hw}},${{cy+r}} ${{cx-hw}},${{cy+r}} ${{cx-hw}},${{cy-r*0.05}} ${{cx-ah}},${{cy-r*0.05}}" fill="${{fill}}" stroke="${{stroke}}" stroke-width="2.5" stroke-linejoin="round"/>`;
    }}
  }}
  if (rot) g = `<g transform="rotate(${{rot}} 50 50)">${{g}}</g>`;
  if (dotCorner >= 0) {{
    const dc = [[20,20],[80,20],[80,80],[20,80]][dotCorner % 4];
    g += `<circle cx="${{dc[0]}}" cy="${{dc[1]}}" r="5.5" fill="#2563eb"/>`;
  }}
  return `<svg width="${{sz}}" height="${{sz}}" viewBox="0 0 100 100">${{g}}</svg>`;
}}

function drawBoolMask(mask, sz=68) {{
  const segs = [
    '<line x1="20" y1="20" x2="80" y2="20" stroke="#0f172a" stroke-width="4" stroke-linecap="round"/>',
    '<line x1="20" y1="80" x2="80" y2="80" stroke="#0f172a" stroke-width="4" stroke-linecap="round"/>',
    '<line x1="20" y1="20" x2="20" y2="80" stroke="#0f172a" stroke-width="4" stroke-linecap="round"/>',
    '<line x1="80" y1="20" x2="80" y2="80" stroke="#0f172a" stroke-width="4" stroke-linecap="round"/>',
    '<line x1="20" y1="20" x2="80" y2="80" stroke="#0f172a" stroke-width="3.5" stroke-linecap="round"/>',
    '<line x1="80" y1="20" x2="20" y2="80" stroke="#0f172a" stroke-width="3.5" stroke-linecap="round"/>',
    '<circle cx="50" cy="50" r="15" fill="none" stroke="#0f172a" stroke-width="3.2"/>',
    '<circle cx="50" cy="50" r="5.5" fill="#0f172a"/>'
  ];
  let g = '';
  for (let b = 0; b < 8; b++) if (mask & (1 << b)) g += segs[b];
  if (!g) g = '<circle cx="50" cy="50" r="2" fill="#94a3b8"/>';
  return `<svg width="${{sz}}" height="${{sz}}" viewBox="0 0 100 100">${{g}}</svg>`;
}}

function missingSlotSvg(styleMode, sz=68) {{
  if (styleMode === 'g38') {{
    // Lacuna característica '(   )' tracejada do G-36 / G-38
    return `<svg width="${{sz}}" height="${{sz}}" viewBox="0 0 100 100">
      <path d="M28,18 C14,34 14,66 28,82" fill="none" stroke="#0f172a" stroke-width="3" stroke-dasharray="5,4"/>
      <path d="M72,18 C86,34 86,66 72,82" fill="none" stroke="#0f172a" stroke-width="3" stroke-dasharray="5,4"/>
    </svg>`;
  }}
  if (styleMode === 'raven') {{
    // Peça chanfrada estilo Raven
    return `<svg width="${{sz}}" height="${{sz}}" viewBox="0 0 100 100">
      <path d="M10,20 L80,20 L92,50 L80,80 L10,80 L20,50 Z" fill="#f1f5f9" stroke="#0f172a" stroke-width="2.5" stroke-dasharray="5,4"/>
    </svg>`;
  }}
  return `<svg width="${{sz}}" height="${{sz}}" viewBox="0 0 100 100">
    <rect x="8" y="8" width="84" height="84" rx="6" fill="#f8fafc" stroke="#2563eb" stroke-width="2.5" stroke-dasharray="6,4"/>
    <text x="50" y="59" text-anchor="middle" font-size="28" font-weight="800" fill="#2563eb">?</text>
  </svg>`;
}}

// Dominó SVG (0..6 pontos em cima e embaixo)
function drawDominoHalfPips(val, ox, oy, w, h) {{
  const cx = ox + w/2, cy = oy + h/2;
  const dx = w * 0.27, dy = h * 0.27;
  const map = {{
    0: [],
    1: [[cx, cy]],
    2: [[cx-dx, cy-dy], [cx+dx, cy+dy]],
    3: [[cx-dx, cy-dy], [cx, cy], [cx+dx, cy+dy]],
    4: [[cx-dx, cy-dy], [cx+dx, cy-dy], [cx-dx, cy+dy], [cx+dx, cy+dy]],
    5: [[cx-dx, cy-dy], [cx+dx, cy-dy], [cx, cy], [cx-dx, cy+dy], [cx+dx, cy+dy]],
    6: [[cx-dx, cy-dy], [cx+dx, cy-dy], [cx-dx, cy], [cx+dx, cy], [cx-dx, cy+dy], [cx+dx, cy+dy]]
  }};
  return (map[val] || []).map(p => `<circle cx="${{p[0]}}" cy="${{p[1]}}" r="3.1" fill="#0f172a"/>`).join('');
}}

function svgDomino(topVal, botVal, isBlank=false, userTop=null, userBot=null) {{
  const w = 42, h = 78;
  if (isBlank) {{
    const hasU = (userTop !== null || userBot !== null);
    let pips = '';
    if (userTop !== null) pips += drawDominoHalfPips(userTop, 2, 2, 38, 36);
    if (userBot !== null) pips += drawDominoHalfPips(userBot, 2, 40, 38, 36);
    return `<svg width="${{w}}" height="${{h}}" viewBox="0 0 42 78">
      <rect x="2" y="2" width="38" height="74" rx="5" fill="${{hasU ? '#eff6ff' : '#f8fafc'}}" stroke="#2563eb" stroke-width="2.2" stroke-dasharray="5,3"/>
      <line x1="5" y1="39" x2="37" y2="39" stroke="#2563eb" stroke-width="1.8" stroke-dasharray="4,3"/>
      ${{pips}}
    </svg>`;
  }}
  return `<svg width="${{w}}" height="${{h}}" viewBox="0 0 42 78">
    <rect x="2" y="2" width="38" height="74" rx="5" fill="#ffffff" stroke="#0f172a" stroke-width="2.2"/>
    <line x1="5" y1="39" x2="37" y2="39" stroke="#0f172a" stroke-width="2"/>
    ${{drawDominoHalfPips(topVal, 2, 2, 38, 36)}}
    ${{drawDominoHalfPips(botVal, 2, 40, 38, 36)}}
  </svg>`;
}}

// Relógio Analógico SVG (h: 0..11, mStep: 0..11 onde cada passo = 5 min)
function svgClock(h, mStep, sz=68, isMissing=false) {{
  if (isMissing) {{
    return `<svg width="${{sz}}" height="${{sz}}" viewBox="0 0 100 100">
      <circle cx="50" cy="50" r="42" fill="#f8fafc" stroke="#2563eb" stroke-width="2.6" stroke-dasharray="6,4"/>
      <text x="50" y="59" text-anchor="middle" font-size="28" font-weight="800" fill="#2563eb">?</text>
    </svg>`;
  }}
  let ticks = '';
  for (let k = 0; k < 12; k++) {{
    const ang = (k * 30 - 90) * Math.PI / 180;
    const r1 = (k % 3 === 0) ? 34 : 37;
    const r2 = 41;
    const w = (k % 3 === 0) ? 2.6 : 1.5;
    ticks += `<line x1="${{50 + r1*Math.cos(ang)}}" y1="${{50 + r1*Math.sin(ang)}}" x2="${{50 + r2*Math.cos(ang)}}" y2="${{50 + r2*Math.sin(ang)}}" stroke="#475569" stroke-width="${{w}}"/>`;
  }}
  const angH = (((h % 12) + 12) % 12 * 30 - 90) * Math.PI / 180;
  const angM = (((mStep % 12) + 12) % 12 * 30 - 90) * Math.PI / 180;
  const hx = 50 + 21 * Math.cos(angH), hy = 50 + 21 * Math.sin(angH);
  const mx = 50 + 33 * Math.cos(angM), my = 50 + 33 * Math.sin(angM);
  return `<svg width="${{sz}}" height="${{sz}}" viewBox="0 0 100 100">
    <circle cx="50" cy="50" r="42" fill="#ffffff" stroke="#0f172a" stroke-width="2.6"/>
    ${{ticks}}
    <line x1="50" y1="50" x2="${{mx}}" y2="${{my}}" stroke="#2563eb" stroke-width="2.4" stroke-linecap="round"/>
    <line x1="50" y1="50" x2="${{hx}}" y2="${{hy}}" stroke="#0f172a" stroke-width="4.2" stroke-linecap="round"/>
    <circle cx="50" cy="50" r="3.4" fill="#0f172a"/>
  </svg>`;
}}

function genQuestions() {{
  const qs = [];
  const sub = CFG.subtipo;
  const N = CFG.qtd;

  if (sub === 'd70') {{
    for (let i = 0; i < N; i++) {{
      const tier = i / Math.max(1, N);
      let stones = []; // array of [t, b]
      let layout = 'grid3x2';
      let ans = [0, 0];
      let exp = '';

      if (tier < 0.34) {{
        // Série 1: Progressão constante mod 7 em sequência de 6 pedras
        layout = 'seq6';
        const t0 = randInt(7), b0 = randInt(7);
        const dt = 1 + randInt(3), db = (7 - (1 + randInt(2))) % 7;
        for (let k = 0; k < 5; k++) {{
          stones.push([(t0 + k*dt) % 7, (b0 + k*db) % 7]);
        }}
        ans = [(t0 + 5*dt) % 7, (b0 + 5*db) % 7];
        exp = `Em base 7 (0 a 6), a metade superior avança +${{dt}} por pedra e a inferior varia ${{(db > 3) ? (db - 7) : ('+' + db)}} por pedra.`;
      }} else if (tier < 0.68) {{
        // Série 2: Grade 3x3 de dominós (soma ou permutação mod 7 por linha)
        layout = 'grid3x3';
        const mode = i % 2;
        for (let r = 0; r < 3; r++) {{
          const a1 = randInt(7), b1 = randInt(7);
          const a2 = randInt(7), b2 = randInt(7);
          const a3 = mode === 0 ? ((a1 + a2) % 7) : ((a1 - a2 + 7) % 7);
          const b3 = mode === 0 ? ((b1 + b2) % 7) : ((b1 + b2) % 7);
          if (r < 2) {{
            stones.push([a1,b1], [a2,b2], [a3,b3]);
          }} else {{
            stones.push([a1,b1], [a2,b2]);
            ans = [a3, b3];
          }}
        }}
        exp = mode === 0
          ? 'Em cada linha horizontal, a 3ª pedra equivale à soma (módulo 7) da 1ª com a 2ª pedra.'
          : 'Em cada linha, o topo da 3ª pedra é (1ª − 2ª mod 7) e a base é (1ª + 2ª mod 7).';
      }} else {{
        // Série 3: Anel Radial / Estrela de 8 dominós com simetria oposta ou passo alternado
        layout = 'ring8';
        const baseT = randInt(7), baseB = randInt(7);
        const step = 1 + randInt(2);
        for (let k = 0; k < 7; k++) {{
          const t = (baseT + k * step) % 7;
          const b = (k % 2 === 0) ? t : ((baseB + k) % 7);
          stones.push([t, b]);
        }}
        const t7 = (baseT + 7 * step) % 7;
        const b7 = (baseB + 7) % 7;
        ans = [t7, b7];
        exp = `No anel radial horário, o topo soma +${{step}} (mod 7) a cada posição e nas posições ímpares a base segue progressão +1 a partir de ${{baseB}}.`;
      }}

      qs.push({{
        kind: 'd70',
        serie: tier < 0.34 ? 'Bloco I • Séries em Base 7' : (tier < 0.68 ? 'Bloco II • Matrizes de Dominós' : 'Bloco III • Anel Radial'),
        layout, stones, ans, exp,
        userTop: null, userBot: null
      }});
    }}
    return qs;
  }}

  if (sub === 'relogios_c') {{
    for (let i = 0; i < N; i++) {{
      const tier = i / Math.max(1, N);
      let clocks = [];
      let isGrid = tier >= 0.45;
      let ans = [0, 0];
      let exp = '';

      if (!isGrid) {{
        // Sequência de 5 relógios (4 visíveis + 1 oculto)
        const h0 = randInt(12), m0 = randInt(12);
        const dh = 1 + randInt(3);
        const dm = -(1 + randInt(3));
        const accel = (i % 2 === 1) ? 1 : 0;
        let ch = h0, cm = m0;
        for (let k = 0; k < 5; k++) {{
          if (k < 4) clocks.push([ch, cm]);
          else ans = [ch, cm];
          ch = (ch + dh + k * accel + 120) % 12;
          cm = (cm + dm - k * accel + 120) % 12;
        }}
        exp = accel === 0
          ? `Ponteiro curto (horas) avança +${{dh}}h por relógio; ponteiro longo (minutos) recua ${{Math.abs(dm)*5}} min por relógio.`
          : `Movimento acelerado: horas avançam +${{dh}}, +${{dh+1}}, +${{dh+2}}... enquanto minutos recuam progressivamente.`;
      }} else {{
        // Matriz 3x3 de relógios
        const dhCol = 1 + randInt(3), dmCol = 2 + randInt(3);
        const dhRow = 2 + randInt(2), dmRow = -(1 + randInt(2));
        const h0 = randInt(12), m0 = randInt(12);
        for (let r = 0; r < 3; r++) {{
          for (let c = 0; c < 3; c++) {{
            const hh = (h0 + r * dhRow + c * dhCol + 120) % 12;
            const mm = (m0 + r * dmRow + c * dmCol + 120) % 12;
            if (r === 2 && c === 2) ans = [hh, mm];
            else clocks.push([hh, mm]);
          }}
        }}
        exp = `Na matriz 3×3: a cada coluna as horas somam +${{dhCol}}h e minutos +${{dmCol*5}}min; a cada linha as horas somam +${{dhRow}}h e minutos ${{dmRow*5}}min.`;
      }}

      const opts = [ans];
      while (opts.length < 4) {{
        const cand = [(ans[0] + randInt(5) - 2 + 12) % 12, (ans[1] + randInt(5) - 2 + 12) % 12];
        if (!opts.some(o => o[0] === cand[0] && o[1] === cand[1])) opts.push(cand);
      }}
      const sh = shuffle(opts);
      const ansIdx = sh.findIndex(o => o[0] === ans[0] && o[1] === ans[1]);
      qs.push({{
        kind: 'clock',
        serie: isGrid ? 'Forma C • Matriz 3×3 de Relógios' : 'Forma C • Série Cronológica',
        isGrid, clocks, opts: sh, ansIdx, exp, userAns: null
      }});
    }}
    return qs;
  }}

  if (sub === 'tig_nv') {{
    for (let i = 0; i < N; i++) {{
      const ruleType = i % 3;
      const targetShape = randInt(5);
      const targetCount = 2 + (i % 4);
      const targetFill = i % 3;
      let triad = [];
      let correctSvg = '';
      let distractors = [];
      let exp = '';

      if (ruleType === 0) {{
        // Mesma quantidade de elementos, formas e rotações livres (com deduplicação visual rigorosa)
        for (let k = 0; k < 3; k++) triad.push(drawPrim((targetShape + k) % 5, k % 3, targetCount, k * 45));
        const cShape = (targetShape + 3) % 5;
        correctSvg = drawPrim(cShape, 2, targetCount, 90);
        const usedKeys = new Set([primVisualKey(cShape, 2, targetCount, 90)]);
        for (let d = 1; d <= 20 && distractors.length < 5; d++) {{
          const candCnt = ((targetCount + (d % 4)) % 5) + 1;
          const wrongCnt = (candCnt === targetCount) ? ((targetCount % 5) + 1) : candCnt;
          const ds = (targetShape + d) % 5, df = d % 3, dr = (d * 45) % 360;
          const vk = primVisualKey(ds, df, wrongCnt, dr);
          if (!usedKeys.has(vk)) {{ usedKeys.add(vk); distractors.push(drawPrim(ds, df, wrongCnt, dr)); }}
        }}
        exp = `Invariante da tríade: todas as figuras contêm exatamente ${{targetCount}} elementos internos, independentemente da forma ou preenchimento.`;
      }} else if (ruleType === 1) {{
        // Mesma quantidade de segmentos ativos na máscara booleana (ex: exatamente 4 traços)
        const targetBits = 3 + (i % 3); // 3, 4 ou 5 traços
        const masksWithBits = [];
        const masksOther = [];
        for (let m = 1; m < 255; m++) {{
          let b = 0; for (let k = 0; k < 8; k++) if (m & (1<<k)) b++;
          if (b === targetBits) masksWithBits.push(m);
          else if (Math.abs(b - targetBits) <= 2) masksOther.push(m);
        }}
        const pick = shuffle(masksWithBits);
        triad = [drawBoolMask(pick[0]), drawBoolMask(pick[1]), drawBoolMask(pick[2])];
        correctSvg = drawBoolMask(pick[3]);
        const wrongPick = shuffle(masksOther);
        for (let d = 0; d < 5; d++) distractors.push(drawBoolMask(wrongPick[d]));
        exp = `Invariante estrutural: as três figuras da tríade são compostas por exatamente ${{targetBits}} segmentos geométricos.`;
      }} else {{
        // Mesmo preenchimento + marcador azul no mesmo quadrante relativo
        const corner = i % 4;
        for (let k = 0; k < 3; k++) triad.push(drawPrim((k + i) % 5, targetFill, 1 + (k % 3), 0, corner));
        const cShape = (i + 3) % 5;
        correctSvg = drawPrim(cShape, targetFill, 2, 0, corner);
        const usedKeys = new Set([primVisualKey(cShape, targetFill, 2, 0, corner)]);
        for (let d = 0; d < 20 && distractors.length < 5; d++) {{
          const ds = (i + d) % 5;
          const df = (targetFill + (d % 2) + 1) % 3;
          const dc = 1 + (d % 3);
          const dk = (corner + (d % 3) + 1) % 4;
          const vk = primVisualKey(ds, df, dc, 0, dk);
          if (!usedKeys.has(vk)) {{ usedKeys.add(vk); distractors.push(drawPrim(ds, df, dc, 0, dk)); }}
        }}
        exp = 'Invariante dupla: mesmo padrão de preenchimento interno combinado à mesma posição topológica do ponto marcador.';
      }}

      const allOpts = shuffle([{{ svg: correctSvg, ok: true }}, ...distractors.map(s => ({{ svg: s, ok: false }}))]);
      qs.push({{
        kind: 'triad',
        serie: 'TIG-NV • Classificação Conceitual',
        triad,
        opts: allOpts.map(o => o.svg),
        ansIdx: allOpts.findIndex(o => o.ok),
        exp,
        userAns: null
      }});
    }}
    return qs;
  }}

  // Matrizes: G-38, G-36, Raven, WMT-2, BETA-3, MIG, R1-B, TRI-VIS (4 opcoes), TRL (6 opcoes)
  for (let i = 0; i < N; i++) {{
    const frac = i / Math.max(1, N);
    const is2x2 = (sub === 'beta3') || (sub === 'tri_visual' && frac < 0.35) || (frac < 0.25 && (sub === 'g38' || sub === 'g36' || sub === 'r1_b' || sub === 'mig'));
    const numOpts = (sub === 'tri_visual') ? 4
                  : (sub === 'beta3' || sub === 'mig') ? 5
                  : (sub === 'wmt2') ? 8
                  : (sub === 'raven' ? (frac < 0.34 ? 6 : 8) : 6);
    const slotStyle = (sub === 'g38' || sub === 'g36') ? 'g38' : (sub === 'raven' ? 'raven' : 'std');

    let cells = [];
    let correctSvg = '';
    let distractors = [];
    let serie = '';
    let exp = '';

    if (is2x2) {{
      serie = 'Série Inicial • Analogia 2×2';
      // Garante rotação 90° visualmente perceptível: usa formas assimétricas (triângulo/seta) ou cnt 2/3
      const cnt = 1 + randInt(3);
      const asymShapes = [2, 4];
      const sh1 = (cnt === 1) ? asymShapes[randInt(2)] : randInt(5);
      let sh2 = (cnt === 1) ? asymShapes[1 - asymShapes.indexOf(sh1)] : (sh1 + 1 + randInt(4)) % 5;
      const fl1 = randInt(3), fl2 = (fl1 + 1 + randInt(2)) % 3;
      cells = [
        drawPrim(sh1, fl1, cnt, 0),
        drawPrim(sh1, fl2, cnt, 90),
        drawPrim(sh2, fl1, cnt, 0)
      ];
      correctSvg = drawPrim(sh2, fl2, cnt, 90);
      const usedKeys = new Set([primVisualKey(sh2, fl2, cnt, 90)]);
      const candSpecs = [
        [sh2, fl1, cnt, 90],
        [sh1, fl2, cnt, 90],
        [sh2, fl2, cnt, 0],
        [sh2, fl2, cnt, 180],
        [sh2, fl2, cnt, 270],
        [sh2, (fl2+1)%3, cnt, 90],
        [sh2, fl2, (cnt%4)+1, 90],
        [(sh2+1)%5, fl2, cnt, 90],
        [(sh2+2)%5, fl1, cnt, 90],
        [sh1, fl1, (cnt%4)+1, 90],
        [(sh2+3)%5, (fl2+1)%3, cnt, 180],
        [sh2, fl1, (cnt%4)+1, 0]
      ];
      for (const [cs, cf, cc, cr] of candSpecs) {{
        if (distractors.length >= numOpts - 1) break;
        const vk = primVisualKey(cs, cf, cc, cr);
        if (!usedKeys.has(vk)) {{
          usedKeys.add(vk);
          distractors.push(drawPrim(cs, cf, cc, cr));
        }}
      }}
      exp = 'Analogia 2×2: da esquerda para a direita a figura gira 90° e altera o preenchimento interno, preservando forma e quantidade da linha.';
    }} else if (frac < 0.62 && sub !== 'wmt2') {{
      serie = 'Série Intermediária • Progressão & Quadrado Latino 3×3';
      const shapes = shuffle([0,1,2,3,4]).slice(0, 3);
      const fills = shuffle([0,1,2]);
      const rots = [0, 90, 180];
      for (let r = 0; r < 3; r++) {{
        for (let c = 0; c < 3; c++) {{
          const s = shapes[(r + c) % 3];
          const f = fills[(r + 2*c) % 3];
          const cnt = 1 + c;
          const rot = rots[r];
          const svg = drawPrim(s, f, cnt, rot);
          if (r === 2 && c === 2) correctSvg = svg;
          else cells.push(svg);
        }}
      }}
      const cs = shapes[(2+2)%3], cf = fills[(2+4)%3];
      const usedKeys = new Set([primVisualKey(cs, cf, 3, 180)]);
      const candSpecs = [
        [cs, (cf+1)%3, 3, 180],
        [shapes[0], cf, 3, 180],
        [shapes[2], cf, 3, 180],
        [cs, cf, 2, 180],
        [cs, cf, 3, 90],
        [cs, cf, 3, 0],
        [cs, (cf+2)%3, 3, 180],
        [cs, (cf+2)%3, 4, 180],
        [shapes[0], (cf+1)%3, 3, 90],
        [(cs+1)%5, cf, 3, 270],
        [(cs+2)%5, (cf+1)%3, 2, 0]
      ];
      for (const [ds, df, dc, dr] of candSpecs) {{
        if (distractors.length >= numOpts - 1) break;
        const vk = primVisualKey(ds, df, dc, dr);
        if (!usedKeys.has(vk)) {{
          usedKeys.add(vk);
          distractors.push(drawPrim(ds, df, dc, dr));
        }}
      }}
      exp = 'Permutação matricial: cada forma e preenchimento ocorre uma única vez por linha/coluna; quantidade cresce por coluna (1, 2, 3) e rotação por linha (0°, 90°, 180°).';
    }} else {{
      serie = 'Série Avançada • Álgebra Visual de Traços (União / XOR)';
      const opType = i % 2; // 0 = XOR, 1 = União
      let m33 = 0;
      for (let r = 0; r < 3; r++) {{
        let m1 = 1 + randInt(126);
        let m2 = 1 + randInt(126);
        if (m1 === m2) m2 = (m2 ^ 15) || 7;
        const m3 = (opType === 0) ? (m1 ^ m2) : (m1 | m2);
        if (r < 2) {{
          cells.push(drawBoolMask(m1), drawBoolMask(m2), drawBoolMask(m3));
        }} else {{
          if (m3 === 0) {{ m2 ^= 3; }}
          m33 = (opType === 0) ? (m1 ^ m2) : (m1 | m2);
          cells.push(drawBoolMask(m1), drawBoolMask(m2));
          correctSvg = drawBoolMask(m33);
        }}
      }}
      const used = new Set([m33]);
      for (let bit = 0; bit < 8 && distractors.length < 7; bit++) {{
        const cand = (m33 ^ (1 << bit)) || 3;
        if (!used.has(cand)) {{ used.add(cand); distractors.push(drawBoolMask(cand)); }}
      }}
      exp = opType === 0
        ? 'Operação XOR (diferença simétrica): sobrepondo a 1ª e a 2ª colunas, traços em comum se anulam e permanecem apenas os traços exclusivos na 3ª coluna.'
        : 'Superposição aditiva (União): a 3ª figura de cada linha reúne todos os segmentos presentes na 1ª e na 2ª figuras.';
    }}

    const pool = [{{ svg: correctSvg, ok: true }}];
    for (const d of distractors) {{
      if (pool.length >= numOpts) break;
      pool.push({{ svg: d, ok: false }});
    }}
    const sh = shuffle(pool);
    qs.push({{
      kind: 'matrix',
      is2x2,
      slotStyle,
      serie,
      cells,
      opts: sh.map(x => x.svg),
      ansIdx: sh.findIndex(x => x.ok),
      exp,
      userAns: null
    }});
  }}
  return qs;
}}

let questions = [];
let curIdx = 0;
let running = false;
let finished = false;
let timeLeft = CFG.tempoSeg;
let timerId = null;

function fmtClock(s) {{
  const m = Math.floor(Math.max(0, s) / 60);
  const sec = Math.max(0, s) % 60;
  return String(m).padStart(2, '0') + ':' + String(sec).padStart(2, '0');
}}

function initUI() {{
  document.getElementById('uiSigla').textContent = CFG.sigla;
  document.getElementById('uiNome').textContent = CFG.nome;
  document.getElementById('covTitle').textContent = `${{CFG.nome}} (${{CFG.qtd}} itens • ${{Math.round(CFG.tempoSeg/60)}} min)`;
  document.getElementById('covDesc').textContent = CFG.descricao;
  document.getElementById('uiClock').textContent = fmtClock(timeLeft);
  questions = genQuestions();
  curIdx = 0;
}}

function startExam() {{
  if (running) return;
  running = true; finished = false;
  document.getElementById('preCover').style.display = 'none';
  document.getElementById('examBody').style.display = 'grid';
  document.getElementById('btnBegin').style.display = 'none';
  document.getElementById('btnFinish').style.display = 'inline-block';
  document.getElementById('resBar').style.display = 'none';
  renderQuestion();
  renderPalette();

  timerId = setInterval(() => {{
    timeLeft--;
    const clk = document.getElementById('uiClock');
    clk.textContent = fmtClock(timeLeft);
    if (timeLeft <= 30) clk.classList.add('warn');
    if (timeLeft <= 0) finishExam(true);
  }}, 1000);
}}

function isAnswered(q) {{
  if (q.kind === 'd70') return q.userTop !== null && q.userBot !== null;
  return q.userAns !== null;
}}

function isCorrect(q) {{
  if (q.kind === 'd70') return q.userTop === q.ans[0] && q.userBot === q.ans[1];
  return q.userAns === q.ansIdx;
}}

function renderQuestion() {{
  const q = questions[curIdx];
  document.getElementById('qNum').textContent = `Problema ${{curIdx + 1}} de ${{questions.length}}`;
  document.getElementById('qSerie').textContent = q.serie;

  const frame = document.getElementById('stimFrame');
  const optsArea = document.getElementById('optsArea');
  const lbl = document.getElementById('optsLabel');

  if (q.kind === 'd70') {{
    lbl.textContent = 'Selecione a pontuação da pedra tracejada (Superior 0–6 e Inferior 0–6):';
    if (q.layout === 'seq6') {{
      let h = '<div style="display:flex; gap:10px; align-items:center; flex-wrap:wrap; justify-content:center;">';
      q.stones.forEach(s => h += svgDomino(s[0], s[1], false));
      h += svgDomino(0, 0, true, q.userTop, q.userBot);
      h += '</div>';
      frame.innerHTML = h;
    }} else if (q.layout === 'grid3x3') {{
      let h = '<div style="display:grid; grid-template-columns:repeat(3, 46px); gap:8px;">';
      q.stones.forEach(s => h += svgDomino(s[0], s[1], false));
      h += svgDomino(0, 0, true, q.userTop, q.userBot);
      h += '</div>';
      frame.innerHTML = h;
    }} else {{
      // Anel radial de 8 pedras
      let h = '<div style="display:grid; grid-template-columns:repeat(4, 48px); gap:10px; align-items:center;">';
      // 0 1 2 3 em cima, 7 6 5 4 embaixo em sentido horário
      const topRow = [q.stones[0], q.stones[1], q.stones[2], q.stones[3]];
      topRow.forEach(s => h += svgDomino(s[0], s[1], false));
      h += svgDomino(0, 0, true, q.userTop, q.userBot); // pos 7 fecha o anel à esquerda inferior
      h += svgDomino(q.stones[6][0], q.stones[6][1], false);
      h += svgDomino(q.stones[5][0], q.stones[5][1], false);
      h += svgDomino(q.stones[4][0], q.stones[4][1], false);
      h += '</div>';
      frame.innerHTML = h;
    }}

    let pk = '<div class="dom-picker">';
    pk += '<div class="dom-row"><span class="dom-lbl">Metade Superior:</span><div style="display:flex;gap:4px;">';
    for (let v = 0; v <= 6; v++) {{
      const cls = (q.userTop === v) ? 'dom-btn sel' : 'dom-btn';
      pk += `<button class="${{cls}}" onclick="pickDom('top', ${{v}})">${{v}}</button>`;
    }}
    pk += '</div></div><div class="dom-row" style="margin-bottom:0;"><span class="dom-lbl">Metade Inferior:</span><div style="display:flex;gap:4px;">';
    for (let v = 0; v <= 6; v++) {{
      const cls = (q.userBot === v) ? 'dom-btn sel' : 'dom-btn';
      pk += `<button class="${{cls}}" onclick="pickDom('bot', ${{v}})">${{v}}</button>`;
    }}
    pk += '</div></div></div>';
    optsArea.innerHTML = pk;
  }} else if (q.kind === 'clock') {{
    lbl.textContent = 'Assinale o relógio que completa a lei horária/minutária (A a D):';
    if (!q.isGrid) {{
      let h = '<div style="display:flex; gap:10px; align-items:center; flex-wrap:wrap; justify-content:center;">';
      q.clocks.forEach(c => h += svgClock(c[0], c[1], 68, false));
      h += svgClock(0, 0, 68, true);
      h += '</div>';
      frame.innerHTML = h;
    }} else {{
      let h = '<div style="display:grid; grid-template-columns:repeat(3, 68px); gap:8px;">';
      q.clocks.forEach(c => h += svgClock(c[0], c[1], 64, false));
      h += svgClock(0, 0, 64, true);
      h += '</div>';
      frame.innerHTML = h;
    }}
    const letters = ['A','B','C','D'];
    let oh = '<div class="opts-grid">';
    q.opts.forEach((c, idx) => {{
      let cls = 'opt-card';
      if (q.userAns === idx) cls += ' sel';
      if (finished) {{
        if (idx === q.ansIdx) cls += ' ok';
        else if (q.userAns === idx) cls += ' bad';
      }}
      oh += `<div class="${{cls}}" onclick="pickOpt(${{idx}})"><span class="opt-tag">${{letters[idx]}}</span>${{svgClock(c[0], c[1], 60, false)}}</div>`;
    }});
    oh += '</div>';
    optsArea.innerHTML = oh;
  }} else if (q.kind === 'triad') {{
    lbl.textContent = 'Qual alternativa pertence à mesma classe lógica da tríade acima?';
    let h = '<div style="text-align:center;"><div style="font-size:0.72rem;font-weight:700;color:#64748b;margin-bottom:6px;">TRÍADE DE REFERÊNCIA</div><div style="display:flex;gap:14px;justify-content:center;">';
    q.triad.forEach(s => h += `<div style="border:1px solid #cbd5e1;padding:6px;border-radius:4px;background:#fff;">${{s}}</div>`);
    h += '</div></div>';
    frame.innerHTML = h;
    renderStandardOpts(q);
  }} else {{
    lbl.textContent = `Escolha a peça que preenche a lacuna (1 a ${{q.opts.length}}):`;
    const cols = q.is2x2 ? 2 : 3;
    const sz = q.is2x2 ? 78 : 66;
    let h = `<div style="display:grid; grid-template-columns:repeat(${{cols}}, ${{sz+8}}px); gap:8px; align-items:center; justify-items:center;">`;
    q.cells.forEach(s => h += `<div style="border:1px solid #e2e8f0; border-radius:4px; background:#fff; padding:2px;">${{s}}</div>`);
    h += `<div>${{missingSlotSvg(q.slotStyle, sz)}}</div></div>`;
    frame.innerHTML = h;
    renderStandardOpts(q);
  }}

  const expBox = document.getElementById('explainBox');
  if (finished) {{
    expBox.style.display = 'block';
    const gabaritoTxt = (q.kind === 'd70')
      ? `Gabarito: [${{q.ans[0]}} / ${{q.ans[1]}}]`
      : `Gabarito: Alternativa ${{q.kind === 'clock' ? ['A','B','C','D'][q.ansIdx] : (q.ansIdx + 1)}}`;
    expBox.innerHTML = `<strong>${{gabaritoTxt}}</strong> — ${{q.exp}}`;
  }} else {{
    expBox.style.display = 'none';
  }}

  const respCount = questions.filter(isAnswered).length;
  document.getElementById('ansCount').textContent = `${{respCount}} / ${{questions.length}} respondidas`;
}}

function renderStandardOpts(q) {{
  let oh = '<div class="opts-grid">';
  q.opts.forEach((svgStr, idx) => {{
    let cls = 'opt-card';
    if (q.userAns === idx) cls += ' sel';
    if (finished) {{
      if (idx === q.ansIdx) cls += ' ok';
      else if (q.userAns === idx) cls += ' bad';
    }}
    oh += `<div class="${{cls}}" onclick="pickOpt(${{idx}})"><span class="opt-tag">${{idx + 1}}</span>${{svgStr}}</div>`;
  }});
  oh += '</div>';
  document.getElementById('optsArea').innerHTML = oh;
}}

function pickOpt(idx) {{
  if (!running || finished) return;
  questions[curIdx].userAns = idx;
  renderQuestion();
  renderPalette();
}}

function pickDom(half, val) {{
  if (!running || finished) return;
  if (half === 'top') questions[curIdx].userTop = val;
  else questions[curIdx].userBot = val;
  renderQuestion();
  renderPalette();
}}

function goQ(idx) {{
  if (idx < 0 || idx >= questions.length) return;
  curIdx = idx;
  renderQuestion();
  renderPalette();
}}

function renderPalette() {{
  const g = document.getElementById('palGrid');
  let h = '';
  questions.forEach((q, i) => {{
    let cls = 'p-dot';
    if (i === curIdx) cls += ' cur';
    if (finished) cls += isCorrect(q) ? ' ok' : ' bad';
    else if (isAnswered(q)) cls += ' ans';
    h += `<button class="${{cls}}" onclick="goQ(${{i}})">${{i + 1}}</button>`;
  }});
  g.innerHTML = h;
}}

document.addEventListener('keydown', (ev) => {{
  if (!running || finished) return;
  const q = questions[curIdx];
  if (ev.key === 'ArrowRight') goQ(curIdx + 1);
  else if (ev.key === 'ArrowLeft') goQ(curIdx - 1);
  else if (q.kind !== 'd70') {{
    const n = parseInt(ev.key, 10);
    if (!isNaN(n) && n >= 1 && n <= q.opts.length) pickOpt(n - 1);
  }}
}});

function finishExam(byTimeout) {{
  if (finished) return;
  clearInterval(timerId);
  running = false; finished = true;
  document.getElementById('btnFinish').style.display = 'none';

  let A = 0, E = 0, O = 0;
  questions.forEach(q => {{
    if (!isAnswered(q)) O++;
    else if (isCorrect(q)) A++;
    else E++;
  }});

  const ratio = A / Math.max(1, questions.length);
  const tab = [[0.20,5],[0.30,15],[0.40,25],[0.46,30],[0.54,45],[0.62,55],[0.70,70],[0.78,80],[0.86,90],[0.93,97]];
  let pct = 1;
  for (const [lim, p] of tab) if (ratio >= lim) pct = p;
  const apto = pct >= CFG.cortePercentil;

  document.getElementById('resBar').style.display = 'block';
  document.getElementById('resSummary').textContent =
    `${{CFG.sigla}} concluído: ${{A}} acertos de ${{questions.length}} (${{Math.round(ratio*100)}}%) | Erros: ${{E}} | Em branco: ${{O}}`;
  const vd = document.getElementById('resVerdict');
  vd.textContent = apto ? `APTO • P${{pct}}` : `ABAIXO DO CORTE • P${{pct}}`;
  vd.style.background = apto ? '#065f46' : '#991b1b';
  vd.style.color = '#ffffff';

  const proto = `PSICO|RACIOCINIO|${{CFG.subtipo.toUpperCase()}}|NOME=${{CFG.sigla}}|CAT=INTELIGENCIA GERAL|A=${{A}}|E=${{E}}|O=${{O}}|P=${{A}}|PCT=${{pct}}|QOK=1|DET=${{A}}/${{questions.length}} acertos`;
  document.getElementById('protoOut').value = proto;
  const pb = document.querySelector('.proto-bar');
  if (pb) pb.style.display = CFG.modoBateria ? 'flex' : 'none';
  try {{
    const KEY = 'pprn_psico_auto_hist_v2';
    const arr = JSON.parse(localStorage.getItem(KEY) || '[]');
    arr.push({{
      data: new Date().toLocaleString('pt-BR', {{day:'2-digit',month:'2-digit',hour:'2-digit',minute:'2-digit'}}),
      sigla: CFG.sigla, cat: 'INTELIGENCIA GERAL', P: A, pct, apto, det: `${{A}}/${{questions.length}} acertos`
    }});
    localStorage.setItem(KEY, JSON.stringify(arr.slice(-100)));
  }} catch(e) {{}}

  renderQuestion();
  renderPalette();
}}

function copyProto(btn) {{
  const el = document.getElementById('protoOut');
  el.select();
  navigator.clipboard.writeText(el.value);
  const old = btn.textContent;
  btn.textContent = 'Copiado!';
  setTimeout(() => btn.textContent = old, 1400);
}}

function newSeed() {{
  clearInterval(timerId);
  running = false; finished = false;
  seedVal = (seedVal + 7919) % 2147483647;
  timeLeft = CFG.tempoSeg;
  document.getElementById('uiClock').classList.remove('warn');
  document.getElementById('preCover').style.display = 'block';
  document.getElementById('examBody').style.display = 'none';
  document.getElementById('btnBegin').style.display = 'inline-block';
  document.getElementById('btnFinish').style.display = 'none';
  document.getElementById('resBar').style.display = 'none';
  initUI();
}}

initUI();
</script>
</body>
</html>"""

    components.html(html_app, height=650, scrolling=True)
    render_barra_sincronizacao(
        key_prefix=key_prefix,
        tipo_esperado="RACIOCINIO",
        corte_percentil=corte_percentil,
        modo_bateria=modo_bateria,
        on_registro_callback=on_registro_callback,
    )
