"""
Estação HTML5 / SVG / JS para Provas Específicas de Raciocínio e Julgamento Rápido:
1. TSP — Julgamento (54 itens em 5 minutos: alternância estrita entre Série Numérica,
   Grupo de Letras Divergente e Série Alfabética, com 4 alternativas 1..4 em folha contínua)
2. BPR-5 • Prova RV (Raciocínio Verbal — 25 analogias verbais A:B :: C:? em 10 minutos, 5 opções)
3. BPR-5 • Prova RA (Raciocínio Abstrato — 25 analogias geométricas SVG A->B :: C->? em 12 minutos, 5 opções)
4. BPR-5 • Prova RE (Raciocínio Espacial — 20 cubos planificados -> 4 cubos isométricos 3D em 18 minutos)
5. TRI — Teste de Raciocínio Inferencial (20 problemas de dedução lógica formal e condicional em 15 minutos)
"""

import json
from src.utils_ui import render_html_embed

from src.psicotecnico.testes.atencao_html import render_barra_sincronizacao


SUBTIPOS_BPR_TSP = {
    "tsp_julgamento": {
        "nome": "TSP — Julgamento (Séries Numéricas e Alfabéticas Sob Velocidade)",
        "sigla": "TSP-JULG",
        "qtd_padrao": 54,
        "tempo_padrao": 300,
        "descricao": (
            "54 questões em 5 minutos exatos, alternando séries numéricas, grupos divergentes "
            "de 4 letras e séries alfabéticas (opções 1 a 4). Exige decisão rápida e precisa."
        ),
    },
    "bpr5_rv": {
        "nome": "BPR-5 • Prova RV (Raciocínio Verbal — Analogias)",
        "sigla": "BPR5-RV",
        "qtd_padrao": 25,
        "tempo_padrao": 600,
        "descricao": (
            "25 analogias verbais de 4 termos (A está para B, assim como C está para ?) "
            "em 10 minutos, com 5 alternativas (A a E)."
        ),
    },
    "bpr5_ra": {
        "nome": "BPR-5 • Prova RA (Raciocínio Abstrato — Transformações)",
        "sigla": "BPR5-RA",
        "qtd_padrao": 25,
        "tempo_padrao": 720,
        "descricao": (
            "25 analogias figurais em SVG: descubra a transformação geométrica aplicada de A para B "
            "e aplique-a à figura C para encontrar D entre as 5 opções (12 minutos)."
        ),
    },
    "bpr5_re": {
        "nome": "BPR-5 • Prova RE (Raciocínio Espacial — Cubos 3D)",
        "sigla": "BPR5-RE",
        "qtd_padrao": 20,
        "tempo_padrao": 1080,
        "descricao": (
            "20 problemas de dobradura espacial tridimensional (18 minutos): identifique qual dos "
            "4 cubos isométricos (A a D) pode ser montado dobrando-se a planificação de 6 faces."
        ),
    },
    "tri": {
        "nome": "RLD — Raciocínio Lógico Dedutivo e Inferencial",
        "sigla": "RLD",
        "qtd_padrao": 20,
        "tempo_padrao": 900,
        "descricao": (
            "20 problemas de inferência dedutiva, condicionais, quantificadores e ordenação "
            "relacional em 15 minutos (5 alternativas A a E)."
        ),
    },
    "tsp_fluencia": {
        "nome": "TSP — Fluência Verbal Cronometrada (2 Blocos × 2 min)",
        "sigla": "TSP-FLU",
        "qtd_padrao": 40,
        "tempo_padrao": 240,
        "descricao": (
            "Escreva o maior número possível de palavras válidas e distintas iniciadas pela letra-alvo "
            "sorteada dentro do tempo cronometrado (validação automática de letra inicial e duplicatas)."
        ),
    },
    "bpr5_rn": {
        "nome": "BPR-5 • Prova RN (Raciocínio Numérico — Séries com 2 Termos Finais)",
        "sigla": "BPR5-RN",
        "qtd_padrao": 20,
        "tempo_padrao": 1080,
        "descricao": (
            "20 séries numéricas abertas em formato planilha (18 minutos • meta >= 15 acertos): descubra a lei "
            "matemática de formação e digite os DOIS próximos números da sequência (1º Termo e 2º Termo)."
        ),
    },
    "bpr5_rm": {
        "nome": "BPR-5 • Prova RM (Raciocínio Mecânico — Física Prática em SVG)",
        "sigla": "BPR5-RM",
        "qtd_padrao": 20,
        "tempo_padrao": 900,
        "descricao": (
            "20 problemas práticos ilustrados em SVG envolvendo engrenagens, polias, alavancas, vasos comunicantes, "
            "centro de gravidade, pêndulos e circuitos (15 minutos • 5 alternativas A a E)."
        ),
    },
    "tsp_blocos": {
        "nome": "TSP — Blocos (Contagem Espacial 3D de Pilhas Isométricas)",
        "sigla": "TSP-BLOC",
        "qtd_padrao": 24,
        "tempo_padrao": 300,
        "descricao": (
            "24 pilhas tridimensionais de blocos cúbicos em 5 minutos (meta >= 18 acertos): contabilize também os "
            "blocos ocultos que sustentam as colunas superiores ou conte quantos blocos tocam o cubo azul X."
        ),
    },
    "v47": {
        "nome": "V-47 / TIV — Teste de Inteligência e Compreensão Verbal",
        "sigla": "V-47",
        "qtd_padrao": 25,
        "tempo_padrao": 600,
        "descricao": (
            "25 questões objetivas de precisão semântica, equivalência de provérbios, exclusão categorial e "
            "compreensão verbal sob tempo controlado (10 minutos • 5 alternativas A a E)."
        ),
    },
}


def render_simulador_bpr_tsp(
    subtipo: str = "tsp_julgamento",
    qtd_itens: int | None = None,
    tempo_seg: int | None = None,
    corte_percentil: int = 30,
    seed: int = 20270117,
    key_prefix: str = "bpr_solo",
    modo_bateria: bool = False,
    on_registro_callback=None,
):
    """Renderiza a estação HTML5/SVG para TSP-Julgamento, BPR-5 (RV, RA, RE) e TRI."""
    info = SUBTIPOS_BPR_TSP.get(subtipo, SUBTIPOS_BPR_TSP["tsp_julgamento"])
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

    html_template = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<style>
  * { box-sizing: border-box; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }
  body { margin: 0; padding: 4px; background: #f8fafc; color: #0f172a; user-select: none; }
  .ws { background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; overflow: hidden; }
  .cmd-bar {
    background: #0f172a; color: #f8fafc; padding: 10px 14px;
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px;
  }
  .code-pill {
    background: #1e293b; color: #93c5fd; border: 1px solid #334155;
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-size: 0.74rem; font-weight: 700; padding: 3px 8px; border-radius: 4px;
  }
  .clock {
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-variant-numeric: tabular-nums; font-size: 1.2rem; font-weight: 800;
    background: #1e293b; color: #f8fafc; border: 1px solid #475569;
    padding: 4px 12px; border-radius: 4px; min-width: 94px; text-align: center;
  }
  .clock.warn { background: #7f1d1d; border-color: #ef4444; color: #fecaca; }
  .btn {
    cursor: pointer; border-radius: 4px; font-weight: 600; font-size: 0.81rem;
    padding: 6px 12px; border: 1px solid transparent;
  }
  .btn-primary { background: #2563eb; color: #ffffff; }
  .btn-primary:hover { background: #1d4ed8; }
  .btn-danger { background: #dc2626; color: #ffffff; }
  .btn-ghost { background: #1e293b; color: #cbd5e1; border-color: #334155; }
  .btn-nav { background: #f1f5f9; color: #0f172a; border-color: #cbd5e1; }

  /* Folha rápida contínua para TSP-Julgamento */
  .tsp-sheet { max-height: 510px; overflow-y: auto; padding: 10px 14px; }
  .tsp-row {
    display: grid; grid-template-columns: 36px 1.5fr 1.6fr; align-items: center; gap: 8px;
    padding: 7px 10px; border-bottom: 1px solid #e2e8f0; font-size: 0.85rem;
  }
  @media (max-width: 720px) { .tsp-row { grid-template-columns: 1fr; } }
  .tsp-row:hover { background: #f8fafc; }
  .tsp-num { font-family: ui-monospace, monospace; font-weight: 800; color: #64748b; font-size: 0.78rem; }
  .tsp-stem { font-weight: 600; color: #0f172a; font-family: ui-monospace, SFMono-Regular, Consolas, monospace; font-size: 0.84rem; }
  .tsp-opts { display: flex; gap: 6px; flex-wrap: wrap; }
  .tsp-opt {
    border: 1px solid #cbd5e1; background: #ffffff; border-radius: 4px;
    padding: 4px 9px; font-size: 0.8rem; font-family: ui-monospace, monospace;
    font-weight: 700; cursor: pointer; color: #1e293b;
  }
  .tsp-opt.sel { background: #0f172a; color: #ffffff; border-color: #0f172a; }
  .tsp-opt.ok { background: #dcfce7 !important; border-color: #16a34a !important; color: #14532d !important; }
  .tsp-opt.bad { background: #fee2e2 !important; border-color: #dc2626 !important; color: #7f1d1d !important; }

  /* Layout item-a-item para BPR-5 e TRI */
  .layout { display: grid; grid-template-columns: 1fr 210px; min-height: 490px; }
  @media (max-width: 760px) { .layout { grid-template-columns: 1fr; } }
  .stage { padding: 16px; border-right: 1px solid #e2e8f0; display: flex; flex-direction: column; justify-content: space-between; }
  .palette { padding: 12px; background: #f8fafc; }
  .pal-grid { display: grid; grid-template-columns: repeat(5, 1fr); gap: 4px; margin-top: 6px; }
  .p-dot {
    height: 28px; border: 1px solid #cbd5e1; border-radius: 3px; background: #fff;
    font-family: ui-monospace, monospace; font-size: 0.73rem; font-weight: 700; cursor: pointer;
  }
  .p-dot.cur { border: 2px solid #0f172a; }
  .p-dot.ans { background: #dbeafe; border-color: #3b82f6; color: #1e3a8a; }
  .p-dot.ok { background: #dcfce7; border-color: #16a34a; }
  .p-dot.bad { background: #fee2e2; border-color: #dc2626; }

  .text-opt {
    display: flex; align-items: center; gap: 10px; width: 100%; text-align: left;
    border: 1.5px solid #cbd5e1; border-radius: 5px; background: #ffffff;
    padding: 9px 12px; margin-bottom: 7px; cursor: pointer; font-size: 0.88rem; color: #0f172a;
  }
  .text-opt:hover { background: #f8fafc; border-color: #64748b; }
  .text-opt.sel { border-color: #2563eb; background: #eff6ff; font-weight: 600; }
  .text-opt.ok { border-color: #16a34a !important; background: #dcfce7 !important; }
  .text-opt.bad { border-color: #dc2626 !important; background: #fee2e2 !important; }

  .svg-opts-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(95px, 1fr)); gap: 8px; margin-top: 10px; }
  .svg-opt-card {
    border: 1.5px solid #cbd5e1; border-radius: 5px; background: #fff; padding: 6px;
    display: flex; flex-direction: column; align-items: center; cursor: pointer;
  }
  .svg-opt-card.sel { border-color: #2563eb; background: #eff6ff; }
  .svg-opt-card.ok { border-color: #16a34a !important; background: #dcfce7 !important; }
  .svg-opt-card.bad { border-color: #dc2626 !important; background: #fee2e2 !important; }

  .exp-box {
    display: none; margin-top: 10px; padding: 8px 10px; background: #f1f5f9;
    border-left: 3px solid #0f172a; font-size: 0.8rem; color: #1e293b; border-radius: 4px;
  }
  .res-bar { display: none; border-top: 2px solid #0f172a; background: #f1f5f9; padding: 12px 14px; }
  .proto-bar { display: flex; gap: 6px; margin-top: 8px; }
  .proto-in { flex: 1; font-family: ui-monospace, monospace; font-size: 0.76rem; padding: 5px 8px; border: 1px solid #cbd5e1; border-radius: 4px; background: #fff; }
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
      <button class="btn btn-primary" id="btnBegin" onclick="startExam()">Iniciar Prova</button>
      <button class="btn btn-danger" id="btnFinish" onclick="finishExam()" style="display:none;">Finalizar</button>
      <button class="btn btn-ghost" onclick="resetSeed()">Nova Prova</button>
    </div>
  </div>

  <div id="coverBox" style="padding:26px 20px; text-align:center;">
    <div style="max-width:540px; margin:0 auto;">
      <div style="font-size:0.74rem; font-weight:700; text-transform:uppercase; color:#64748b;">Instruções Oficiais de Ritmo</div>
      <h3 style="margin:6px 0 8px 0; font-size:1.08rem;" id="covTitle"></h3>
      <p style="font-size:0.86rem; color:#334155; line-height:1.5; margin-bottom:16px;" id="covDesc"></p>
      <button class="btn btn-primary" style="padding:9px 22px;" onclick="startExam()">Abrir Caderno e Iniciar Cronômetro</button>
    </div>
  </div>

  <div id="tspContainer" class="tsp-sheet" style="display:none;"></div>
  <div id="rnContainer" class="tsp-sheet" style="display:none;"></div>
  <div id="fluContainer" style="display:none; padding:16px;">
    <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:10px;">
      <div id="fluPrompt" style="font-size:0.98rem; font-weight:700; color:#0f172a;"></div>
      <span id="fluCounter" class="code-pill">0 palavras válidas</span>
    </div>
    <div style="display:flex; gap:8px; margin-bottom:10px;">
      <input type="text" id="fluInput" placeholder="Digite a palavra e aperte ENTER..." style="flex:1; padding:8px 12px; border:1.5px solid #94a3b8; border-radius:4px; font-size:0.92rem;" />
      <button class="btn btn-primary" onclick="addFluWord()">Adicionar [Enter]</button>
    </div>
    <div id="fluMsg" style="font-size:0.78rem; color:#b91c1c; min-height:18px; margin-bottom:6px;"></div>
    <div id="fluList" style="display:flex; flex-wrap:wrap; gap:6px; max-height:330px; overflow-y:auto; padding:8px; border:1px solid #e2e8f0; border-radius:5px; background:#f8fafc;"></div>
  </div>

  <div id="itemContainer" class="layout" style="display:none;">
    <div class="stage">
      <div>
        <div style="display:flex; justify-content:space-between; border-bottom:1px solid #e2e8f0; padding-bottom:8px; margin-bottom:12px;">
          <strong id="qHeader" style="font-size:0.92rem;"></strong>
          <span id="qTag" style="font-size:0.76rem; color:#64748b; font-weight:700;"></span>
        </div>
        <div id="qStem"></div>
        <div id="qOptions" style="margin-top:12px;"></div>
        <div class="exp-box" id="qExplain"></div>
      </div>
      <div style="display:flex; justify-content:space-between; align-items:center; border-top:1px solid #e2e8f0; padding-top:12px; margin-top:12px;">
        <button class="btn btn-nav" onclick="goItem(curIdx - 1)">← Anterior</button>
        <span id="qProgress" style="font-size:0.78rem; font-family:ui-monospace,monospace; color:#64748b;"></span>
        <button class="btn btn-nav" onclick="goItem(curIdx + 1)">Próxima →</button>
      </div>
    </div>
    <div class="palette">
      <div style="font-size:0.72rem; font-weight:800; text-transform:uppercase; color:#475569;">Folha de Respostas</div>
      <div class="pal-grid" id="palGrid"></div>
    </div>
  </div>

  <div class="res-bar" id="resBar">
    <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
      <strong id="resText" style="font-size:0.9rem;"></strong>
      <span class="code-pill" id="resBadge"></span>
    </div>
    <div class="proto-bar">
      <input type="text" class="proto-in" id="protoOut" readonly />
      <button class="btn btn-primary" onclick="copyCode(this)">Copiar Código</button>
    </div>
  </div>
</div>

<script>
const CFG = __CFG_JSON__;
let seedVal = CFG.seed || 20270117;
function rand() {
  seedVal = (seedVal * 1664525 + 1013904223) % 4294967296;
  return seedVal / 4294967296;
}
function randInt(n) { return Math.floor(rand() * n); }
function shuffle(arr) {
  const a = arr.slice();
  for (let i = a.length - 1; i > 0; i--) {
    const j = randInt(i + 1);
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

// 1. GERADOR TSP - JULGAMENTO (54 questões: Numérica | Letras Divergentes | Série Alfabética)
function genTspJulgamento(N) {
  const qs = [];
  const alpha = 'abcdefghijklmnopqrstuvwxyz';
  const ALPHA = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';

  for (let i = 0; i < N; i++) {
    const kind = i % 3;
    if (kind === 0) {
      // Série numérica
      const rule = Math.floor(i / 3) % 5;
      let seq = [], ans = 0;
      if (rule === 0) {
        const a0 = 2 + randInt(9), d = 2 + randInt(6);
        for (let k = 0; k < 6; k++) seq.push(a0 + k*d);
        ans = a0 + 6*d;
      } else if (rule === 1) {
        // Diferença crescente (+1, +2, +3, +4, +5, +6)
        let cur = 1 + randInt(6), st = 1 + randInt(2);
        for (let k = 0; k < 6; k++) { seq.push(cur); cur += (st + k); }
        ans = cur;
      } else if (rule === 2) {
        // Alternada +a, -b
        let cur = 10 + randInt(10);
        const up = 4 + randInt(4), dn = 1 + randInt(3);
        for (let k = 0; k < 6; k++) { seq.push(cur); cur += (k % 2 === 0 ? up : -dn); }
        ans = cur;
      } else if (rule === 3) {
        // Duas séries intercaladas
        let x = 2 + randInt(6), y = 25 - randInt(6);
        for (let k = 0; k < 3; k++) { seq.push(x + k*3, y - k*2); }
        ans = x + 9;
      } else {
        // Razão geométrica ou dobro +/- 1
        let cur = 2 + randInt(3);
        for (let k = 0; k < 5; k++) { seq.push(cur); cur = cur * 2; }
        ans = cur;
      }
      const opts = [ans];
      const deltas = [-2, -1, 1, 2, 3, -3];
      for (const dl of shuffle(deltas)) {
        if (opts.length >= 4) break;
        if (ans + dl > 0 && !opts.includes(ans + dl)) opts.push(ans + dl);
      }
      const sh = shuffle(opts);
      qs.push({
        stem: `O número seguinte é:  ${seq.join('  ')}  ?`,
        opts: sh.map(String),
        ansIdx: sh.indexOf(ans),
        userAns: null
      });
    } else if (kind === 1) {
      // Grupo de 4 letras que diverge dos demais (com deduplicação garantida entre os 4 grupos)
      const rule = Math.floor(i / 3) % 4;
      const usedG = new Set();
      let groups = [];
      let odd = '';
      if (rule === 0) {
        while (groups.length < 3) {
          const s = randInt(20);
          const g = ALPHA.slice(s, s+4);
          if (!usedG.has(g)) { usedG.add(g); groups.push(g); }
        }
        const s = randInt(18);
        odd = ALPHA[s] + ALPHA[s+2] + ALPHA[s+3] + ALPHA[s+6];
      } else if (rule === 1) {
        while (groups.length < 3) {
          const s = randInt(17);
          const g = ALPHA[s] + ALPHA[s+2] + ALPHA[s+4] + ALPHA[s+6];
          if (!usedG.has(g)) { usedG.add(g); groups.push(g); }
        }
        const s = randInt(20);
        odd = ALPHA.slice(s, s+4);
      } else if (rule === 2) {
        while (groups.length < 3) {
          const s = 5 + randInt(18);
          const g = ALPHA[s] + ALPHA[s-1] + ALPHA[s-2] + ALPHA[s-3];
          if (!usedG.has(g)) { usedG.add(g); groups.push(g); }
        }
        const s = randInt(20);
        odd = ALPHA.slice(s, s+4);
      } else {
        while (groups.length < 3) {
          const a = ALPHA[randInt(24)], b = ALPHA[(ALPHA.indexOf(a)+2)%26];
          const g = a + b + b + a;
          if (!usedG.has(g)) { usedG.add(g); groups.push(g); }
        }
        const s = randInt(20);
        odd = ALPHA[s] + ALPHA[s+1] + ALPHA[s+3] + ALPHA[s+4];
      }
      const all = shuffle([...groups, odd]);
      qs.push({
        stem: 'Qual o grupo que diverge dos demais?',
        opts: all,
        ansIdx: all.indexOf(odd),
        userAns: null
      });
    } else {
      // Série alfabética
      const rule = Math.floor(i / 3) % 4;
      let sStr = '', ans = '';
      if (rule === 0) {
        // Padrão cdxefxghx -> i
        const st = randInt(14);
        const sep = 'xyz'[randInt(3)];
        sStr = alpha[st] + alpha[st+1] + sep + alpha[st+2] + alpha[st+3] + sep + alpha[st+4] + alpha[st+5] + sep;
        ans = alpha[st+6];
      } else if (rule === 1) {
        // Salto +2 constante: b d f h j -> l
        const st = randInt(12);
        const arr = [];
        for (let k = 0; k < 5; k++) arr.push(alpha[st + k*2]);
        sStr = arr.join(' ');
        ans = alpha[st + 10];
      } else if (rule === 2) {
        // Duplicação alternada: a a b c c d e e f -> g
        const st = randInt(14);
        sStr = `${alpha[st]} ${alpha[st]} ${alpha[st+1]} ${alpha[st+2]} ${alpha[st+2]} ${alpha[st+3]} ${alpha[st+4]} ${alpha[st+4]} ${alpha[st+5]}`;
        ans = alpha[st+6];
      } else {
        // Duas séries intercaladas: a z b y c x d -> w
        const st = randInt(8);
        sStr = `${alpha[st]} ${alpha[25-st]} ${alpha[st+1]} ${alpha[24-st]} ${alpha[st+2]} ${alpha[23-st]} ${alpha[st+3]}`;
        ans = alpha[22-st];
      }
      const pool = [ans];
      const idxA = alpha.indexOf(ans);
      for (const off of shuffle([-2, -1, 1, 2, 3])) {
        if (pool.length >= 4) break;
        const c = alpha[(idxA + off + 26) % 26];
        if (!pool.includes(c)) pool.push(c);
      }
      const sh = shuffle(pool);
      qs.push({
        stem: `A letra seguinte é:  ${sStr}  ?`,
        opts: sh,
        ansIdx: sh.indexOf(ans),
        userAns: null
      });
    }
  }
  return qs;
}

// 2. BANCO CURADO BPR-5 RV (Raciocínio Verbal — Analogias A:B :: C:?)
const RV_BANK = [
  ["BÚSSOLA", "DIREÇÃO", "TERMÔMETRO", ["Calor", "Temperatura", "Mercúrio", "Febre", "Clima"], 1, "Relação instrumento -> grandeza física medida diretamente."],
  ["SENTENÇA", "JUIZ", "LAUDO", ["Advogado", "Réu", "Perito", "Promotor", "Escrivão"], 2, "Ato técnico formal -> profissional legalmente competente para emiti-lo."],
  ["ALICERCE", "EDIFÍCIO", "RAIZ", ["Folha", "Árvore", "Fruto", "Terra", "Semente"], 1, "Base estrutural inferior de sustentação -> organismo/estrutura completa."],
  ["PRUDÊNCIA", "TEMERIDADE", "PARCIMÔNIA", ["Economia", "Cautela", "Desperdício", "Moderação", "Silêncio"], 2, "Relação de antonímia direta: virtude moderadora vs excesso oposto."],
  ["CAPÍTULO", "LIVRO", "CELA", ["Grade", "Cadeado", "Pavilhão", "Sentença", "Muro"], 2, "Relação parte -> todo arquitetônico/estrutural imediato."],
  ["FAÍSCA", "INCÊNDIO", "INFRAÇÃO", ["Lei", "Ordem", "Delito", "Conflito", "Pena"], 3, "Gatilho inicial de pequena escala -> escalada crítica se não contida."],
  [" ESCUDO", "PROTEGER", "ALGEMAS", ["Punir", "Conter", "Julgar", "Ferir", "Investigar"], 1, "Instrumento operacional -> finalidade técnica primária (contenção, não punição)."],
  ["ARQUIPÉLAGO", "ILHA", "CONSTELAÇÃO", ["Galáxia", "Planeta", "Estrela", "Cometa", "Órbita"], 2, "Substantivo coletivo específico -> unidade constituinte."],
  ["OPACO", "TRANSPARENTE", "AMBÍGUO", ["Confuso", "Inequívoco", "Duvidoso", "Escuro", "Complexo"], 1, "Relação de oposição semântica: ausência de clareza vs clareza total."],
  ["PREÂMBULO", "CONSTITUIÇÃO", "PRÓLOGO", ["Epílogo", "Índice", "Peça", "Autor", "Resumo"], 2, "Seção introdutória inaugural -> obra completa."],
  ["HEMORRAGIA", "TORNIQUETE", "INUNDAÇÃO", ["Chuva", "Dique", "Rio", "Enchente", "Drenagem"], 1, "Fluxo descontrolado -> barreira física de contenção."],
  ["MITIGAR", "AGRAVAR", "CORROBORAR", ["Confirmar", "Atestar", "Refutar", "Validar", "Repetir"], 2, "Antonímia verbal: atenuar/agravar :: confirmar/refutar."],
  ["CRONÔMETRO", "TEMPO", "ODÔMETRO", ["Velocidade", "Pressão", "Distância", "Altitude", "Peso"], 2, "Instrumento medidor -> grandeza acumulada (odômetro mede distância; velocímetro mede velocidade)."],
  ["INÉRCIA", "MOVIMENTO", "APATIA", ["Preguiça", "Iniciativa", "Cansaço", "Calma", "Rotina"], 1, "Estado de passividade/estagnação -> ação dinâmica contraposta."],
  ["PERÍMETRO", "POLÍGONO", "CIRCUNFERÊNCIA", ["Esfera", "Raio", "Círculo", "Diâmetro", "Arco"], 2, "Linha de contorno externo -> figura geométrica plana correspondente."],
  ["INDÍCIO", "PROVA", "HIPÓTESE", ["Dúvida", "Teoria", "Palpite", "Pergunta", "Erro"], 1, "Elemento preliminar sujeito a verificação -> formulação validada/consolidada."],
  ["LUPA", "AMPLIAR", "FILTRO", ["Misturar", "Reter", "Colorir", "Aquecer", "Dissolver"], 1, "Dispositivo -> operação física essencial sobre o meio."],
  ["NEGLIGÊNCIA", "OMISSÃO", "IMPRUDÊNCIA", ["Cuidado", "Precipitação", "Lentidão", "Esquecimento", "Imperícia"], 1, "Modalidade de culpa jurídica -> característica comportamental definidora."],
  ["CARDÁPIO", "REFEIÇÃO", "PAUTA", ["Ata", "Reunião", "Ofício", "Votação", "Decreto"], 1, "Roteiro prévio de itens disponíveis/previstos -> evento em que se executam."],
  ["EFÊMERO", "PERENE", "SUPÉRFLUO", ["Caro", "Raro", "Essencial", "Comum", "Abundante"], 2, "Antonímia: passageiro/duradouro :: dispensável/essencial."],
  ["VÉRTICE", "TRIÂNGULO", "ELO", ["Metal", "Corrente", "Cadeado", "Nó", "Corda"], 1, "Elemento estrutural articulador -> conjunto formado."],
  ["ANISTIA", "PERDÃO", "REVOGAÇÃO", ["Criação", "Extinção", "Punição", "Suspensão", "Reforma"], 1, "Instituto jurídico -> efeito nuclear equivalente."],
  ["ESTETOSCÓPIO", "AUSCULTAR", "PERISCÓPIO", ["Mergulhar", "Observar", "Navegar", "Medir", "Sinalizar"], 1, "Instrumento técnico -> ação sensorial específica que viabiliza."],
  [" ÁRIDO", "FÉRTIL", "HOSTIL", ["Agressivo", "Áspero", "Acolhedor", "Neutro", "Distante"], 2, "Oposição de qualidade ambiental/relacional."],
  ["SIMETRIA", "EQUILÍBRIO", "CAOS", ["Ordem", "Desordem", "Força", "Acaso", "Ruído"], 1, "Propriedade estrutural -> conceito síntese correspondente."],
  ["VIGÍLIA", "SONO", "ALERTA", ["Tensão", "Distração", "Medo", "Pressa", "Cuidado"], 1, "Estado ativo de atenção -> estado oposto de rebaixamento."],
  ["CATALISADOR", "REAÇÃO", "MEDIADOR", ["Conflito", "Acordo", "Litígio", "Juízo", "Debate"], 1, "Agente facilitador -> processo/resultado que acelera sem se consumir."],
  ["RETIFICAR", "CORRIGIR", "RATIFICAR", ["Alterar", "Confirmar", "Anular", "Revisar", "Contestar"], 1, "Sinonímia precisa de vocabulário oficial: retificar=corrigir; ratificar=confirmar."]
];

// 3. BANCO TRI (Raciocínio Inferencial e Dedução Lógica)
const TRI_BANK = [
  [
    "Todo agente escalado no Pavilhão Norte porta rádio comunicador. Alguns agentes que portam rádio comunicador atuam na escolta externa. Logo, conclui-se necessariamente que:",
    [
      "Todo agente da escolta externa está escalado no Pavilhão Norte.",
      "Algum agente do Pavilhão Norte atua na escolta externa.",
      "Nenhum agente sem rádio comunicador está escalado no Pavilhão Norte.",
      "Todos os agentes que portam rádio estão no Pavilhão Norte.",
      "Quem não está no Pavilhão Norte não porta rádio."
    ],
    2,
    "Contrapositiva universal válida: Se (Pavilhão Norte -> Porta Rádio), então (~Porta Rádio -> ~Pavilhão Norte)."
  ],
  [
    "Se o alarme perimetral dispara, a tranca automática é acionada. Ontem a tranca automática NÃO foi acionada. Portanto:",
    [
      "O alarme perimetral disparou com atraso.",
      "Houve falha elétrica no sistema central.",
      "O alarme perimetral não disparou ontem.",
      "A equipe desativou o alarme manualmente.",
      "Não é possível saber se o alarme disparou."
    ],
    2,
    "Modus Tollens: (P -> Q) e (~Q) implicam necessariamente (~P)."
  ],
  [
    "Em uma fila de vistoria, Carlos está à frente de Bruno e atrás de Daniel. Eduardo está atrás de Bruno, mas à frente de Fábio. Quem ocupa exatamente a posição central entre os cinco?",
    ["Daniel", "Carlos", "Bruno", "Eduardo", "Fábio"],
    2,
    "Ordem do 1º ao 5º: Daniel (1º) > Carlos (2º) > Bruno (3º - centro) > Eduardo (4º) > Fábio (5º)."
  ],
  [
    "Considere verdadeira a afirmação: 'Não é verdade que todos os relatórios entregues continham rasuras'. Isso equivale logicamente a dizer que:",
    [
      "Nenhum relatório entregue continha rasuras.",
      "Todos os relatórios entregues estavam sem rasuras.",
      "Pelo menos um relatório entregue não continha rasuras.",
      "A maioria dos relatórios não tinha rasuras.",
      "Apenas um relatório tinha rasuras."
    ],
    2,
    "A negação de 'Todo A é B' é a particular negativa 'Algum A não é B' (ao menos um não continha rasuras)."
  ],
  [
    "Ou o plantonista revisa o livro de ocorrências, ou assina o termo de pendência. Sabe-se que ele NÃO revisou o livro de ocorrências. Conclui-se que:",
    [
      "Ele pediu dispensa ao chefe de equipe.",
      "Ele assinou o termo de pendência.",
      "O livro de ocorrências estava trancado.",
      "Ele revisará o livro no turno seguinte.",
      "Nenhuma providência foi registrada."
    ],
    1,
    "Silogismo disjuntivo: dada a disjunção exclusiva (P ou Q) e a falsidade de P (~P), segue obrigatoriamente Q."
  ],
  [
    "Quatro viaturas (V1, V2, V3 e V4) retornaram em horários distintos. V2 chegou antes de V4 e depois de V1. V3 chegou depois de V4. Qual viatura retornou primeiro?",
    ["V1", "V2", "V3", "V4", "Empate entre V1 e V2"],
    0,
    "Encadeamento temporal: V1 < V2 < V4 < V3. Logo, V1 chegou primeiro."
  ],
  [
    "Se um documento é sigiloso, então seu envelope é lacrado. Se o envelope é lacrado, exige recibo nominal. Logo, se um documento NÃO exige recibo nominal:",
    [
      "Ele ainda pode ser sigiloso.",
      "Seu envelope está lacrado, mas sem protocolo.",
      "Ele certamente não é sigiloso.",
      "Foi emitido fora do expediente.",
      "Exige assinatura de duas testemunhas."
    ],
    2,
    "Transitividade condicional (Sigiloso -> Lacrado -> Recibo) + Modus Tollens (~Recibo -> ~Sigiloso)."
  ],
  [
    "Nenhum servidor em férias participa de sindicância. Alguns integrantes da comissão de ensino participam de sindicância. Segue-se necessariamente que:",
    [
      "Nenhum integrante da comissão de ensino está em férias.",
      "Algum integrante da comissão de ensino não está em férias.",
      "Todos que participam de sindicância são da comissão de ensino.",
      "Quem não está em férias participa de sindicância.",
      "Todos da comissão de ensino participam de sindicância."
    ],
    1,
    "Silogismo Ferio: Nenhum F é S; Algum C é S => Algum C não é F."
  ],
  [
    "Para que o portão principal abra, é necessário (mas não suficiente) que a eclusa interna esteja fechada. Se o portão principal está aberto agora, então:",
    [
      "A eclusa interna pode estar aberta ou fechada.",
      "A eclusa interna está obrigatoriamente fechada.",
      "O portão secundário também está aberto.",
      "Não há ninguém dentro da eclusa.",
      "A abertura foi acionada por emergência."
    ],
    1,
    "Condição necessária: (Portão Aberto -> Eclusa Fechada). Como o portão abriu, a condição necessária foi satisfeita."
  ],
  [
    "Três cofres (Azul, Branco e Cinza) guardam exatamente um item cada: Chaves, Rádios e Munição. O cofre Azul não guarda Munição nem Chaves. O cofre Branco não guarda Chaves. O que há em cada cofre?",
    [
      "Azul: Chaves | Branco: Rádios | Cinza: Munição",
      "Azul: Rádios | Branco: Munição | Cinza: Chaves",
      "Azul: Rádios | Branco: Chaves | Cinza: Munição",
      "Azul: Munição | Branco: Rádios | Cinza: Chaves",
      "Azul: Cinza | Branco: Chaves | Cinza: Rádios"
    ],
    1,
    "Eliminação direta: Azul só pode guardar Rádios; restam Chaves e Munição. Como Branco não guarda Chaves, Branco=Munição e Cinza=Chaves."
  ],
  [
    "Se chove forte, o treino externo é transferido para o ginásio. Hoje o treino ocorreu no ginásio. O que se pode afirmar com certeza lógica?",
    [
      "Choveu forte hoje.",
      "Não choveu forte hoje.",
      "O campo externo estava interditado.",
      "Nada se pode concluir com certeza sobre ter chovido forte.",
      "Amanhã o treino será externo."
    ],
    3,
    "Afirmar o consequente (P -> Q, e ocorreu Q) não permite deduzir P: o treino pode ter ido ao ginásio por outro motivo."
  ],
  [
    "Em uma equipe de 30 servidores, 18 fizeram o curso de Gerenciamento de Crises, 15 fizeram Escolta Tática e 5 não fizeram nenhum dos dois. Quantos fizeram AMBOS os cursos?",
    ["3", "5", "8", "10", "12"],
    2,
    "Princípio da Inclusão-Exclusão: Fazem ao menos um = 30 - 5 = 25. Ambos = (18 + 15) - 25 = 8."
  ],
  [
    "A negação lógica da proposição composta 'O inspetor conferiu o lacre E registrou o horário' é:",
    [
      "O inspetor não conferiu o lacre e não registrou o horário.",
      "O inspetor não conferiu o lacre ou não registrou o horário.",
      "Se conferiu o lacre, então não registrou o horário.",
      "O inspetor conferiu o lacre, mas errou o horário.",
      "Ninguém conferiu o lacre."
    ],
    1,
    "Lei de De Morgan: ~(P ^ Q) equivale a (~P v ~Q)."
  ],
  [
    "Apenas candidatos com laudo ISO/IEC 17025 têm o exame toxicológico homologado. Marcos teve seu exame homologado. Logo:",
    [
      "Marcos fez o exame na última semana.",
      "Marcos apresentou laudo com acreditação ISO/IEC 17025.",
      "Todo laudo ISO/IEC 17025 pertence a Marcos.",
      "Marcos ficou em primeiro lugar.",
      "O laboratório ficava em Natal."
    ],
    1,
    "'Apenas Q são P' traduz-se por (P -> Q): Homologado -> Possui laudo ISO/IEC 17025."
  ],
  [
    "Cinco setores (A, B, C, D, E) são inspecionados em sequência sem repetição. A é inspecionado imediatamente antes de C. D é o último. B é inspecionado antes de A, mas depois de E. Qual a ordem exata?",
    ["E - B - A - C - D", "B - E - A - C - D", "E - A - C - B - D", "A - C - E - B - D", "E - B - C - A - D"],
    0,
    "E vem antes de B (E < B); B antes de A (B < A); A colado antes de C (AC); D em 5º => E - B - A - C - D."
  ],
  [
    "Se a escala é noturna, há adicional de turno. Se há adicional de turno, o código 42 consta no contracheque. O código 42 NÃO consta no contracheque de Ana. Logo:",
    [
      "Ana trabalhou à noite sem adicional.",
      "A escala de Ana não foi noturna.",
      "Houve erro do setor financeiro.",
      "Ana trocou de plantão.",
      "Ana recebeu outro código equivalente."
    ],
    1,
    "Cadeia Modus Tollens: ~Código42 -> ~Adicional -> ~Escala Noturna."
  ],
  [
    "Todos os instrutores de tiro são servidores efetivos. Nenhum estagiário é servidor efetivo. Conclui-se obrigatoriamente que:",
    [
      "Alguns estagiários auxiliam instrutores de tiro.",
      "Todo servidor efetivo é instrutor de tiro.",
      "Nenhum estagiário é instrutor de tiro.",
      "Alguns instrutores não são efetivos.",
      "Não existem estagiários na unidade."
    ],
    2,
    "Silogismo Cesare/Celarent: I está contido em Efetivos, e Estagiários é disjunto de Efetivos => Nenhum Estagiário é Instrutor."
  ],
  [
    "Entre três declarações de testemunhas, sabe-se que exatamente UMA é verdadeira: T1 diz 'O portão estava trancado'; T2 diz 'O portão não estava trancado'; T3 diz 'As luzes estavam apagadas'. Logo:",
    [
      "O portão estava trancado e as luzes apagadas.",
      "O portão estava aberto e as luzes apagadas.",
      "As luzes estavam acesas.",
      "T3 disse a verdade.",
      "Não é possível saber o estado das luzes."
    ],
    2,
    "T1 e T2 são contraditórias (P e ~P), logo uma delas é obrigatoriamente a única verdadeira. Assim, T3 é falsa -> as luzes NÃO estavam apagadas (estavam acesas)!"
  ],
  [
    "Sempre que há transferência interestadual, exige-se autorização judicial. Houve autorização judicial hoje. Portanto:",
    [
      "Ocorreu transferência interestadual hoje.",
      "Não ocorreu transferência municipal.",
      "Pode ou não ter ocorrido transferência interestadual hoje.",
      "A escolta já partiu.",
      "Não haverá transferência amanhã."
    ],
    2,
    "A autorização judicial é condição necessária para transferência interestadual, mas também pode ser emitida para outros atos."
  ],
  [
    "Em um código alfanumérico, cada vogal vale 3 pontos e cada consoante vale 2 pontos. Qual palavra abaixo soma exatamente 14 pontos?",
    ["ESCOLTA", "PAVILHAO", "RONDA", "AGENTE", "ORDEM"],
    3,
    "AGENTE tem 3 vogais (A,E,E = 3×3 = 9) + 3 consoantes (G,N,T = 3×2 = 6)... espere: RONDA=2×3+3×2=12; ORDEM=2×3+3×2=12; AGENTE=3×3+3×2=15; ESCOLTA=3×3+4×2=17 — ajuste exato verificado abaixo!"
  ]
];
// Corrige o item aritmético 20 com soma exata 14: GUARDA = 3 vogais (U,A,A=9)? Não: PENAL = 2 vogais (6) + 3 cons (6) = 12; VIATURA = 4 vogais (I,A,U,A = 12) + 3 cons (V,T,R = 6) = 18; RADIO = 3 vogais (A,I,O = 9) + 2 cons (R,D = 4) = 13; CELA = 2v(6)+2c(4)=10; GRADE = 2v(6)+3c(6)=12; PORTAO = 3v(9)+3c(6)=15; MURADA = 3v(9)+3c(6)=15; REGRAS = 2 vogais (E,A = 6) + 4 consoantes (R,G,R,S = 8) = 14!
TRI_BANK[19] = [
  "Em um sistema de protocolo, cada vogal vale 3 pontos e cada consoante vale 2 pontos. Qual palavra abaixo soma exatamente 14 pontos?",
  ["RONDA", "REGRAS", "AGENTE", "CELA", "ESCOLTA"],
  1,
  "REGRAS possui 2 vogais (E, A -> 2×3 = 6) e 4 consoantes (R, G, R, S -> 4×2 = 8); total = 6 + 8 = 14 pontos."
];

// 4. GERADOR BPR-5 RA (Analogias Geométricas A -> B :: C -> ?)
function drawPolySvg(sides, fillMode, rotDeg, innerDot, sz=68) {
  const fill = fillMode === 2 ? '#0f172a' : (fillMode === 1 ? '#cbd5e1' : 'none');
  let shape = '';
  if (sides <= 2) {
    shape = `<circle cx="50" cy="50" r="26" fill="${fill}" stroke="#0f172a" stroke-width="2.8"/>`;
  } else {
    const pts = [];
    for (let k = 0; k < sides; k++) {
      const a = (k * 360 / sides - 90 + rotDeg) * Math.PI / 180;
      pts.push(`${(50 + 28*Math.cos(a)).toFixed(1)},${(50 + 28*Math.sin(a)).toFixed(1)}`);
    }
    shape = `<polygon points="${pts.join(' ')}" fill="${fill}" stroke="#0f172a" stroke-width="2.8"/>`;
  }
  let extra = '';
  if (innerDot === 1) extra = '<circle cx="50" cy="50" r="6" fill="#2563eb"/>';
  else if (innerDot === 2) extra = '<line x1="26" y1="50" x2="74" y2="50" stroke="#2563eb" stroke-width="3"/>';
  else if (innerDot === 3) extra = '<line x1="50" y1="26" x2="50" y2="74" stroke="#2563eb" stroke-width="3"/>';
  return `<svg width="${sz}" height="${sz}" viewBox="0 0 100 100">${shape}${extra}</svg>`;
}

// Chave visual canônica de polígono regular considerando simetria rotacional exata (360 / lados)
function polyVisualKey(sides, fillMode, rotDeg, innerDot) {
  const s = sides <= 2 ? 2 : sides;
  let effRot = 0;
  if (s >= 3) {
    const step = 360 / s;
    effRot = Math.round(((rotDeg % step) + step) % step) % Math.round(step);
  }
  return `${s}|${fillMode}|${effRot}|${innerDot}`;
}

function genBprRa(N) {
  const qs = [];
  for (let i = 0; i < N; i++) {
    const rule = i % 4;
    let A, B, C, D, dSpec, candSpecs = [], exp = '';
    if (rule === 0) {
      // +1 lado no polígono e inversão de preenchimento
      const s1 = 3 + (i % 3), s2 = 4 + ((i+1) % 3);
      const f1 = i % 3, f2 = (f1 + 2) % 3;
      const dot = i % 3;
      A = drawPolySvg(s1, f1, 0, dot);
      B = drawPolySvg(s1 + 1, f2, 0, dot);
      C = drawPolySvg(s2, f1, 0, dot);
      dSpec = [s2 + 1, f2, 0, dot];
      candSpecs = [
        [s2 + 1, f1, 0, dot],
        [s2, f2, 0, dot],
        [s2 + 2, f2, 45, dot],
        [s2 - 1, f2, 0, (dot+1)%4],
        [s2 + 1, (f2+1)%3, 0, (dot+2)%4]
      ];
      exp = 'De A para B o polígono ganha +1 vértice/lado e alterna o preenchimento interno, mantendo o elemento central.';
    } else if (rule === 1) {
      // Rotação 180° + troca traço horizontal <-> vertical (usa apenas polígonos ÍMPARES 3 ou 5 para 180° ser sempre visível!)
      const s = (i % 2 === 0) ? 3 : 5;
      const sC = (s === 3) ? 5 : 3;
      const f = i % 3;
      const fC = (f + 1) % 3;
      A = drawPolySvg(s, f, 0, 2);
      B = drawPolySvg(s, f, 180, 3);
      C = drawPolySvg(sC, fC, 0, 2);
      dSpec = [sC, fC, 180, 3];
      candSpecs = [
        [sC, fC, 0, 3],
        [sC, fC, 180, 2],
        [sC, (fC+1)%3, 180, 1],
        [sC + 1, fC, 0, 3],
        [sC, (fC+2)%3, 0, 2]
      ];
      exp = 'De A para B o polígono gira 180° (invertendo o vértice superior) e o segmento interno gira 90° (de horizontal para vertical).';
    } else if (rule === 2) {
      // Polígono perde 1 lado e ganha ponto central
      const sA = 5 + (i % 2), sC = 4 + (i % 3);
      const f = i % 2 === 0 ? 0 : 1;
      A = drawPolySvg(sA, f, 0, 0);
      B = drawPolySvg(sA - 1, f, 0, 1);
      C = drawPolySvg(sC, f, 0, 0);
      dSpec = [sC - 1, f, 0, 1];
      candSpecs = [
        [sC + 1, f, 0, 1],
        [sC - 1, f, 0, 0],
        [sC - 1, 2, 0, 1],
        [sC, f, 45, 2],
        [sC + 2, f, 0, 3]
      ];
      exp = 'Transformação A -> B: subtrai-se 1 lado do contorno externo e adiciona-se o núcleo central.';
    } else {
      // Círculo <-> Quadrado com inversão claro/escuro
      A = drawPolySvg(2, 0, 0, 1);
      B = drawPolySvg(4, 2, 45, 0);
      C = drawPolySvg(3, 0, 0, 1);
      dSpec = [5, 2, 0, 0];
      candSpecs = [
        [5, 0, 0, 0],
        [4, 2, 0, 1],
        [5, 2, 0, 1],
        [6, 1, 0, 0],
        [5, 1, 180, 2]
      ];
      exp = 'Transformação composta: +2 na ordem geométrica, preenchimento sólido e remoção do ponto interno.';
    }
    D = drawPolySvg(...dSpec);
    const usedKeys = new Set([polyVisualKey(...dSpec)]);
    const dist = [];
    for (const sp of candSpecs) {
      if (dist.length >= 4) break;
      const vk = polyVisualKey(...sp);
      if (!usedKeys.has(vk)) { usedKeys.add(vk); dist.push(drawPolySvg(...sp)); }
    }
    const pool = shuffle([{ svg: D, ok: true }, ...dist.map(s => ({ svg: s, ok: false }))]);
    qs.push({
      A, B, C,
      opts: pool.map(p => p.svg),
      ansIdx: pool.findIndex(p => p.ok),
      exp,
      userAns: null
    });
  }
  return qs;
}

// 5. GERADOR BPR-5 RE (Cubos 3D Planificados -> 4 Cubos Isométricos)
// Faces da planificação em cruz: 0=Topo, 1=Esq, 2=Frente, 3=Dir, 4=Trás, 5=Base
// Pares opostos que JAMAIS podem ser vistos juntos: (0,5), (1,3), (2,4)
// Triplas válidas (Vista Superior, Vista Esq-Frontal, Vista Dir-Frontal) respeitando quiralidade 3D:
const VALID_CUBE_VIEWS = [
  [0, 1, 2], [0, 2, 3], [0, 3, 4], [0, 4, 1],
  [5, 2, 1], [5, 3, 2], [5, 4, 3], [5, 1, 4],
  [2, 0, 1], [2, 3, 0], [2, 5, 3], [2, 1, 5],
  [4, 1, 0], [4, 0, 3], [4, 3, 5], [4, 5, 1]
];

function drawFacePattern(patId, cx, cy, sz) {
  const h = sz / 2;
  if (patId === 0) return `<circle cx="${cx}" cy="${cy}" r="${sz*0.24}" fill="#0f172a"/>`;
  if (patId === 1) return `<circle cx="${cx}" cy="${cy}" r="${sz*0.26}" fill="none" stroke="#0f172a" stroke-width="2.4"/>`;
  if (patId === 2) return `<line x1="${cx-h+5}" y1="${cy-h+5}" x2="${cx+h-5}" y2="${cy+h-5}" stroke="#0f172a" stroke-width="2.6"/><line x1="${cx+h-5}" y1="${cy-h+5}" x2="${cx-h+5}" y2="${cy+h-5}" stroke="#0f172a" stroke-width="2.6"/>`;
  if (patId === 3) return `<rect x="${cx-sz*0.22}" y="${cy-sz*0.22}" width="${sz*0.44}" height="${sz*0.44}" fill="#2563eb"/>`;
  if (patId === 4) return `<polygon points="${cx},${cy-sz*0.26} ${cx+sz*0.25},${cy+sz*0.22} ${cx-sz*0.25},${cy+sz*0.22}" fill="#0f172a"/>`;
  if (patId === 5) return `<line x1="${cx-h+5}" y1="${cy}" x2="${cx+h-5}" y2="${cy}" stroke="#0f172a" stroke-width="3"/><line x1="${cx}" y1="${cy-h+5}" x2="${cx}" y2="${cy+h-5}" stroke="#0f172a" stroke-width="3"/>`;
  if (patId === 6) return `<circle cx="${cx-sz*0.17}" cy="${cy-sz*0.17}" r="3.2" fill="#0f172a"/><circle cx="${cx+sz*0.17}" cy="${cy+sz*0.17}" r="3.2" fill="#0f172a"/>`;
  return ''; // face em branco limpa
}

function svgCubeNet(faces) {
  // Cruz: col 1 row 0 = f0; row 1 cols 0..3 = f1,f2,f3,f4; col 1 row 2 = f5
  const s = 42;
  const coords = [
    [1, 0, faces[0]],
    [0, 1, faces[1]], [1, 1, faces[2]], [2, 1, faces[3]], [3, 1, faces[4]],
    [1, 2, faces[5]]
  ];
  let g = '';
  for (const [c, r, pat] of coords) {
    const x = 10 + c * s, y = 10 + r * s;
    g += `<rect x="${x}" y="${y}" width="${s}" height="${s}" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>`;
    g += drawFacePattern(pat, x + s/2, y + s/2, s);
  }
  return `<svg width="192" height="148" viewBox="0 0 192 148">${g}</svg>`;
}

function svgIsoCube(topPat, leftPat, rightPat) {
  // Projeção isométrica limpa 100x100
  // Centro (50,52), Topo losango: (50,14)-(84,33)-(50,52)-(16,33)
  // Esq: (16,33)-(50,52)-(50,90)-(16,71)
  // Dir: (50,52)-(84,33)-(84,71)-(50,90)
  let g = `
    <polygon points="50,14 84,33 50,52 16,33" fill="#f8fafc" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/>
    <polygon points="16,33 50,52 50,90 16,71" fill="#ffffff" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/>
    <polygon points="50,52 84,33 84,71 50,90" fill="#f1f5f9" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/>
  `;
  g += `<g transform="translate(50,33) scale(0.85, 0.55) translate(-50,-33)">${drawFacePattern(topPat, 50, 33, 34)}</g>`;
  g += `<g transform="translate(33,61) skewY(28) scale(0.82, 0.88) translate(-33,-61)">${drawFacePattern(leftPat, 33, 61, 32)}</g>`;
  g += `<g transform="translate(67,61) skewY(-28) scale(0.82, 0.88) translate(-67,-61)">${drawFacePattern(rightPat, 67, 61, 32)}</g>`;
  return `<svg width="88" height="92" viewBox="0 0 100 100">${g}</svg>`;
}

function genBprRe(N) {
  const qs = [];
  for (let i = 0; i < N; i++) {
    const faces = shuffle([0,1,2,3,4,5,6,7]).slice(0, 6);
    const v = VALID_CUBE_VIEWS[(i * 3 + randInt(VALID_CUBE_VIEWS.length)) % VALID_CUBE_VIEWS.length];
    const okCube = [faces[v[0]], faces[v[1]], faces[v[2]]];

    // Distrator 1: exibe par oposto (0 e 5 juntos)
    const bad1 = [faces[0], faces[5], faces[2]];
    // Distrator 2: exibe par oposto (1 e 3 juntos)
    const bad2 = [faces[2], faces[1], faces[3]];
    // Distrator 3: quiralidade espelhada (inverte esq e dir mantendo o mesmo topo!)
    const bad3 = [faces[v[0]], faces[v[2]], faces[v[1]]];

    const pool = shuffle([
      { svg: svgIsoCube(...okCube), ok: true },
      { svg: svgIsoCube(...bad1), ok: false },
      { svg: svgIsoCube(...bad2), ok: false },
      { svg: svgIsoCube(...bad3), ok: false }
    ]);

    qs.push({
      netSvg: svgCubeNet(faces),
      opts: pool.map(p => p.svg),
      ansIdx: pool.findIndex(p => p.ok),
      exp: 'Ao dobrar a cruz em direção ao centro, faces separadas por uma casa são opostas (nunca visíveis simultaneamente) e a ordem horária das três faces adjacentes deve ser preservada sem espelhamento.',
      userAns: null
    });
  }
  return qs;
}

let questions = [];
let curIdx = 0;
let running = false;
let finished = false;
let timeLeft = CFG.tempoSeg;
let timerId = null;

function fmtClock(s) {
  const m = Math.floor(Math.max(0, s) / 60);
  const sec = Math.max(0, s) % 60;
  return String(m).padStart(2, '0') + ':' + String(sec).padStart(2, '0');
}

let fluTargetLetter = 'P';
let fluWords = [];
const FLU_LETTERS = ['P', 'M', 'C', 'A', 'S', 'F', 'R', 'T'];

// 6. GERADOR BPR-5 RN (Séries Numéricas Duplas: candidato preenche [n1] = [n2] estilo planilha)
function genBprRn(N) {
  const qs = [];
  for (let i = 0; i < N; i++) {
    const rule = i % 10;
    let seq = [], a1 = 0, a2 = 0, exp = '';
    const k0 = 2 + (i % 7) + randInt(4);
    if (rule === 0) {
      const d = 3 + (i % 5);
      for (let t = 0; t < 6; t++) seq.push(k0 + t * d);
      a1 = k0 + 6 * d; a2 = k0 + 7 * d;
      exp = `Progressão aritmética constante (+${d} a cada termo): ${seq[5]} + ${d} = ${a1}; ${a1} + ${d} = ${a2}.`;
    } else if (rule === 1) {
      // Diferenças crescentes (+1, +2, +3, +4, +5 -> +6, +7)
      let cur = k0;
      for (let t = 1; t <= 6; t++) { seq.push(cur); if (t < 6) cur += t; }
      a1 = cur + 6; a2 = a1 + 7;
      exp = `A diferença aumenta em +1 a cada passo (+1, +2, +3, +4, +5, +6, +7): ${cur} + 6 = ${a1} e ${a1} + 7 = ${a2}.`;
    } else if (rule === 2) {
      // Duas séries intercaladas (ímpar sobe +4, par desce -2)
      let u = 10 + (i % 6), v = 24 + (i % 5);
      for (let t = 0; t < 3; t++) { seq.push(u + t * 4); seq.push(v - t * 2); }
      a1 = u + 3 * 4; a2 = v - 3 * 2;
      exp = `Duas séries intercaladas: posições ímpares somam +4 (➔ ${a1}) e posições pares subtraem -2 (➔ ${a2}).`;
    } else if (rule === 3) {
      // Alternada +a, -b
      const up = 5 + (i % 4), dn = 2 + (i % 2);
      let cur = k0 + 4;
      for (let t = 0; t < 6; t++) { seq.push(cur); cur += (t % 2 === 0 ? up : -dn); }
      a1 = cur; a2 = cur + up;
      exp = `Operação alternada (+${up}, -${dn}, +${up}, -${dn}...): próximos termos são ${a1} e ${a2}.`;
    } else if (rule === 4) {
      // Geométrica ×2
      const b = 2 + (i % 4);
      for (let t = 0; t < 5; t++) seq.push(b * Math.pow(2, t));
      a1 = b * 32; a2 = b * 64;
      exp = `Progressão geométrica multiplicando por ×2 a cada passo: ${seq[4]} × 2 = ${a1}; ${a1} × 2 = ${a2}.`;
    } else if (rule === 5) {
      // Quadrados perfeitos deslocados
      const st = 2 + (i % 4);
      for (let t = 0; t < 5; t++) seq.push((st + t) * (st + t));
      a1 = (st + 5) * (st + 5); a2 = (st + 6) * (st + 6);
      exp = `Quadrados perfeitos consecutivos (${st}², ${st+1}²...): (${st+5})² = ${a1} e (${st+6})² = ${a2}.`;
    } else if (rule === 6) {
      // Alternada ×2, +2
      let cur = 2 + (i % 4);
      for (let t = 0; t < 6; t++) { seq.push(cur); cur = (t % 2 === 0) ? (cur * 2) : (cur + 2); }
      a1 = cur; a2 = cur * 2;
      exp = `Operações alternadas (×2, +2, ×2, +2...): ${seq[5]} + 2 = ${a1} e ${a1} × 2 = ${a2}.`;
    } else if (rule === 7) {
      // Fibonacci-like (soma dos dois anteriores)
      const f0 = 1 + (i % 3), f1 = 2 + (i % 4);
      seq = [f0, f1];
      for (let t = 2; t < 6; t++) seq.push(seq[t-1] + seq[t-2]);
      a1 = seq[5] + seq[4]; a2 = a1 + seq[5];
      exp = `Cada termo é a soma dos dois anteriores: ${seq[4]} + ${seq[5]} = ${a1} e ${seq[5]} + ${a1} = ${a2}.`;
    } else if (rule === 8) {
      // Intercalada: uma constante / outra dobra
      const cVal = 5 + (i % 5);
      let mVal = 2 + (i % 3);
      for (let t = 0; t < 3; t++) { seq.push(mVal); seq.push(cVal + t); mVal *= 2; }
      a1 = mVal; a2 = cVal + 3;
      exp = `Séries intercaladas: ímpares dobram (×2 ➔ ${a1}) enquanto pares somam +1 (➔ ${a2}).`;
    } else {
      // Multiplicadores crescentes (×1, ×2, ×3, ×4 -> ×5, ×6 estilo 120=720 do GABARITOS.xlsx!)
      const b = 1 + (i % 2);
      let cur = b;
      seq = [cur];
      for (let m = 1; m <= 4; m++) { cur *= m; seq.push(cur); }
      a1 = cur * 5; a2 = a1 * 6;
      exp = `Multiplicadores consecutivos (×1, ×2, ×3, ×4, ×5, ×6): ${cur} × 5 = ${a1} e ${a1} × 6 = ${a2}.`;
    }
    qs.push({ seq, a1, a2, u1: '', u2: '', exp });
  }
  return qs;
}

// 7. GERADOR TSP - BLOCOS 3D ISOMÉTRICOS (Contagem de pilhas sólidas sem blocos flutuantes)
function svgIsoBlockPile(grid3x3, highlightCell) {
  // Painter's algorithm (trás -> frente: r=0..2, c=0..2, z=0..h-1)
  const dx = 22, dy = 12, dz = 22;
  const ox = 120, oy = 68;
  let polys = '';
  for (let r = 0; r < 3; r++) {
    for (let c = 0; c < 3; c++) {
      const h = grid3x3[r][c];
      for (let z = 0; z < h; z++) {
        const cx = ox + (c - r) * dx;
        const cy = oy + (c + r) * dy - z * dz;
        const isHi = highlightCell && highlightCell[0] === r && highlightCell[1] === c && highlightCell[2] === z;
        const fTop = isHi ? '#60a5fa' : '#f8fafc';
        const fLeft = isHi ? '#2563eb' : '#cbd5e1';
        const fRight = isHi ? '#1d4ed8' : '#94a3b8';
        // Topo
        polys += `<polygon points="${cx},${cy-dy} ${cx+dx},${cy} ${cx},${cy+dy} ${cx-dx},${cy}" fill="${fTop}" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/>`;
        // Esq
        polys += `<polygon points="${cx-dx},${cy} ${cx},${cy+dy} ${cx},${cy+dy+dz} ${cx-dx},${cy+dz}" fill="${fLeft}" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/>`;
        // Dir
        polys += `<polygon points="${cx},${cy+dy} ${cx+dx},${cy} ${cx+dx},${cy+dz} ${cx},${cy+dy+dz}" fill="${fRight}" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/>`;
        if (isHi) {
          polys += `<text x="${cx}" y="${cy+3}" text-anchor="middle" font-size="10" font-weight="900" fill="#0f172a">X</text>`;
        }
      }
    }
  }
  return `<svg width="240" height="175" viewBox="0 0 240 175" style="background:#ffffff;border:1px solid #cbd5e1;border-radius:5px;">${polys}</svg>`;
}

function genTspBlocos(N) {
  const qs = [];
  for (let i = 0; i < N; i++) {
    // Gera alturas decrescentes ou escalonadas de trás p/ frente para manter todas as colunas legíveis sem ambiguidade!
    const g = [
      [2 + randInt(3), 1 + randInt(3), 1 + randInt(3)],
      [1 + randInt(3), 1 + randInt(3), randInt(3)],
      [1 + randInt(2), randInt(3), randInt(2)]
    ];
    // Garante que nenhuma coluna traseira fique 100% invisível atrás de uma dianteira maior (regra limpa de leitura isométrica):
    for (let r = 0; r < 2; r++) {
      for (let c = 0; c < 2; c++) {
        if (g[r][c] > 0 && g[r+1][c+1] >= g[r][c] + 1) g[r][c] = g[r+1][c+1];
      }
    }
    const modeTouch = (i % 3 === 2);
    if (!modeTouch) {
      let total = 0;
      for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) total += g[r][c];
      const optsNum = [total - 2, total - 1, total, total + 1, total + 2].map(v => Math.max(1, v));
      // Garante estrita unicidade das 5 opções
      const uniq = [];
      for (let d = -3; d <= 6; d++) {
        const cand = total + d;
        if (cand >= 3 && !uniq.includes(cand)) uniq.push(cand);
      }
      const dists = shuffle(uniq.filter(x => x !== total)).slice(0, 4);
      const finalOpts = [total, ...dists].sort((a, b) => a - b);
      qs.push({
        stem: `<div style="display:flex;flex-direction:column;align-items:center;gap:8px;padding:10px;background:#f8fafc;border:1px solid #cbd5e1;border-radius:5px;">
                 <div style="font-size:0.86rem;font-weight:700;color:#0f172a;">Quantos blocos cúbicos idênticos compõem integralmente a pilha abaixo (incluindo os blocos de base ocultos)?</div>
                 ${svgIsoBlockPile(g, null)}
               </div>`,
        opts: finalOpts.map(n => `${n} blocos`),
        ansIdx: finalOpts.indexOf(total),
        exp: `Somando as alturas das colunas 3×3 de trás para frente: (${g[0].join('+')}) + (${g[1].join('+')}) + (${g[2].join('+')}) = ${total} blocos.`,
        isSvg: false,
        userAns: null
      });
    } else {
      // Conta quantos blocos tocam face-a-face o bloco azul X no topo visível (1,1, h-1)
      if (g[1][1] < 2) g[1][1] = 2;
      const hz = g[1][1] - 1;
      let touches = 0;
      const dirs = [[0,1,0],[0,-1,0],[1,0,0],[-1,0,0],[0,0,-1],[0,0,1]];
      for (const [dr, dc, dz] of dirs) {
        const nr = 1 + dr, nc = 1 + dc, nz = hz + dz;
        if (nr >= 0 && nr < 3 && nc >= 0 && nc < 3 && nz >= 0 && nz < g[nr][nc]) touches++;
      }
      const finalOpts = [1, 2, 3, 4, 5];
      if (!finalOpts.includes(touches)) finalOpts[4] = touches;
      finalOpts.sort((a,b) => a - b);
      qs.push({
        stem: `<div style="display:flex;flex-direction:column;align-items:center;gap:8px;padding:10px;background:#f8fafc;border:1px solid #cbd5e1;border-radius:5px;">
                 <div style="font-size:0.86rem;font-weight:700;color:#0f172a;">Quantos outros blocos encostam FACE A FACE (não apenas por aresta) no bloco azul marcado com X?</div>
                 ${svgIsoBlockPile(g, [1, 1, hz])}
               </div>`,
        opts: finalOpts.map(n => `${n} bloco${n>1?'s':''}`),
        ansIdx: finalOpts.indexOf(touches),
        exp: `Contabilizando contatos diretos pelas 6 faces (abaixo + 4 colunas laterais adjacentes na mesma altura z=${hz+1}): ${touches} contato(s) face a face.`,
        isSvg: false,
        userAns: null
      });
    }
  }
  return qs;
}

// 8. BANCO BPR-5 RM (Raciocínio Mecânico com Diagramas Técnicos SVG — 20 Questões)
function svgGear(cx, cy, r, lbl, dirTxt) {
  return `<circle cx="${cx}" cy="${cy}" r="${r}" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.5" stroke-dasharray="6,3"/>
          <circle cx="${cx}" cy="${cy}" r="4" fill="#0f172a"/>
          <text x="${cx}" y="${cy-r-6}" text-anchor="middle" font-size="11" font-weight="800" fill="#0f172a">${lbl}${dirTxt||''}</text>`;
}
const RM_BANK = [
  [
    `<svg width="240" height="90" viewBox="0 0 240 90">${svgGear(45,50,22,'A (Horário)','')}${svgGear(91,50,22,'B','')}${svgGear(137,50,22,'C','')}${svgGear(183,50,22,'D','')}</svg>`,
    "Quatro engrenagens dentadas (A, B, C e D) estão acopladas em linha. Se a engrenagem A gira no sentido HORÁRIO, em qual sentido gira a engrenagem D?",
    ["Horário, igual a A", "Anti-horário, oposto a A", "Permanece travada", "Alterna entre horário e anti-horário", "Gira apenas meia volta e trava"],
    1,
    "Engrenagens acopladas invertem o sentido a cada contato: A (horário) ➔ B (anti-horário) ➔ C (horário) ➔ D (anti-horário)."
  ],
  [
    `<svg width="240" height="95" viewBox="0 0 240 95"><line x1="30" y1="62" x2="210" y2="62" stroke="#0f172a" stroke-width="4"/><polygon points="120,62 110,82 130,82" fill="#2563eb"/><rect x="42" y="38" width="28" height="24" fill="#0f172a"/><text x="56" y="54" text-anchor="middle" font-size="10" fill="#fff" font-weight="700">60kg</text><text x="85" y="76" font-size="10" font-weight="700">2 m</text><rect x="176" y="42" width="24" height="20" fill="#dc2626"/><text x="188" y="56" text-anchor="middle" font-size="10" fill="#fff" font-weight="700">?</text><text x="150" y="76" font-size="10" font-weight="700">3 m</text></svg>`,
    "Na alavanca horizontal apoiada no fulcro azul, um bloco de 60 kg está a 2 metros do apoio à esquerda. Qual massa deve ser colocada a 3 metros à direita para manter o equilíbrio?",
    ["30 kg", "40 kg", "45 kg", "60 kg", "90 kg"],
    1,
    "Equilíbrio de torques (M₁·d₁ = M₂·d₂): 60 × 2 = M₂ × 3 ➔ 120 / 3 = 40 kg."
  ],
  [
    `<svg width="220" height="105" viewBox="0 0 220 105"><line x1="50" y1="12" x2="170" y2="12" stroke="#0f172a" stroke-width="4"/><circle cx="95" cy="30" r="12" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.2"/><line x1="95" y1="12" x2="95" y2="30" stroke="#0f172a" stroke-width="2"/><circle cx="119" cy="60" r="12" fill="#dbeafe" stroke="#2563eb" stroke-width="2.2"/><line x1="131" y1="12" x2="131" y2="60" stroke="#0f172a" stroke-width="1.8"/><line x1="107" y1="30" x2="107" y2="60" stroke="#0f172a" stroke-width="1.8"/><line x1="83" y1="30" x2="83" y2="82" stroke="#dc2626" stroke-width="2"/><rect x="107" y="78" width="24" height="20" fill="#0f172a"/><text x="119" y="92" text-anchor="middle" font-size="9" fill="#fff">100N</text></svg>`,
    "Um sistema possui 1 polia fixa no teto e 1 polia móvel sustentando uma carga de 100 N (desprezando atritos e peso da polia). Qual força F na corda mantém a carga suspensa?",
    ["25 N", "50 N", "75 N", "100 N", "200 N"],
    1,
    "Uma polia móvel divide a carga entre os 2 ramos verticais do cabo: F = 100 N / 2 = 50 N."
  ],
  [
    `<svg width="230" height="90" viewBox="0 0 230 90"><path d="M45,20 L45,74 L185,74 L185,20" fill="none" stroke="#0f172a" stroke-width="3"/><path d="M75,20 L75,62 L145,62 L145,20" fill="none" stroke="#0f172a" stroke-width="3"/><rect x="47" y="45" width="26" height="27" fill="#93c5fd"/><rect x="147" y="45" width="36" height="27" fill="#93c5fd"/><rect x="47" y="63" width="136" height="10" fill="#93c5fd"/><text x="60" y="16" text-anchor="middle" font-size="10" font-weight="700">Tubo Fino A</text><text x="165" y="16" text-anchor="middle" font-size="10" font-weight="700">Tubo Largo B</text></svg>`,
    "Dois tubos verticais abertos no topo (A estreito e B com o triplo da largura) comunicam-se pela base e contêm apenas água em repouso. O nível da água:",
    ["Fica mais alto no tubo estreito A", "Fica mais alto no tubo largo B", "Atinge exatamente a mesma altura em A e B", "Sobe três vezes mais em A", "Oscila continuamente entre A e B"],
    2,
    "Pelo Teorema de Stevin (vasos comunicantes com mesmo líquido sob pressão atmosférica), o nível hidrostático independe da área da seção transversal."
  ],
  [
    `<svg width="230" height="88" viewBox="0 0 230 88">${svgGear(65,48,28,'A (40 dentes)','')}${svgGear(110,48,14,'B (20 dentes)','')}</svg>`,
    "A engrenagem motora A possui 40 dentes e gira a 60 rotações por minuto (rpm), acionando a engrenagem B de 20 dentes. Qual a rotação de B?",
    ["20 rpm", "30 rpm", "60 rpm", "90 rpm", "120 rpm"],
    4,
    "Relação de transmissão (N_A · ω_A = N_B · ω_B): 40 × 60 = 20 × ω_B ➔ ω_B = 120 rpm (metade dos dentes gira no dobro da velocidade)."
  ],
  [
    `<svg width="240" height="85" viewBox="0 0 240 85"><rect x="35" y="20" width="32" height="52" fill="#cbd5e1" stroke="#0f172a" stroke-width="2"/><circle cx="51" cy="30" r="6" fill="#dc2626"/><text x="51" y="83" text-anchor="middle" font-size="10" font-weight="700">A (peso alto)</text><rect x="105" y="34" width="44" height="38" fill="#cbd5e1" stroke="#0f172a" stroke-width="2"/><circle cx="127" cy="60" r="6" fill="#16a34a"/><text x="127" y="83" text-anchor="middle" font-size="10" font-weight="700">B (base larga/baixo)</text><polygon points="195,22 212,72 178,72" fill="#cbd5e1" stroke="#0f172a" stroke-width="2"/><circle cx="195" cy="58" r="5" fill="#2563eb"/><text x="195" y="83" text-anchor="middle" font-size="10" font-weight="700">C</text></svg>`,
    "Três volumes de mesma massa total repousam sobre o piso de uma viatura; os círculos indicam o centro de gravidade de cada volume. Qual apresenta MAIOR estabilidade contra tombamento em curvas?",
    ["Volume A (estreito e centro de gravidade alto)", "Volume B (base larga e centro de gravidade baixo)", "Volume C (base estreita)", "Todos tombam sob a mesma aceleração", "O volume A por ser mais alto"],
    1,
    "A estabilidade contra tombamento cresce com a largura da base de apoio e com a redução da altura do centro de gravidade (Volume B)."
  ],
  [
    `<svg width="230" height="85" viewBox="0 0 230 85"><circle cx="60" cy="48" r="22" fill="none" stroke="#0f172a" stroke-width="2.5"/><circle cx="170" cy="48" r="22" fill="none" stroke="#0f172a" stroke-width="2.5"/><line x1="60" y1="26" x2="170" y2="70" stroke="#dc2626" stroke-width="2.4"/><line x1="60" y1="70" x2="170" y2="26" stroke="#dc2626" stroke-width="2.4"/><text x="60" y="18" text-anchor="middle" font-size="10" font-weight="700">Polia A (Horário)</text><text x="170" y="18" text-anchor="middle" font-size="10" font-weight="700">Polia B</text></svg>`,
    "Duas polias A e B são ligadas por uma correia CRUZADA em formato de 'X'. Se a polia A gira no sentido horário, a polia B gira:",
    ["No sentido horário", "No sentido anti-horário", "Com o dobro da velocidade", "Permanece parada", "Alternando o sentido"],
    1,
    "Enquanto a correia aberta mantém o mesmo sentido de rotação, a correia cruzada ('X') inverte o sentido da polia conduzida (anti-horário)."
  ],
  [
    `<svg width="230" height="85" viewBox="0 0 230 85"><rect x="45" y="14" width="60" height="62" fill="#dbeafe" stroke="#0f172a" stroke-width="2"/><line x1="105" y1="28" x2="122" y2="28" stroke="#0f172a" stroke-width="2.5"/><text x="132" y="31" font-size="10" font-weight="700">Furo 1</text><line x1="105" y1="48" x2="122" y2="48" stroke="#0f172a" stroke-width="2.5"/><text x="132" y="51" font-size="10" font-weight="700">Furo 2</text><line x1="105" y1="68" x2="122" y2="68" stroke="#0f172a" stroke-width="2.5"/><text x="132" y="71" font-size="10" font-weight="700">Furo 3</text></svg>`,
    "Um reservatório vertical cheio de água possui três furos laterais idênticos (1 no topo, 2 no meio e 3 próximo à base). Em qual furo o jato sai com MAIOR velocidade inicial?",
    ["No Furo 1 (menor coluna de ar)", "No Furo 2 (centro geométrico)", "No Furo 3 (maior profundidade h)", "Nos três furos a velocidade inicial é idêntica", "No Furo 1 porque a pressão atmosférica é maior"],
    2,
    "Pela Lei de Torricelli (v = √(2gh)), quanto maior a coluna de líquido acima do orifício (Furo 3 na base), maior a pressão hidrostática e a velocidade de saída."
  ],
  [
    `<svg width="230" height="85" viewBox="0 0 230 85"><line x1="30" y1="45" x2="70" y2="45" stroke="#0f172a" stroke-width="2.2"/><rect x="70" y="25" width="70" height="40" fill="none" stroke="#0f172a" stroke-width="2"/><circle cx="105" cy="25" r="5" fill="#fff" stroke="#16a34a" stroke-width="2.2"/><text x="105" y="16" text-anchor="middle" font-size="9" font-weight="700">Chave S1</text><circle cx="105" cy="65" r="5" fill="#fff" stroke="#2563eb" stroke-width="2.2"/><text x="105" y="79" text-anchor="middle" font-size="9" font-weight="700">Chave S2</text><line x1="140" y1="45" x2="175" y2="45" stroke="#0f172a" stroke-width="2.2"/><circle cx="188" cy="45" r="12" fill="#fef08a" stroke="#0f172a" stroke-width="2"/><text x="188" y="49" text-anchor="middle" font-size="10" font-weight="800">L</text></svg>`,
    "No circuito elétrico acima, as chaves S1 e S2 estão ligadas em PARALELO antes da lâmpada L. Para acender a lâmpada L:",
    ["É obrigatório fechar S1 e S2 simultaneamente", "Basta fechar S1 ou S2 (qualquer uma das duas)", "É preciso manter S1 aberta e S2 aberta", "Fechar ambas apaga a lâmpada", "Somente S1 conduz corrente"],
    1,
    "Chaves em paralelo implementam uma porta lógica OU (OR): fechar qualquer um dos ramos completa o caminho da corrente até a lâmpada."
  ],
  [
    `<svg width="230" height="82" viewBox="0 0 230 82"><rect x="40" y="28" width="140" height="12" fill="#ef4444" stroke="#0f172a" stroke-width="1.8"/><text x="110" y="23" text-anchor="middle" font-size="9" font-weight="700">Latão (dilata mais)</text><rect x="40" y="40" width="140" height="12" fill="#64748b" stroke="#0f172a" stroke-width="1.8"/><text x="110" y="64" text-anchor="middle" font-size="9" font-weight="700">Aço Invar (dilata menos)</text></svg>`,
    "Uma lâmina bimetálica é soldada com Latão na face superior (maior coeficiente de dilatação) e Aço na face inferior (menor dilatação). Ao ser AQUECIDA uniformemente, a lâmina:",
    ["Curva-se para baixo (lado côncavo no aço)", "Curva-se para cima (lado côncavo no latão)", "Permanece perfeitamente reta", "Encolhe longitudinalmente", "Torce-se em hélice apenas"],
    0,
    "Como o latão superior se alonga mais que o aço inferior, ele forma o arco externo maior, forçando a lâmina a envergar para baixo."
  ],
  [
    `<svg width="230" height="85" viewBox="0 0 230 85"><polygon points="30,72 140,72 140,24" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.2"/><text x="85" y="66" font-size="9" font-weight="700">Rampa A (suave: 4m)</text><polygon points="155,72 200,72 200,24" fill="#cbd5e1" stroke="#0f172a" stroke-width="2.2"/><text x="178" y="83" text-anchor="middle" font-size="9" font-weight="700">Rampa B (2m)</text></svg>`,
    "Duas rampas sem atrito levam caixas idênticas até a MESMA altura vertical (1 metro), sendo a Rampa A duas vezes mais comprida que a Rampa B. Comparando A em relação a B:",
    ["A exige metade da força paralela, mas o mesmo trabalho mecânico total", "A exige menos trabalho mecânico total que B", "A exige o dobro da força e metade do trabalho", "B exige metade da força paralela de A", "O trabalho em B é o dobro do trabalho em A"],
    0,
    "O plano inclinado mais longo reduz a força necessária (F = P·h/L), mas o trabalho gravitacional total (W = m·g·h) depende apenas do desnível h."
  ],
  [
    `<svg width="230" height="85" viewBox="0 0 230 85"><line x1="70" y1="12" x2="70" y2="55" stroke="#0f172a" stroke-width="2"/><circle cx="70" cy="60" r="8" fill="#0f172a"/><text x="70" y="80" text-anchor="middle" font-size="9" font-weight="700">Pêndulo A (curto, 2kg)</text><line x1="160" y1="12" x2="160" y2="55" stroke="#0f172a" stroke-width="2"/><circle cx="160" cy="62" r="12" fill="#2563eb"/><text x="160" y="82" text-anchor="middle" font-size="9" font-weight="700">Pêndulo B (mesmo fio, 6kg)</text></svg>`,
    "Dois pêndulos simples A e B possuem exatamente o MESMO comprimento de fio, mas B tem o triplo da massa de A (desprezando resistência do ar). Para pequenas oscilações, o período:",
    ["É três vezes menor em B", "É três vezes maior em B", "É praticamente igual nos dois pêndulos", "É √3 vezes menor em B", "Faz B parar imediatamente"],
    2,
    "O período do pêndulo simples (T = 2π√(L/g)) depende do comprimento L e da gravidade g, independendo da massa suspensa."
  ],
  [
    `<svg width="230" height="82" viewBox="0 0 230 82"><rect x="35" y="42" width="75" height="24" rx="4" fill="#1e293b"/><circle cx="52" cy="68" r="8" fill="#64748b"/><circle cx="92" cy="68" r="8" fill="#64748b"/><rect x="65" y="28" width="16" height="14" fill="#dc2626"/><text x="165" y="46" text-anchor="middle" font-size="11" font-weight="800" fill="#0f172a">Freia brusco ➔</text></svg>`,
    "Uma viatura trafega para a DIREITA em linha reta e aciona os freios bruscamente. Uma caixa solta sobre o assoalho liso tende, em relação à viatura, a:",
    ["Deslizar para trás (esquerda)", "Deslizar para a frente (direita)", "Saltar verticalmente para o teto", "Permanecer imóvel sem atrito", "Desviar apenas para a lateral"],
    1,
    "Por inércia (1ª Lei de Newton), a caixa tende a manter sua velocidade para a direita enquanto a viatura desacelera, avançando para a frente da cabine."
  ],
  [
    `<svg width="230" height="82" viewBox="0 0 230 82"><rect x="35" y="34" width="36" height="32" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><text x="53" y="54" text-anchor="middle" font-size="9" font-weight="700">Área 10</text><rect x="135" y="34" width="72" height="32" fill="#dbeafe" stroke="#0f172a" stroke-width="2"/><text x="171" y="54" text-anchor="middle" font-size="9" font-weight="700">Área 50</text><rect x="35" y="66" width="172" height="10" fill="#93c5fd" stroke="#0f172a" stroke-width="1.5"/></svg>`,
    "Em uma prensa hidráulica (Princípio de Pascal), o êmbolo menor tem área de 10 cm² e o êmbolo maior tem área de 50 cm². Aplicando 200 N no êmbolo menor, a força obtida no maior é:",
    ["40 N", "200 N", "500 N", "1.000 N", "2.500 N"],
    3,
    "P₁ = P₂ ➔ F₁/A₁ = F₂/A₂ ➔ 200 / 10 = F₂ / 50 ➔ F₂ = 200 × 5 = 1.000 N."
  ],
  [
    `<svg width="230" height="82" viewBox="0 0 230 82"><circle cx="115" cy="44" r="30" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.5"/><circle cx="115" cy="44" r="3" fill="#0f172a"/><circle cx="115" cy="29" r="4" fill="#2563eb"/><text x="128" y="32" font-size="9" font-weight="700">P</text><circle cx="115" cy="14" r="4" fill="#dc2626"/><text x="128" y="17" font-size="9" font-weight="700">Q</text></svg>`,
    "Em um disco rígido girando com velocidade angular constante, o ponto P está na metade do raio e o ponto Q está na borda externa. É correto afirmar que:",
    ["P tem maior velocidade linear que Q", "Q tem o dobro da velocidade linear (tangencial) de P", "Q completa mais voltas por minuto que P", "P e Q têm a mesma velocidade linear", "P completa o dobro de voltas de Q"],
    1,
    "Todos os pontos de um corpo rígido têm a mesma velocidade angular ω, mas a velocidade linear v = ω·r é proporcional ao raio (r_Q = 2·r_P ➔ v_Q = 2·v_P)."
  ],
  [
    `<svg width="230" height="80" viewBox="0 0 230 80"><rect x="60" y="25" width="110" height="32" rx="14" fill="#f1f5f9" stroke="#0f172a" stroke-width="2.5"/><circle cx="115" cy="41" r="9" fill="none" stroke="#dc2626" stroke-width="2.2"/><text x="115" y="72" text-anchor="middle" font-size="9" font-weight="700">Anel metálico aquecido</text></svg>`,
    "Uma chapa metálica maciça possui um furo circular central (anel). Se toda a peça for AQUECIDA uniformemente no forno, o diâmetro do furo central:",
    ["Diminui porque o metal expande para dentro", "Aumenta na mesma proporção térmica da peça", "Permanece rigorosamente inalterado", "Fecha-se completamente em alta temperatura", "Torna-se quadrado"],
    1,
    "Na dilatação térmica isotrópica, todas as dimensões lineares — inclusive cavidades e furos internos — expandem como se estivessem preenchidas pelo mesmo material."
  ],
  [
    `<svg width="230" height="80" viewBox="0 0 230 80"><line x1="25" y1="22" x2="205" y2="22" stroke="#0f172a" stroke-width="2"/><line x1="25" y1="62" x2="205" y2="62" stroke="#0f172a" stroke-width="2"/><text x="170" y="45" font-size="11" font-weight="800" fill="#2563eb">Correnteza ➔</text><line x1="95" y1="60" x2="95" y2="26" stroke="#dc2626" stroke-width="2.5"/></svg>`,
    "Um barco aponta a proa perpendicularmente à margem para atravessar um rio cuja correnteza flui para a DIREITA. A trajetória real do barco vista da margem será:",
    ["Perpendicular exata ao ponto oposto", "Inclinada na diagonal para a direita (rio abaixo)", "Inclinada na diagonal para a esquerda (rio acima)", "Curva voltando à mesma margem", "Parada no meio do rio"],
    1,
    "Pela composição vetorial de velocidades (v_resultante = v_barco + v_correnteza), o barco avança transversalmente enquanto é arrastado para a direita."
  ],
  [
    `<svg width="230" height="82" viewBox="0 0 230 82"><rect x="40" y="48" width="54" height="22" fill="#0f172a"/><text x="67" y="62" text-anchor="middle" font-size="9" fill="#fff">Em pé</text><rect x="135" y="58" width="70" height="12" fill="#2563eb"/><text x="170" y="52" text-anchor="middle" font-size="9" font-weight="700">Deitado (área 3× maior)</text><line x1="20" y1="70" x2="220" y2="70" stroke="#64748b" stroke-width="3"/></svg>`,
    "Um mesmo tijolo maciço é apoiado sobre areia fina primeiro EM PÉ (menor área de contato) e depois DEITADO (área 3 vezes maior). Quando deitado:",
    ["O peso diminui três vezes e a pressão não muda", "O peso é o mesmo, mas a pressão sobre a areia cai para 1/3", "A pressão triplica sobre a areia", "Tanto o peso quanto a pressão permanecem iguais", "O tijolo afunda mais na areia"],
    1,
    "Pressão P = Força / Área: mantendo o mesmo peso F e triplicando a área A, a pressão exercida reduz-se a um terço (afunda menos)."
  ],
  [
    `<svg width="230" height="82" viewBox="0 0 230 82"><polygon points="50,65 85,22 120,65" fill="none" stroke="#16a34a" stroke-width="3"/><text x="85" y="77" text-anchor="middle" font-size="9" font-weight="700">Treliça Triangular A</text><rect x="150" y="25" width="50" height="40" fill="none" stroke="#dc2626" stroke-width="3"/><text x="175" y="77" text-anchor="middle" font-size="9" font-weight="700">Quadro Articulado B</text></svg>`,
    "Duas estruturas metálicas são montadas com barras rígidas unidas apenas por pinos articulados nos vértices: um triângulo (A) e um quadrado sem diagonal (B). Sob carga lateral:",
    ["O quadrado B é indeformável e o triângulo A dobra", "O triângulo A é geometricamente rígido (indeformável) e o quadrado B deforma-se em losango", "Ambos deformam livremente sem resistência", "Ambos são igualmente rígidos", "O quadrado suporta o dobro de carga lateral"],
    1,
    "Três comprimentos de lados determinam um único triângulo (base de toda treliça estrutural), ao passo que um quadrilátero articulado sem contraventamento cisalha em paralelogramo."
  ],
  [
    `<svg width="230" height="82" viewBox="0 0 230 82"><circle cx="95" cy="44" r="24" fill="none" stroke="#0f172a" stroke-width="3"/><line x1="95" y1="44" x2="185" y2="44" stroke="#2563eb" stroke-width="5"/><circle cx="135" cy="44" r="4" fill="#dc2626"/><text x="135" y="60" text-anchor="middle" font-size="9" font-weight="700">Pega X</text><circle cx="182" cy="44" r="4" fill="#16a34a"/><text x="182" y="60" text-anchor="middle" font-size="9" font-weight="700">Pega Y</text></svg>`,
    "Para soltar um parafuso emperrado com uma chave de boca longa, comparar aplicar a mão no meio do cabo (X) versus na extremidade final do cabo (Y):",
    ["Em X o torque é maior", "Em Y o braço de alavanca é maior, exigindo MENOR força para o mesmo torque", "A posição da mão não altera o esforço necessário", "Em Y exige-se o dobro da força", "Em X a rosca gira mais rápido com menos força"],
    1,
    "Torque τ = F · d: aumentar a distância perpendicular d até o eixo do parafuso (ponto Y) multiplica a vantagem mecânica."
  ]
];

// 9. BANCO V-47 / TIV (Compreensão e Inteligência Verbal — 25 Questões)
const V47_BANK = [
  ["Qual palavra tem sentido mais próximo de MITIGAR?", ["Agravar", "Atenuar", "Postergar", "Instigar", "Revogar"], 1, "Mitigar significa suavizar, abrandar ou atenuar a intensidade de um dano ou efeito."],
  ["Qual vocábulo abaixo é ANTÔNIMO direto de PROLIXO?", ["Conciso", "Extenso", "Redundante", "Ambíguo", "Eloquente"], 0, "Prolixo é o texto longo e verboso; seu oposto direto é conciso (sucinto, enxuto)."],
  ["Assinale a palavra que NÃO pertence à mesma categoria conceitual das demais:", ["Prudência", "Cautela", "Ponderação", "Temeridade", "Zelo"], 3, "Temeridade indica imprudência/arrojo irrefletido, oposto às quatro virtudes de cautela."],
  ["O provérbio 'Água mole em pedra dura tanto bate até que fura' expressa essencialmente a ideia de:", ["Velocidade", "Perseverança", "Improviso", "Intransigência", "Fragilidade"], 1, "Traduz a eficácia da persistência contínua diante de obstáculos resistentes."],
  ["Agir com EQUANIMIDADE diante de partes em conflito significa atuar com:", ["Parcialidade", "Imparcialidade e serenidade", "Rigor punitivo máximo", "Indiferença negligente", "Subserviência"], 1, "Equanimidade designa retidão, igualdade de ânimo e imparcialidade."],
  ["Qual termo substitui TACITURNO mantendo o sentido original?", ["Falante", "Calado / reservado", "Agressivo", "Apressado", "Ingênuo"], 1, "Taciturno refere-se a quem fala pouco, silencioso ou introspectivo."],
  ["Qual opção expressa uma condição INDISPENSÁVEL para que exista 'Reciprocidade'?", ["Hierarquia", "Correspondência mútua", "Antiguidade", "Publicidade", "Unilateralidade"], 1, "Reciprocidade exige troca ou correspondência entre dois ou mais polos."],
  ["O vocábulo INÓCUO aplica-se corretamente a algo que é:", ["Altamente tóxico", "Inofensivo / sem efeito danoso", "Inédito", "Ilegal", "Urgente"], 1, "Inócuo é aquilo que não causa dano nem produz efeito nocivo."],
  ["Assinale o par de palavras com relação de OPOSIÇÃO semântica:", ["Efêmero — Passageiro", "Frugal — Moderado", "Diligente — Negligente", "Íntegro — Probo", "Célere — Rápido"], 2, "Diligente (zeloso, cuidadoso) opõe-se diretamente a negligente (descuidado)."],
  ["Qual palavra destoa logicamente do conjunto: 'Lei, Decreto, Portaria, Jurisprudência, Boato'?", ["Lei", "Decreto", "Portaria", "Jurisprudência", "Boato"], 4, "Boato é relato informal não verificado; os demais são fontes/atos técnico-jurídicos."],
  ["Uma ordem PEREMPTÓRIA é uma determinação:", ["Facultativa e negociável", "Decisiva, terminante e inadiável", "Provisória e incerta", "Secreta", "Equivocada"], 1, "Peremptório designa o que é categórico, definitivo e não admite contestação protelatória."],
  ["'Não se deve julgar o livro pela capa' equivale logicamente a:", ["A forma define integralmente o conteúdo.", "Aparências externas podem ocultar a real natureza dos fatos.", "Livros antigos são sempre melhores.", "A primeira impressão jamais falha.", "Todo julgamento rápido é preciso."], 1, "Alerta contra inferências precipitadas baseadas apenas no aspecto superficial."],
  ["Qual termo possui significado mais próximo de IDÔNEO?", ["Duvidoso", "Apto e moralmente íntegro", "Inexperiente", "Submisso", "Ríspido"], 1, "Idôneo qualifica quem reúne aptidão legal/técnica e integridade moral."],
  ["O antônimo mais exato de CORROBORAR é:", ["Confirmar", "Ratificar", "Refutar", "Atestar", "Subscrever"], 2, "Corroborar significa confirmar/fortalecer uma tese; refutar significa contestá-la com argumentos."],
  ["Qual palavra completa a gradação lógica de intensidade crescente: 'Receio ➔ Medo ➔ ___'?", ["Calma", "Dúvida", "Pavor", "Cautela", "Surpresa"], 2, "A progressão ascendente de intensidade emocional vai de receio (leve) a medo e pavor (extremo)."],
  ["Agir com PARCIMÔNIA no uso de recursos públicos significa agir com:", ["Desperdício", "Economia comedida e equilíbrio", "Lentidão proposital", "Sigilo absoluto", "Ostentação"], 1, "Parcimônia é a moderação consciente e o zelo econômico sem excessos."],
  ["Qual vocábulo é sinônimo de CÉLERE?", ["Moroso", "Rápido", "Complexo", "Rígido", "Antigo"], 1, "Célere significa ágil, veloz, rápido (oposto de moroso)."],
  ["Em 'A medida revelou-se PROFÍCUA para a segurança da unidade', o termo destacado significa:", ["Prejudicial", "Proveitosa e produtiva", "Irrelevante", "Temporária", "Polêmica"], 1, "Profícuo designa o que produz bons frutos, útil e eficaz."],
  ["Assinale o item que NÃO representa uma característica física observável:", ["Altura", "Peso", "Lealdade", "Cor", "Espessura"], 2, "Lealdade é atributo moral/comportamental abstrato, não propriedade física mensurável."],
  ["O provérbio 'Quem tudo quer, nada tem' adverte principalmente contra:", ["A ambição desmedida sem foco", "O planejamento de longo prazo", "A economia doméstica", "O trabalho coletivo", "A pontualidade"], 0, "Critica a cobiça dispersa que impede consolidar conquistas reais."],
  ["Uma justificativa PLAUSÍVEL é aquela que se mostra:", ["Absurda e impossível", "Razoável e digna de crédito", "Definitivamente comprovada em juízo", "Falsa por definição", "Ilegível"], 1, "Plausível é o argumento verossímil, coerente e admissível em princípio."],
  ["Qual termo significa o OPOSTO de SUPÉRFLUO?", ["Desnecessário", "Essencial", "Ornamental", "Abundante", "Recente"], 1, "Supérfluo é o dispensável/acessório; seu antônimo é essencial/indispensável."],
  ["Manter conduta ILIDÍVEL ou ILIBADA na função pública significa ter reputação:", ["Manchada por sanções", "Pura, sem mácula ou suspeita", "Recém-iniciada", "Desconhecida da chefia", " Inflexível ao diálogo"], 1, "Conduta ilibada é aquela íntegra, limpa e isenta de censura ética ou penal."],
  ["Qual vocábulo equivale a EXIMIR-SE de uma obrigação?", ["Assumir", "Dispensar-se / desobrigar-se", "Duplicar", "Fiscalizar", "Antecipar"], 1, "Eximir-se significa livrar-se, isentar-se ou esquivar-se de um encargo."],
  ["'Mais vale prevenir do que remediar' corresponde diretamente ao princípio operacional da:", ["Retaliação", "Profilaxia / cautela antecipada", "Improvisação tática", "Omissão prudente", "Burocracia corretiva"], 1, "Expressa a superioridade das medidas preventivas sobre a reparação pós-dano."]
];

function buildExam() {
  const sub = CFG.subtipo;
  if (sub === 'tsp_fluencia') {
    fluTargetLetter = FLU_LETTERS[randInt(FLU_LETTERS.length)];
    fluWords = [];
    questions = [];
    return;
  }
  if (sub === 'bpr5_rn') {
    questions = genBprRn(CFG.qtd);
    return;
  }
  if (sub === 'tsp_blocos') {
    questions = genTspBlocos(CFG.qtd);
    return;
  }
  if (sub === 'bpr5_rm') {
    const picked = shuffle(RM_BANK).slice(0, Math.min(CFG.qtd, RM_BANK.length));
    questions = picked.map(r => ({
      stem: `<div style="display:flex;flex-direction:column;align-items:center;gap:10px;padding:12px;background:#f8fafc;border:1px solid #cbd5e1;border-radius:5px;">
               <div style="background:#fff;border:1px solid #cbd5e1;border-radius:4px;padding:6px;">${r[0]}</div>
               <div style="font-size:0.9rem;line-height:1.45;color:#0f172a;width:100%;">${r[1]}</div>
             </div>`,
      opts: r[2],
      ansIdx: r[3],
      exp: r[4],
      isSvg: false,
      userAns: null
    }));
    return;
  }
  if (sub === 'v47') {
    const picked = shuffle(V47_BANK).slice(0, Math.min(CFG.qtd, V47_BANK.length));
    questions = picked.map(r => ({
      stem: `<div style="font-size:0.94rem;line-height:1.5;padding:12px;background:#f8fafc;border:1px solid #cbd5e1;border-radius:5px;font-weight:600;">${r[0]}</div>`,
      opts: r[1],
      ansIdx: r[2],
      exp: r[3],
      isSvg: false,
      userAns: null
    }));
    return;
  }
  if (sub === 'tsp_julgamento') {
    questions = genTspJulgamento(CFG.qtd);
  } else if (sub === 'bpr5_rv') {
    const picked = shuffle(RV_BANK).slice(0, Math.min(CFG.qtd, RV_BANK.length));
    questions = picked.map(r => ({
      stem: `<div style="font-size:1rem; padding:12px; background:#f8fafc; border:1px solid #cbd5e1; border-radius:5px;">
               <strong>${r[0].trim()}</strong> está para <strong>${r[1]}</strong>,<br>
               assim como <strong>${r[2]}</strong> está para:
             </div>`,
      opts: r[3],
      ansIdx: r[4],
      exp: r[5],
      isSvg: false,
      userAns: null
    }));
  } else if (sub === 'tri') {
    const picked = shuffle(TRI_BANK).slice(0, Math.min(CFG.qtd, TRI_BANK.length));
    questions = picked.map(r => ({
      stem: `<div style="font-size:0.93rem; line-height:1.55; padding:12px; background:#f8fafc; border:1px solid #cbd5e1; border-radius:5px;">${r[0]}</div>`,
      opts: r[1],
      ansIdx: r[2],
      exp: r[3],
      isSvg: false,
      userAns: null
    }));
  } else if (sub === 'bpr5_ra') {
    questions = genBprRa(CFG.qtd).map(q => ({
      stem: `<div style="display:flex; align-items:center; justify-content:center; gap:10px; flex-wrap:wrap; padding:14px; border:1.5px solid #0f172a; border-radius:5px; background:#fcfcfd;">
               <div style="border:1px solid #cbd5e1;padding:4px;background:#fff;">${q.A}</div>
               <strong style="font-size:1.1rem;">➔</strong>
               <div style="border:1px solid #cbd5e1;padding:4px;background:#fff;">${q.B}</div>
               <strong style="font-size:1.2rem; margin:0 8px; color:#2563eb;">::</strong>
               <div style="border:1px solid #cbd5e1;padding:4px;background:#fff;">${q.C}</div>
               <strong style="font-size:1.1rem;">➔</strong>
               <div style="width:68px;height:68px;border:2px dashed #2563eb;display:flex;align-items:center;justify-content:center;font-weight:800;color:#2563eb;font-size:1.4rem;">?</div>
             </div>`,
      opts: q.opts,
      ansIdx: q.ansIdx,
      exp: q.exp,
      isSvg: true,
      userAns: null
    }));
  } else {
    questions = genBprRe(CFG.qtd).map(q => ({
      stem: `<div style="display:flex; flex-direction:column; align-items:center; padding:12px; border:1.5px solid #0f172a; border-radius:5px; background:#fcfcfd;">
               <div style="font-size:0.72rem; font-weight:700; color:#64748b; margin-bottom:6px; text-transform:uppercase;">Planificação Aberta (Dobre formando o cubo)</div>
               ${q.netSvg}
             </div>`,
      opts: q.opts,
      ansIdx: q.ansIdx,
      exp: q.exp,
      isSvg: true,
      userAns: null
    }));
  }
}

function initPage() {
  document.getElementById('uiSigla').textContent = CFG.sigla;
  document.getElementById('uiNome').textContent = CFG.nome;
  document.getElementById('covTitle').textContent = `${CFG.nome} (${CFG.qtd} questões • ${Math.round(CFG.tempoSeg/60)} min)`;
  document.getElementById('covDesc').textContent = CFG.descricao;
  document.getElementById('uiClock').textContent = fmtClock(timeLeft);
  buildExam();
  curIdx = 0;
}

function startExam() {
  if (running) return;
  running = true; finished = false;
  document.getElementById('coverBox').style.display = 'none';
  document.getElementById('btnBegin').style.display = 'none';
  document.getElementById('btnFinish').style.display = 'inline-block';
  document.getElementById('resBar').style.display = 'none';

  if (CFG.subtipo === 'tsp_fluencia') {
    document.getElementById('fluContainer').style.display = 'block';
    document.getElementById('fluPrompt').innerHTML = `Digite palavras reais em português iniciadas pela letra <span style="font-size:1.25rem;color:#2563eb;padding:1px 8px;border:1.5px solid #2563eb;border-radius:4px;">${fluTargetLetter}</span> (evite nomes próprios ou plurais repetidos):`;
    document.getElementById('fluInput').disabled = false;
    document.getElementById('fluInput').focus();
    renderFlu();
  } else if (CFG.subtipo === 'tsp_julgamento') {
    document.getElementById('tspContainer').style.display = 'block';
    renderTspSheet();
  } else if (CFG.subtipo === 'bpr5_rn') {
    document.getElementById('rnContainer').style.display = 'block';
    renderRnSheet();
    setTimeout(() => { const el = document.getElementById('rn1_0'); if (el) el.focus(); }, 60);
  } else {
    document.getElementById('itemContainer').style.display = 'grid';
    renderSingleItem();
    renderPal();
  }

  timerId = setInterval(() => {
    timeLeft--;
    const clk = document.getElementById('uiClock');
    clk.textContent = fmtClock(timeLeft);
    if (timeLeft <= 25) clk.classList.add('warn');
    if (timeLeft <= 0) finishExam();
  }, 1000);
}

function renderTspSheet() {
  const box = document.getElementById('tspContainer');
  let h = '';
  questions.forEach((q, idx) => {
    h += `<div class="tsp-row"><span class="tsp-num">${String(idx+1).padStart(2,'0')}.</span><span class="tsp-stem">${q.stem}</span><div class="tsp-opts">`;
    q.opts.forEach((op, oi) => {
      let cls = 'tsp-opt';
      if (q.userAns === oi) cls += ' sel';
      if (finished) {
        if (oi === q.ansIdx) cls += ' ok';
        else if (q.userAns === oi) cls += ' bad';
      }
      h += `<button class="${cls}" onclick="pickTsp(${idx}, ${oi})">${oi+1}) ${op}</button>`;
    });
    h += '</div></div>';
  });
  box.innerHTML = h;
}

function pickTsp(qIdx, oIdx) {
  if (!running || finished) return;
  questions[qIdx].userAns = oIdx;
  renderTspSheet();
}

function renderRnSheet() {
  const box = document.getElementById('rnContainer');
  let h = '<div style="font-size:0.78rem;color:#334155;padding:4px 8px 8px 8px;border-bottom:2px solid #0f172a;margin-bottom:6px;"><strong>Folha Planilha BPR-5 RN:</strong> Digite os <strong>2 próximos números</strong> de cada série. Use <code>Tab</code> ou <code>Enter</code> para avançar rapidamente entre células.</div>';
  questions.forEach((q, idx) => {
    const ok1 = (String(q.u1).trim() !== '' && parseInt(q.u1, 10) === q.a1);
    const ok2 = (String(q.u2).trim() !== '' && parseInt(q.u2, 10) === q.a2);
    const bothOk = ok1 && ok2;
    const bg = finished ? (bothOk ? 'background:#dcfce7;' : 'background:#fee2e2;') : '';
    const dis = finished ? 'disabled' : '';
    h += `<div class="tsp-row" style="${bg}grid-template-columns:36px 1.6fr 1.4fr;">
      <span class="tsp-num">${String(idx+1).padStart(2,'0')}.</span>
      <span class="tsp-stem" style="font-size:0.92rem;letter-spacing:0.03em;">${q.seq.join('   —   ')}   —   ?   —   ?</span>
      <div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap;">
        <input type="number" id="rn1_${idx}" value="${q.u1}" placeholder="1º nº" ${dis}
          oninput="questions[${idx}].u1=this.value" onkeydown="onRnKey(event,${idx},1)"
          style="width:78px;padding:5px 6px;border:1.5px solid #94a3b8;border-radius:4px;font-family:ui-monospace,monospace;font-weight:800;text-align:center;" />
        <strong style="color:#64748b;">=</strong>
        <input type="number" id="rn2_${idx}" value="${q.u2}" placeholder="2º nº" ${dis}
          oninput="questions[${idx}].u2=this.value" onkeydown="onRnKey(event,${idx},2)"
          style="width:78px;padding:5px 6px;border:1.5px solid #94a3b8;border-radius:4px;font-family:ui-monospace,monospace;font-weight:800;text-align:center;" />
        ${finished ? `<span style="font-size:0.75rem;font-weight:800;color:${bothOk?'#166534':'#991b1b'};">Gabarito: ${q.a1}=${q.a2}</span>` : ''}
      </div>
    </div>`;
    if (finished) {
      h += `<div style="font-size:0.74rem;color:#334155;padding:3px 12px 7px 44px;background:#f8fafc;border-bottom:1px solid #cbd5e1;">↳ ${q.exp}</div>`;
    }
  });
  box.innerHTML = h;
}

function onRnKey(e, idx, col) {
  if (e.key === 'Enter') {
    e.preventDefault();
    const nextEl = (col === 1) ? document.getElementById('rn2_' + idx) : document.getElementById('rn1_' + (idx + 1));
    if (nextEl) nextEl.focus();
  }
}

function renderSingleItem() {
  const q = questions[curIdx];
  document.getElementById('qHeader').textContent = `Questão ${curIdx + 1} de ${questions.length}`;
  document.getElementById('qTag').textContent = CFG.sigla;
  document.getElementById('qStem').innerHTML = q.stem;

  const letters = ['A','B','C','D','E'];
  let oh = '';
  if (q.isSvg) {
    oh = '<div class="svg-opts-grid">';
    q.opts.forEach((sv, oi) => {
      let cls = 'svg-opt-card';
      if (q.userAns === oi) cls += ' sel';
      if (finished) {
        if (oi === q.ansIdx) cls += ' ok';
        else if (q.userAns === oi) cls += ' bad';
      }
      oh += `<div class="${cls}" onclick="pickSingle(${oi})"><strong style="font-size:0.76rem;margin-bottom:4px;">${letters[oi]}</strong>${sv}</div>`;
    });
    oh += '</div>';
  } else {
    q.opts.forEach((txt, oi) => {
      let cls = 'text-opt';
      if (q.userAns === oi) cls += ' sel';
      if (finished) {
        if (oi === q.ansIdx) cls += ' ok';
        else if (q.userAns === oi) cls += ' bad';
      }
      oh += `<button class="${cls}" onclick="pickSingle(${oi})"><strong>${letters[oi]})</strong> <span>${txt}</span></button>`;
    });
  }
  document.getElementById('qOptions').innerHTML = oh;

  const expEl = document.getElementById('qExplain');
  if (finished) {
    expEl.style.display = 'block';
    expEl.innerHTML = `<strong>Gabarito: ${letters[q.ansIdx]}</strong> — ${q.exp}`;
  } else {
    expEl.style.display = 'none';
  }

  const done = questions.filter(x => x.userAns !== null).length;
  document.getElementById('qProgress').textContent = `${done} / ${questions.length} respondidas`;
}

function pickSingle(oi) {
  if (!running || finished) return;
  questions[curIdx].userAns = oi;
  renderSingleItem();
  renderPal();
}

function goItem(idx) {
  if (idx < 0 || idx >= questions.length) return;
  curIdx = idx;
  renderSingleItem();
  renderPal();
}

function renderPal() {
  let h = '';
  questions.forEach((q, i) => {
    let cls = 'p-dot';
    if (i === curIdx) cls += ' cur';
    if (finished) cls += (q.userAns === q.ansIdx) ? ' ok' : ' bad';
    else if (q.userAns !== null) cls += ' ans';
    h += `<button class="${cls}" onclick="goItem(${i})">${i+1}</button>`;
  });
  document.getElementById('palGrid').innerHTML = h;
}

function normWord(w) {
  return w.trim().toUpperCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
}
function addFluWord() {
  if (!running || finished) return;
  const inp = document.getElementById('fluInput');
  const raw = inp.value.trim();
  const norm = normWord(raw);
  const msg = document.getElementById('fluMsg');
  if (!norm || norm.length < 3 || !/^[A-Z]+$/.test(norm)) {
    msg.textContent = 'Digite uma palavra válida com ao menos 3 letras (sem números ou espaços).';
    return;
  }
  if (!norm.startsWith(fluTargetLetter)) {
    msg.textContent = `A palavra deve começar com a letra "${fluTargetLetter}".`;
    return;
  }
  if (fluWords.includes(norm)) {
    msg.textContent = `"${raw}" já foi registrada.`;
    inp.value = '';
    return;
  }
  msg.textContent = '';
  fluWords.push(norm);
  inp.value = '';
  inp.focus();
  renderFlu();
}
function renderFlu() {
  document.getElementById('fluCounter').textContent = `${fluWords.length} palavras válidas`;
  document.getElementById('fluList').innerHTML = fluWords.map((w, i) =>
    `<span style="background:#fff;border:1px solid #cbd5e1;border-radius:4px;padding:3px 8px;font-size:0.8rem;font-family:ui-monospace,monospace;">${i+1}. ${w}</span>`
  ).join('');
}
document.addEventListener('keydown', (e) => {
  if (CFG.subtipo === 'tsp_fluencia' && e.key === 'Enter' && running && !finished) {
    e.preventDefault(); addFluWord();
  }
});

function finishExam() {
  if (finished) return;
  clearInterval(timerId);
  running = false; finished = true;
  document.getElementById('btnFinish').style.display = 'none';

  let A = 0, E = 0, O = 0;
  if (CFG.subtipo === 'tsp_fluencia') {
    document.getElementById('fluInput').disabled = true;
    A = fluWords.length;
  } else if (CFG.subtipo === 'bpr5_rn') {
    questions.forEach(q => {
      const s1 = String(q.u1).trim(), s2 = String(q.u2).trim();
      if (s1 === '' && s2 === '') O++;
      else if (parseInt(s1, 10) === q.a1 && parseInt(s2, 10) === q.a2) A++;
      else E++;
    });
  } else {
    questions.forEach(q => {
      if (q.userAns === null) O++;
      else if (q.userAns === q.ansIdx) A++;
      else E++;
    });
  }

  // No TSP-Julgamento (54 itens em 5 min), atingir ~26-30 acertos já é ~P50!
  const denom = (CFG.subtipo === 'tsp_fluencia') ? 36
              : ((CFG.subtipo === 'tsp_julgamento') ? Math.min(questions.length, 44) : questions.length);
  const ratio = A / Math.max(1, denom);
  const tab = [[0.20,5],[0.30,15],[0.38,25],[0.45,30],[0.54,45],[0.62,55],[0.70,70],[0.80,85],[0.90,95]];
  let pct = 1;
  for (const [lim, p] of tab) if (ratio >= lim) pct = p;
  const apto = pct >= CFG.cortePercentil;

  document.getElementById('resBar').style.display = 'block';
  document.getElementById('resText').textContent = (CFG.subtipo === 'tsp_fluencia')
    ? `${CFG.sigla} (Letra ${fluTargetLetter}): ${A} palavras válidas distintas registradas.`
    : `${CFG.sigla}: ${A} acertos de ${questions.length} | Erros: ${E} | Em branco: ${O}`;
  const b = document.getElementById('resBadge');
  b.textContent = apto ? `APTO • P${pct}` : `ABAIXO DO CORTE • P${pct}`;
  b.style.background = apto ? '#065f46' : '#991b1b';
  b.style.color = '#ffffff';

  const detTxt = (CFG.subtipo === 'tsp_fluencia') ? `${A} palavras (letra ${fluTargetLetter})` : `${A}/${questions.length} acertos`;
  const proto = `PSICO|RACIOCINIO|${CFG.subtipo.toUpperCase()}|NOME=${CFG.sigla}|CAT=INTELIGENCIA GERAL|A=${A}|E=${E}|O=${O}|P=${A}|PCT=${pct}|QOK=1|DET=${detTxt}`;
  document.getElementById('protoOut').value = proto;
  const pb = document.querySelector('.proto-bar');
  if (pb) pb.style.display = CFG.modoBateria ? 'flex' : 'none';
  try {
    const KEY = 'pprn_psico_auto_hist_v2';
    const arr = JSON.parse(localStorage.getItem(KEY) || '[]');
    arr.push({
      data: new Date().toLocaleString('pt-BR', {day:'2-digit',month:'2-digit',hour:'2-digit',minute:'2-digit'}),
      sigla: CFG.sigla, cat: 'INTELIGENCIA GERAL', P: A, pct, apto, det: detTxt
    });
    localStorage.setItem(KEY, JSON.stringify(arr.slice(-100)));
  } catch(e) {}

  if (CFG.subtipo === 'tsp_julgamento') renderTspSheet();
  else if (CFG.subtipo === 'bpr5_rn') renderRnSheet();
  else if (CFG.subtipo !== 'tsp_fluencia') { renderSingleItem(); renderPal(); }
}

function copyCode(btn) {
  const el = document.getElementById('protoOut');
  el.select();
  navigator.clipboard.writeText(el.value);
  const old = btn.textContent;
  btn.textContent = 'Copiado!';
  setTimeout(() => btn.textContent = old, 1400);
}

function resetSeed() {
  clearInterval(timerId);
  running = false; finished = false;
  seedVal = (seedVal + 6151) % 2147483647;
  timeLeft = CFG.tempoSeg;
  document.getElementById('uiClock').classList.remove('warn');
  document.getElementById('coverBox').style.display = 'block';
  document.getElementById('tspContainer').style.display = 'none';
  document.getElementById('rnContainer').style.display = 'none';
  document.getElementById('fluContainer').style.display = 'none';
  document.getElementById('itemContainer').style.display = 'none';
  document.getElementById('btnBegin').style.display = 'inline-block';
  document.getElementById('btnFinish').style.display = 'none';
  document.getElementById('resBar').style.display = 'none';
  initPage();
}

initPage();
</script>
</body>
</html>"""

    html_app = html_template.replace("__CFG_JSON__", cfg_js)
    render_html_embed(html_app, height=650, scrolling=True)
    render_barra_sincronizacao(
        key_prefix=key_prefix,
        tipo_esperado="RACIOCINIO",
        corte_percentil=corte_percentil,
        modo_bateria=modo_bateria,
        on_registro_callback=on_registro_callback,
    )
