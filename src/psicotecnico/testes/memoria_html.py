"""
Estação HTML5 / SVG / JS para Testes Cronometrados de Memória (Tabela 15.1 — MEMÓRIA):
1. MVR / Memória de Faces (Pares Frente e Perfil):
   - Estudo de 18 pares de retratos vetoriais monocromáticos (36 faces) por 3 min
   - Folha de reconhecimento com 36 pares (72 faces), incluindo mudança leve de ângulo
   - Correção oficial da folha: a cada 2 erros (falsos reconhecimentos), anula-se 1 acerto (P = A - floor(E/2)).
2. TSP — Memória Fisionômica (Rostos e Nomes):
   - Estudo de 16 cartões Retrato + Nome e Sobrenome (3 min)
   - Teste com 36 itens objetivos contendo 1 retrato e 5 opções (1..4 Nomes + '5. Não foi mostrado').
3. Memória Pictórica Espacial (Paradigma TEPIC-M):
   - Exposição bloqueada de 1 min com figuras vetoriais distribuídas em 3 setores espaciais (Ar, Solo, Água)
   - Evocação/Reconhecimento em 2 min penalizando falsos positivos.
4. Memória Operacional de Plantão Policial Penal:
   - Memorização do Quadro de Passagem de Plantão (60s) -> 10 questões objetivas (120s).
"""

import json
import streamlit.components.v1 as components

from src.psicotecnico.testes.atencao_html import render_barra_sincronizacao


SUBTIPOS_MEMORIA_INFO = {
    "mvr_faces": {
        "nome": "MVR / Memória de Faces (Pares em Frente e Meio-Perfil)",
        "sigla": "MEM-FACES",
        "tempo_memo": 180,
        "tempo_evoc": 240,
        "qtd_padrao": 36,
        "descricao": (
            "Memorize os pares de rostos durante a fase de estudo (atenção a cabelo, sobrancelhas, "
            "óculos, bigode/barba, formato facial e gola). Na folha de teste, marque [X] apenas nos "
            "rostos vistos (a cada 2 marcações erradas, 1 acerto é anulado)."
        ),
    },
    "tsp_rostos": {
        "nome": "TSP — Memória Fisionômica (Rostos, Nomes e 'Não Foi Mostrado')",
        "sigla": "TSP-MEM",
        "tempo_memo": 180,
        "tempo_evoc": 300,
        "qtd_padrao": 36,
        "descricao": (
            "Associe cada fisionomia ao seu respectivo nome e sobrenome. Na fase de teste (36 itens), "
            "escolha entre os 4 nomes listados (1 a 4) ou marque '5. Não foi mostrado' para rostos inéditos."
        ),
    },
    "pictorica": {
        "nome": "TEPIC-M / Memória Pictórica Espacial (Ar, Solo e Água)",
        "sigla": "MEM-PIC",
        "tempo_memo": 60,
        "tempo_evoc": 120,
        "qtd_padrao": 36,
        "descricao": (
            "Observe a prancha dividida em 3 ambientes espaciais por 1 minuto. Em seguida, assinale "
            "em 2 minutos apenas os elementos presentes na cena, evitando distratores."
        ),
    },
    "bgfm_tmr": {
        "nome": "BGFM-4 TMR — Memória de Reconhecimento Geométrico Colorido",
        "sigla": "BGFM-TMR",
        "tempo_memo": 60,
        "tempo_evoc": 120,
        "qtd_padrao": 12,
        "descricao": (
            "Memorize as 12 figuras geométricas compostas e coloridas durante 1 minuto (forma externa, cor e núcleo). "
            "Na prancha de teste (48 figuras), assinale apenas as idênticas (falsos positivos descontam acertos)."
        ),
    },
    "operacional": {
        "nome": "Memória Operacional — Quadro de Plantão Policial Penal",
        "sigla": "MEM-OP",
        "tempo_memo": 60,
        "tempo_evoc": 120,
        "qtd_padrao": 10,
        "descricao": (
            "Retenha os códigos de pavilhão, prefixos de viatura, horários, efetivo e ocorrências "
            "do quadro de plantão (60s) e responda às 10 questões de evocação."
        ),
    },
}


def render_simulador_memoria(
    subtipo: str = "mvr_faces",
    tempo_memo_seg: int | None = None,
    tempo_evoc_seg: int | None = None,
    qtd_itens: int | None = None,
    corte_percentil: int = 30,
    seed: int = 20270117,
    key_prefix: str = "mem_solo",
    modo_bateria: bool = False,
    on_registro_callback=None,
):
    """Renderiza a estação HTML5/SVG de Memória (Faces MVR, TSP Rostos/Nomes, Pictórica ou Operacional)."""
    info = SUBTIPOS_MEMORIA_INFO.get(subtipo, SUBTIPOS_MEMORIA_INFO["pictorica"])
    t_m = int(tempo_memo_seg if tempo_memo_seg is not None else info["tempo_memo"])
    t_e = int(tempo_evoc_seg if tempo_evoc_seg is not None else info["tempo_evoc"])
    q_it = int(qtd_itens if qtd_itens is not None else info["qtd_padrao"])

    cfg_js = json.dumps({
        "subtipo": subtipo,
        "nome": info["nome"],
        "sigla": info["sigla"],
        "descricao": info["descricao"],
        "tempoMemo": t_m,
        "tempoEvoc": t_e,
        "qtdItens": q_it,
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
  .phase-tag {
    font-size: 0.74rem; font-weight: 700; text-transform: uppercase;
    padding: 3px 8px; border-radius: 4px; background: #334155; color: #e2e8f0;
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

  .canvas { padding: 12px 14px; max-height: 530px; overflow-y: auto; }

  /* Grade de Pares de Faces (MVR / Memória de Faces) */
  .pairs-grid {
    display: grid; grid-template-columns: repeat(auto-fill, minmax(176px, 1fr)); gap: 10px;
  }
  .pair-box {
    border: 1px solid #cbd5e1; border-radius: 5px; padding: 6px; background: #fcfcfd;
  }
  .pair-hdr {
    font-size: 0.68rem; font-family: ui-monospace, monospace; font-weight: 700;
    color: #64748b; text-align: center; margin-bottom: 4px; border-bottom: 1px solid #e2e8f0;
  }
  .pair-faces { display: flex; justify-content: space-around; gap: 6px; }
  .face-slot {
    display: flex; flex-direction: column; align-items: center; gap: 4px;
    padding: 4px; border-radius: 4px; border: 1px solid transparent; cursor: pointer;
  }
  .face-slot:hover { background: #f1f5f9; }
  .mark-circle {
    width: 22px; height: 22px; border: 1.8px solid #475569; border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-family: ui-monospace, monospace; font-weight: 900; font-size: 0.8rem; color: #0f172a;
    background: #ffffff;
  }
  .face-slot.sel .mark-circle { background: #0f172a; color: #ffffff; border-color: #0f172a; }
  .face-slot.cr-hit { background: #dcfce7 !important; border-color: #16a34a !important; }
  .face-slot.cr-err { background: #fee2e2 !important; border-color: #dc2626 !important; }
  .face-slot.cr-omp { background: #fef9c3 !important; border: 1px dashed #ca8a04 !important; }

  /* TSP Memória Fisionômica (Rostos + Nomes) */
  .tsp-study-grid {
    display: grid; grid-template-columns: repeat(auto-fill, minmax(135px, 1fr)); gap: 10px;
  }
  .tsp-card {
    border: 1px solid #cbd5e1; border-radius: 5px; padding: 8px; text-align: center; background: #fff;
  }
  .tsp-name { font-size: 0.82rem; font-weight: 700; color: #0f172a; margin-top: 5px; }
  .tsp-test-grid {
    display: grid; grid-template-columns: repeat(auto-fill, minmax(255px, 1fr)); gap: 10px;
  }
  .tsp-qcard {
    border: 1px solid #cbd5e1; border-radius: 5px; padding: 8px 10px; background: #fff;
    display: flex; gap: 10px; align-items: center;
  }
  .tsp-qopts { flex: 1; display: flex; flex-direction: column; gap: 3px; }
  .tsp-opt-btn {
    text-align: left; font-size: 0.76rem; padding: 3px 7px; border: 1px solid #cbd5e1;
    border-radius: 3px; background: #f8fafc; cursor: pointer; color: #1e293b;
  }
  .tsp-opt-btn.sel { background: #0f172a; color: #ffffff; border-color: #0f172a; font-weight: 600; }
  .tsp-opt-btn.ok { background: #dcfce7 !important; border-color: #16a34a !important; color: #14532d !important; font-weight: 700; }
  .tsp-opt-btn.bad { background: #fee2e2 !important; border-color: #dc2626 !important; color: #7f1d1d !important; }

  /* Memória Pictórica */
  .sector-box { border: 1px solid #cbd5e1; border-radius: 5px; padding: 9px 12px; margin-bottom: 8px; background: #f8fafc; }
  .sector-hdr { font-size: 0.73rem; font-weight: 800; text-transform: uppercase; color: #475569; margin-bottom: 6px; letter-spacing: 0.04em; }
  .pic-chips { display: flex; flex-wrap: wrap; gap: 7px; }
  .pic-chip {
    border: 1px solid #94a3b8; background: #ffffff; border-radius: 4px;
    padding: 5px 10px; font-size: 0.82rem; font-weight: 600; color: #0f172a;
    display: inline-flex; align-items: center; gap: 6px;
  }
  .recall-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(158px, 1fr)); gap: 6px; }
  .rec-item {
    border: 1px solid #cbd5e1; border-radius: 4px; padding: 6px 9px; font-size: 0.81rem;
    cursor: pointer; background: #ffffff; font-weight: 500;
  }
  .rec-item.sel { background: #0f172a; color: #ffffff; border-color: #0f172a; }
  .rec-item.cr-hit { background: #dcfce7 !important; border-color: #16a34a !important; color: #14532d !important; }
  .rec-item.cr-err { background: #fee2e2 !important; border-color: #dc2626 !important; color: #7f1d1d !important; }
  .rec-item.cr-omp { background: #fef9c3 !important; border: 1px dashed #ca8a04 !important; color: #713f12 !important; }

  /* Operacional */
  .op-table { width: 100%; border-collapse: collapse; font-size: 0.83rem; }
  .op-table th, .op-table td { border: 1px solid #cbd5e1; padding: 7px 10px; text-align: left; }
  .op-table th { background: #f1f5f9; font-size: 0.75rem; text-transform: uppercase; color: #334155; }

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
      <span style="font-size:0.92rem; font-weight:700;" id="uiNome"></span>
      <span class="phase-tag" id="uiPhase">AGUARDANDO</span>
    </div>
    <div style="display:flex; align-items:center; gap:8px;">
      <div class="clock" id="uiClock">00:00</div>
      <button class="btn btn-primary" id="btnStart" onclick="startStudy()">Iniciar Memorização</button>
      <button class="btn btn-primary" id="btnSkipToTest" onclick="startRecall()" style="display:none;">Ir p/ Evocação →</button>
      <button class="btn btn-danger" id="btnFinish" onclick="finishTest()" style="display:none;">Concluir Folha</button>
      <button class="btn btn-ghost" onclick="newSeed()">Nova Semente</button>
    </div>
  </div>

  <div id="coverArea" style="padding:24px 18px; text-align:center;">
    <div style="max-width:560px; margin:0 auto;">
      <div style="font-size:0.74rem; font-weight:700; text-transform:uppercase; color:#64748b;">Protocolo Bifásico (Exposição + Reconhecimento)</div>
      <h3 style="margin:6px 0 8px 0; font-size:1.08rem;" id="covTitle"></h3>
      <p style="font-size:0.86rem; color:#334155; line-height:1.5; margin-bottom:16px;" id="covDesc"></p>
      <button class="btn btn-primary" style="padding:9px 22px;" onclick="startStudy()">Iniciar Fase 1 (Memorização)</button>
    </div>
  </div>

  <div class="canvas" id="mainCanvas" style="display:none;"></div>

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

// GERADOR PARAMÉTRICO DE RETRATOS HUMANOS EM SVG MONOCROMÁTICO (Frente e Meio-Perfil)
// Atributos: head(0..3), hair(0..7), brow(0..3), glasses(0..2), beard(0..3), collar(0..3), shade(0..2), scarOrMole(0..2)
function makeFaceDNA(idNum) {
  // Mapeamento bijetivo sobre espaço de >3.000 fisionomias únicas
  let x = idNum * 2654435761 >>> 0;
  return {
    id: idNum,
    head: idNum % 4,
    hair: Math.floor(idNum / 4) % 8,
    brow: Math.floor(idNum / 32) % 4,
    glasses: (x % 5 === 0) ? 1 : ((x % 5 === 1) ? 2 : 0),
    beard: (Math.floor(idNum / 128) % 4),
    collar: (x >> 4) % 4,
    shade: (x >> 7) % 3,
    mole: (x >> 10) % 3
  };
}

function drawPortraitSvg(dna, poseAngle=0, sz=66) {
  // poseAngle: 0 = frente, 1 = meio-perfil direito (+4px deslocamento dos traços faciais)
  const dx = poseAngle === 1 ? 3.8 : (poseAngle === -1 ? -3.8 : 0);
  const skin = ['#ffffff', '#f8fafc', '#f1f5f9'][dna.shade];

  // Gola / Ombros
  let collar = '';
  if (dna.collar === 0) {
    collar = '<path d="M18,96 C20,79 80,79 82,96 Z" fill="#334155" stroke="#0f172a" stroke-width="2"/>';
  } else if (dna.collar === 1) {
    // Paletó e gravata
    collar = '<path d="M16,96 C19,78 81,78 84,96 Z" fill="#1e293b" stroke="#0f172a" stroke-width="2"/><polygon points="44,80 56,80 50,95" fill="#ffffff"/><polygon points="48,82 52,82 51,95 49,95" fill="#0f172a"/>';
  } else if (dna.collar === 2) {
    // Camisa gola aberta
    collar = '<path d="M18,96 C20,79 80,79 82,96 Z" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><polyline points="39,80 50,91 61,80" fill="none" stroke="#0f172a" stroke-width="2"/>';
  } else {
    // Gola alta escura listrada
    collar = '<path d="M18,96 C20,79 80,79 82,96 Z" fill="#475569" stroke="#0f172a" stroke-width="2"/><rect x="40" y="74" width="20" height="8" fill="#1e293b" stroke="#0f172a" stroke-width="1.6"/>';
  }

  // Orelhas
  const earL = poseAngle === 1 ? '' : '<ellipse cx="23" cy="52" rx="3.5" ry="7" fill="' + skin + '" stroke="#0f172a" stroke-width="1.8"/>';
  const earR = poseAngle === -1 ? '' : '<ellipse cx="77" cy="52" rx="3.5" ry="7" fill="' + skin + '" stroke="#0f172a" stroke-width="1.8"/>';

  // Formato craniofacial
  let headShape = '';
  if (dna.head === 0) headShape = `<ellipse cx="50" cy="50" rx="25" ry="30" fill="${skin}" stroke="#0f172a" stroke-width="2.2"/>`;
  else if (dna.head === 1) headShape = `<rect x="26" y="21" width="48" height="57" rx="16" fill="${skin}" stroke="#0f172a" stroke-width="2.2"/>`;
  else if (dna.head === 2) headShape = `<path d="M26,44 C26,22 74,22 74,44 C73,63 60,79 50,80 C40,79 27,63 26,44 Z" fill="${skin}" stroke="#0f172a" stroke-width="2.2"/>`;
  else headShape = `<ellipse cx="50" cy="51" rx="26.5" ry="27.5" fill="${skin}" stroke="#0f172a" stroke-width="2.2"/>`;

  // Cabelo (8 estilos distintos)
  let hairBack = '', hairTop = '';
  if (dna.hair === 0) {
    // Cabelo curto militar
    hairTop = '<path d="M25,42 C26,20 74,20 75,42 C70,29 30,29 25,42 Z" fill="#0f172a"/>';
  } else if (dna.hair === 1) {
    // Repartido lateral
    hairTop = '<path d="M24,45 C24,18 76,18 76,43 C66,28 44,26 36,34 C31,29 27,36 24,45 Z" fill="#1e293b" stroke="#0f172a" stroke-width="1.5"/>';
  } else if (dna.hair === 2) {
    // Crespo/Cacheado volumoso
    hairBack = '<circle cx="32" cy="28" r="10" fill="#0f172a"/><circle cx="50" cy="22" r="12" fill="#0f172a"/><circle cx="68" cy="28" r="10" fill="#0f172a"/><circle cx="24" cy="39" r="8" fill="#0f172a"/><circle cx="76" cy="39" r="8" fill="#0f172a"/>';
  } else if (dna.hair === 3) {
    // Calvo no topo com laterais
    hairTop = '<path d="M24,46 C23,37 26,33 29,34 L28,48 Z M76,46 C77,37 74,33 71,34 L72,48 Z" fill="#334155"/>';
  } else if (dna.hair === 4) {
    // Longo até os ombros
    hairBack = '<path d="M21,42 C21,16 79,16 79,42 L82,78 L18,78 Z" fill="#0f172a"/>';
    hairTop = '<path d="M25,40 C35,25 65,25 75,40 C66,22 34,22 25,40 Z" fill="#0f172a"/>';
  } else if (dna.hair === 5) {
    // Coque alto + franja
    hairBack = '<circle cx="50" cy="14" r="9" fill="#1e293b" stroke="#0f172a" stroke-width="1.8"/>';
    hairTop = '<path d="M25,43 C27,20 73,20 75,43 C62,31 38,31 25,43 Z" fill="#1e293b"/>';
  } else if (dna.hair === 6) {
    // Grisalho claro penteado para trás
    hairTop = '<path d="M24,43 C25,17 75,17 76,43 C68,27 32,27 24,43 Z" fill="#94a3b8" stroke="#0f172a" stroke-width="1.8"/>';
  } else {
    // Topete angular
    hairTop = '<polygon points="25,42 32,20 52,16 70,22 75,42 66,30 34,30" fill="#0f172a"/>';
  }

  // Sobrancelhas e Olhos
  const exL = 40 + dx, exR = 60 + dx;
  let brows = '';
  if (dna.brow === 0) brows = `<line x1="${exL-6}" y1="43" x2="${exL+5}" y2="43" stroke="#0f172a" stroke-width="2.6"/><line x1="${exR-5}" y1="43" x2="${exR+6}" y2="43" stroke="#0f172a" stroke-width="2.6"/>`;
  else if (dna.brow === 1) brows = `<path d="M${exL-6},44 Q${exL},39 ${exL+5},44" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M${exR-5},44 Q${exR},39 ${exR+6},44" fill="none" stroke="#0f172a" stroke-width="1.8"/>`;
  else if (dna.brow === 2) brows = `<line x1="${exL-6}" y1="41" x2="${exL+5}" y2="44" stroke="#0f172a" stroke-width="2.4"/><line x1="${exR-5}" y1="44" x2="${exR+6}" y2="41" stroke="#0f172a" stroke-width="2.4"/>`;
  else brows = `<line x1="${exL-5}" y1="44" x2="${exL+5}" y2="42" stroke="#0f172a" stroke-width="2"/> <line x1="${exR-5}" y1="42" x2="${exR+5}" y2="44" stroke="#0f172a" stroke-width="2"/>`;

  const eyes = `<ellipse cx="${exL}" cy="49" rx="3.8" ry="2.4" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><circle cx="${exL+dx*0.2}" cy="49" r="1.7" fill="#0f172a"/>
                <ellipse cx="${exR}" cy="49" rx="3.8" ry="2.4" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><circle cx="${exR+dx*0.2}" cy="49" r="1.7" fill="#0f172a"/>`;

  // Nariz
  const nx = 50 + dx * 1.25;
  const nose = `<path d="M${nx},49 L${nx + (poseAngle ? poseAngle*3 : 1.5)},59 L${nx-2.5},60" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/>`;

  // Óculos
  let glasses = '';
  if (dna.glasses === 1) {
    glasses = `<circle cx="${exL}" cy="49" r="6.8" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="${exR}" cy="49" r="6.8" fill="none" stroke="#0f172a" stroke-width="1.8"/><line x1="${exL+6.8}" y1="49" x2="${exR-6.8}" y2="49" stroke="#0f172a" stroke-width="1.8"/>`;
  } else if (dna.glasses === 2) {
    glasses = `<rect x="${exL-7}" y="44" width="14" height="10" rx="1.5" fill="none" stroke="#0f172a" stroke-width="2.2"/><rect x="${exR-7}" y="44" width="14" height="10" rx="1.5" fill="none" stroke="#0f172a" stroke-width="2.2"/><line x1="${exL+7}" y1="48" x2="${exR-7}" y2="48" stroke="#0f172a" stroke-width="2.2"/>`;
  }

  // Boca / Bigode / Barba
  const mx = 50 + dx;
  let mouthBeard = `<line x1="${mx-6}" y1="68" x2="${mx+6}" y2="68" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/>`;
  if (dna.beard === 1 && dna.hair !== 4 && dna.hair !== 5) {
    // Bigode espesso
    mouthBeard = `<path d="M${mx-9},66 Q${mx},61 ${mx+9},66 Q${mx},68 ${mx-9},66 Z" fill="#0f172a"/>` + mouthBeard;
  } else if (dna.beard === 2 && dna.hair !== 4 && dna.hair !== 5) {
    // Cavanhaque/Barba curta
    mouthBeard += `<path d="M${mx-9},67 C${mx-9},79 ${mx+9},79 ${mx+9},67" fill="none" stroke="#1e293b" stroke-width="3.5"/>`;
  } else if (dna.beard === 3) {
    // Leve sorriso
    mouthBeard = `<path d="M${mx-7},67 Q${mx},72 ${mx+7},67" fill="none" stroke="#0f172a" stroke-width="2"/>`;
  }

  let mark = '';
  if (dna.mole === 1) mark = `<circle cx="${mx+11}" cy="62" r="1.4" fill="#0f172a"/>`;

  return `<svg width="${sz}" height="${sz}" viewBox="0 0 100 100" style="background:#f8fafc;border:1px solid #cbd5e1;border-radius:4px;">
    ${hairBack}${collar}${earL}${earR}${headShape}${hairTop}${brows}${eyes}${glasses}${nose}${mouthBeard}${mark}
  </svg>`;
}

// DADOS GLOBAIS DA SESSÃO
let phase = 'idle'; // idle | study | recall | done
let timeLeft = CFG.tempoMemo;
let timerId = null;

// Estruturas por subtipo
let mvrTargets = [];
let mvrTestFaces = [];
let tspStudyCards = [];
let tspQuestions = [];
let picTargets = [];
let picPool = [];
let tmrTargets = [];
let tmrPool = [];
let opData = null;
let opQuestions = [];

function drawTmrSvg(spec, sz=58) {
  const colors = ['#dc2626', '#2563eb', '#16a34a', '#eab308', '#7c3aed'];
  const col = colors[spec.c % 5];
  let outer = '';
  if (spec.s === 0) outer = `<circle cx="50" cy="50" r="34" fill="${col}" stroke="#0f172a" stroke-width="2.6"/>`;
  else if (spec.s === 1) outer = `<rect x="18" y="18" width="64" height="64" fill="${col}" stroke="#0f172a" stroke-width="2.6"/>`;
  else if (spec.s === 2) outer = `<polygon points="50,14 86,82 14,82" fill="${col}" stroke="#0f172a" stroke-width="2.6"/>`;
  else if (spec.s === 3) outer = `<polygon points="50,12 86,38 72,82 28,82 14,38" fill="${col}" stroke="#0f172a" stroke-width="2.6"/>`;
  else outer = `<polygon points="50,12 86,50 50,88 14,50" fill="${col}" stroke="#0f172a" stroke-width="2.6"/>`;

  let inner = '';
  if (spec.i === 1) inner = '<circle cx="50" cy="54" r="13" fill="#ffffff" stroke="#0f172a" stroke-width="2.2"/>';
  else if (spec.i === 2) inner = '<rect x="38" y="42" width="24" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="2.2"/>';
  else if (spec.i === 3) inner = '<polygon points="50,38 64,64 36,64" fill="#ffffff" stroke="#0f172a" stroke-width="2.2"/>';
  else inner = '<line x1="28" y1="50" x2="72" y2="50" stroke="#ffffff" stroke-width="4.5"/>';
  return `<svg width="${sz}" height="${sz}" viewBox="0 0 100 100">${outer}${inner}</svg>`;
}

const FIRST_M = ["Haroldo","Paulo","Tadeu","Felipe","Renato","Carlos","Gustavo","Marcelo","Artur","Vicente","Samuel","Diogo"];
const FIRST_F = ["Helena","Marta","Camila","Beatriz","Lúcia","Renata","Simone","Elisa"];
const LAST_NAMES = ["Alves","Barros","Santos","Silva","Moura","Costa","Ferreira","Rocha","Nunes","Mendes"];

const PIC_ITEMS = {
  ar: ["Helicóptero","Torre de Vigia","Drone","Satélite","Pássaro","Balão","Holofote","Antena","Nuvem","Avião","Paraquedas","Semáforo Alto","Câmera Aérea","Estrela","Bandeira","Pipa"],
  solo: ["Viatura","Cadeado","Muralha","Portão","Rádio HT","Lanterna","Escudo","Chaveiro","Sirene","Relógio","Prancheta","Extintor","Cone","Ambulância","Motocicleta","Cofre"],
  agua: ["Barco","Âncora","Ponte","Farol","Boia","Submarino","Peixe","Cais","Balsa","Mergulhador","Canoa","Remo","Ilha","Guindaste Naval","Rede","Bússola Naval"]
};

function fmtClock(s) {
  const m = Math.floor(Math.max(0, s) / 60);
  const sec = Math.max(0, s) % 60;
  return String(m).padStart(2, '0') + ':' + String(sec).padStart(2, '0');
}

function buildDataset() {
  const sub = CFG.subtipo;
  if (sub === 'mvr_faces') {
    const nStudy = Math.max(12, Math.min(36, CFG.qtdItens));
    const allIds = [];
    for (let k = 1; k <= 140; k++) allIds.push(k);
    const picked = shuffle(allIds);
    mvrTargets = picked.slice(0, nStudy).map((id, idx) => ({
      dna: makeFaceDNA(id),
      studyPose: (idx % 3 === 0) ? 1 : 0
    }));
    const distractorCount = nStudy; // Proporção 1:1 (ex: 36 vistos + 36 inéditos = 72 faces = 36 pares!)
    const dists = picked.slice(nStudy, nStudy + distractorCount).map((id, idx) => ({
      dna: makeFaceDNA(id),
      testPose: (idx % 3 === 1) ? 1 : 0,
      isTarget: false,
      marked: false
    }));
    const targsInTest = mvrTargets.map((t, idx) => ({
      dna: t.dna,
      // Metade muda sutilmente entre frente e meio-perfil como no teste real!
      testPose: (idx % 2 === 0) ? t.studyPose : (t.studyPose === 0 ? 1 : 0),
      isTarget: true,
      marked: false
    }));
    mvrTestFaces = shuffle([...targsInTest, ...dists]);
    return;
  }

  if (sub === 'tsp_rostos') {
    const nCards = 16;
    const ids = [];
    for (let k = 10; k <= 130; k++) ids.push(k);
    const shIds = shuffle(ids);
    const usedNames = new Set();
    tspStudyCards = [];

    for (let i = 0; i < nCards; i++) {
      const dna = makeFaceDNA(shIds[i]);
      const isFem = (dna.hair === 4 || dna.hair === 5);
      const poolFirst = isFem ? FIRST_F : FIRST_M;
      let fullName = '';
      let guard = 0;
      do {
        fullName = poolFirst[randInt(poolFirst.length)] + ' ' + LAST_NAMES[randInt(LAST_NAMES.length)];
        guard++;
      } while (usedNames.has(fullName) && guard < 40);
      usedNames.add(fullName);
      tspStudyCards.push({ dna, name: fullName, isFem });
    }

    const totalQ = CFG.qtdItens || 36;
    tspQuestions = [];
    const allStudyNames = tspStudyCards.map(c => c.name);
    let extraPtr = nCards;

    for (let q = 0; q < totalQ; q++) {
      const showSeen = (q < Math.round(totalQ * 0.62));
      if (showSeen) {
        const card = tspStudyCards[q % tspStudyCards.length];
        const wrongNames = shuffle(allStudyNames.filter(n => n !== card.name)).slice(0, 3);
        const fourNames = shuffle([card.name, ...wrongNames]);
        const ansIdx = fourNames.indexOf(card.name);
        tspQuestions.push({
          dna: card.dna,
          pose: (q >= tspStudyCards.length) ? 1 : 0,
          opts: [...fourNames, 'Não foi mostrado'],
          ansIdx,
          userAns: null
        });
      } else {
        const dnaNew = makeFaceDNA(shIds[extraPtr++]);
        const fourNames = shuffle(allStudyNames).slice(0, 4);
        tspQuestions.push({
          dna: dnaNew,
          pose: (q % 3 === 0) ? 1 : 0,
          opts: [...fourNames, 'Não foi mostrado'],
          ansIdx: 4, // 5ª opção: Não foi mostrado!
          userAns: null
        });
      }
    }
    tspQuestions = shuffle(tspQuestions);
    return;
  }

  if (sub === 'bgfm_tmr') {
    const allSpecs = [];
    for (let s = 0; s < 5; s++)
      for (let c = 0; c < 5; c++)
        for (let i = 0; i < 4; i++) allSpecs.push({ s, c, i, key: `${s}-${c}-${i}` });
    const sh = shuffle(allSpecs);
    const nT = Math.max(8, Math.min(20, CFG.qtdItens || 12));
    tmrTargets = sh.slice(0, nT);
    const dists = sh.slice(nT, nT * 4);
    tmrPool = shuffle([
      ...tmrTargets.map(sp => ({ spec: sp, isTarget: true, sel: false })),
      ...dists.map(sp => ({ spec: sp, isTarget: false, sel: false }))
    ]);
    return;
  }

  if (sub === 'pictorica') {
    const perZone = Math.max(4, Math.floor(CFG.qtdItens / 3));
    const arSh = shuffle(PIC_ITEMS.ar), soSh = shuffle(PIC_ITEMS.solo), agSh = shuffle(PIC_ITEMS.agua);
    const tAr = arSh.slice(0, perZone), tSo = soSh.slice(0, perZone), tAg = agSh.slice(0, perZone);
    picTargets = { ar: tAr, solo: tSo, agua: tAg };
    const tSet = new Set([...tAr, ...tSo, ...tAg]);
    const dPool = [
      ...arSh.slice(perZone, perZone + Math.ceil(perZone*0.7)),
      ...soSh.slice(perZone, perZone + Math.ceil(perZone*0.7)),
      ...agSh.slice(perZone, perZone + Math.ceil(perZone*0.7))
    ];
    picPool = shuffle([
      ...[...tSet].map(name => ({ name, isTarget: true, sel: false })),
      ...dPool.map(name => ({ name, isTarget: false, sel: false }))
    ]);
    return;
  }

  // Operacional Policial Penal
  const alas = ['Pavilhão Alfa', 'Pavilhão Bravo', 'Pavilhão Charlie', 'Ala de Triagem'];
  const vtr = `VTR-${110 + randInt(80)}`;
  const horEscolta = `0${6 + randInt(3)}:${['15','30','45'][randInt(3)]}`;
  const celIsolada = `Cela ${12 + randInt(18)}`;
  const chefe = ['Insp. Moura', 'Insp. Tavares', 'Insp. Dantas', 'Insp. Queiroz'][randInt(4)];
  const radioCh = `Canal 0${2 + randInt(7)}`;
  const efetivo = 14 + randInt(9);
  const itemApr = ['2 aparelhos celulares', '1 carregador artesanal', '3 chaves improvisadas', '1 roteador portátil'][randInt(4)];
  const alaOcorr = alas[randInt(alas.length)];
  const hospital = ['Hosp. Walfredo Gurgel', 'Hosp. Tarcísio Maia', 'Hosp. Regional do Seridó'][randInt(3)];
  const lacre = `LC-${4100 + randInt(800)}`;

  opData = { vtr, horEscolta, celIsolada, chefe, radioCh, efetivo, itemApr, alaOcorr, hospital, lacre };
  const rawQs = [
    ['Qual o prefixo da viatura designada para a escolta externa?', vtr, [`VTR-${210+randInt(50)}`, `VTR-${310+randInt(50)}`, `VTR-${102}`]],
    ['Qual o horário exato de saída da escolta?', horEscolta, ['05:30', '09:20', '10:00']],
    ['Qual cela permanece interditada para manutenção de tranca?', celIsolada, ['Cela 04', 'Cela 33', 'Cela 09']],
    ['Quem responde pela chefia de plantão do turno?', chefe, ['Insp. Peixoto', 'Insp. Macedo', 'Insp. Farias']],
    ['Qual canal de rádio tático foi definido para a equipe?', radioCh, ['Canal 01', 'Canal 11', 'Canal 14']],
    ['Qual o efetivo total em serviço no turno?', `${efetivo} policiais`, [`${efetivo+3} policiais`, `${efetivo-2} policiais`, `${efetivo+5} policiais`]],
    ['Qual material foi apreendido na revista matinal?', itemApr, ['4 baterias avulsas', '1 corda artesanal', '2 chips avulsos']],
    ['Em qual setor ocorreu a apreensão registrada?', alaOcorr, ['Setor de Cozinha', 'Portaria Principal', 'Parlatório 2']],
    ['Qual o destino hospitalar da escolta médica?', hospital, ['UPA Zona Norte', 'Hosp. Universitário', 'Pronto-Socorro Central']],
    ['Qual o número do lacre do malote de custódia?', lacre, [`LC-${5200+randInt(400)}`, `LC-${3100+randInt(400)}`, `LC-${1980}`]]
  ];
  opQuestions = rawQs.map(([qTxt, ans, wrongs]) => {
    const opts = shuffle([ans, ...wrongs]);
    return { stem: qTxt, opts, ansIdx: opts.indexOf(ans), userAns: null };
  });
}

function initUI() {
  document.getElementById('uiSigla').textContent = CFG.sigla;
  document.getElementById('uiNome').textContent = CFG.nome;
  document.getElementById('covTitle').textContent = `${CFG.nome} (${CFG.tempoMemo}s Estudo + ${CFG.tempoEvoc}s Teste)`;
  document.getElementById('covDesc').textContent = CFG.descricao;
  document.getElementById('uiClock').textContent = fmtClock(CFG.tempoMemo);
  buildDataset();
}

function startStudy() {
  clearInterval(timerId);
  phase = 'study';
  timeLeft = CFG.tempoMemo;
  document.getElementById('coverArea').style.display = 'none';
  document.getElementById('mainCanvas').style.display = 'block';
  document.getElementById('resBar').style.display = 'none';
  document.getElementById('btnStart').style.display = 'none';
  document.getElementById('btnSkipToTest').style.display = 'inline-block';
  document.getElementById('btnFinish').style.display = 'none';
  document.getElementById('uiPhase').textContent = 'FASE 1 • MEMORIZAÇÃO';
  document.getElementById('uiClock').classList.remove('warn');
  renderStudyView();

  timerId = setInterval(() => {
    timeLeft--;
    const clk = document.getElementById('uiClock');
    clk.textContent = fmtClock(timeLeft);
    if (timeLeft <= 10) clk.classList.add('warn');
    if (timeLeft <= 0) startRecall();
  }, 1000);
}

function renderStudyView() {
  const box = document.getElementById('mainCanvas');
  const sub = CFG.subtipo;

  if (sub === 'mvr_faces') {
    let h = '<div style="font-size:0.78rem;color:#475569;margin-bottom:8px;"><strong>Folha de Memorização:</strong> Observe os traços fisionômicos de todos os rostos abaixo. Não faça anotações externas.</div><div class="pairs-grid">';
    for (let i = 0; i < mvrTargets.length; i += 2) {
      const f1 = mvrTargets[i], f2 = mvrTargets[i+1];
      h += `<div class="pair-box"><div class="pair-hdr">PAR ${String(Math.floor(i/2)+1).padStart(2,'0')}</div><div class="pair-faces">`;
      h += `<div>${drawPortraitSvg(f1.dna, f1.studyPose, 70)}</div>`;
      if (f2) h += `<div>${drawPortraitSvg(f2.dna, f2.studyPose, 70)}</div>`;
      h += `</div></div>`;
    }
    h += '</div>';
    box.innerHTML = h;
    return;
  }

  if (sub === 'tsp_rostos') {
    let h = '<div style="font-size:0.78rem;color:#475569;margin-bottom:8px;"><strong>Quadros de Estudo Fisionômico:</strong> Memorize o rosto associado a cada nome completo.</div><div class="tsp-study-grid">';
    tspStudyCards.forEach(c => {
      h += `<div class="tsp-card">${drawPortraitSvg(c.dna, 0, 74)}<div class="tsp-name">${c.name}</div></div>`;
    });
    h += '</div>';
    box.innerHTML = h;
    return;
  }

  if (sub === 'bgfm_tmr') {
    let h = '<div style="font-size:0.78rem;color:#475569;margin-bottom:8px;"><strong>Prancha de Memorização BGFM-4 TMR:</strong> Grave forma externa, cor e figura interna de cada item abaixo.</div><div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(82px,1fr));gap:10px;">';
    tmrTargets.forEach(sp => {
      h += `<div style="border:1px solid #cbd5e1;border-radius:5px;padding:8px;display:flex;justify-content:center;background:#fff;">${drawTmrSvg(sp, 60)}</div>`;
    });
    box.innerHTML = h + '</div>';
    return;
  }

  if (sub === 'pictorica') {
    const renderZone = (title, items) =>
      `<div class="sector-box"><div class="sector-hdr">${title} (${items.length} elementos)</div><div class="pic-chips">` +
      items.map(x => `<span class="pic-chip">${x}</span>`).join('') + '</div></div>';
    box.innerHTML =
      renderZone('Setor I • Espaço Aéreo e Monitoramento Superior', picTargets.ar) +
      renderZone('Setor II • Solo, Pátio e Perímetro Terrestre', picTargets.solo) +
      renderZone('Setor III • Ambiente Aquático e Suporte Fluvial', picTargets.agua);
    return;
  }

  // Operacional
  box.innerHTML = `
    <div style="font-size:0.8rem; font-weight:700; color:#334155; margin-bottom:8px; text-transform:uppercase;">Quadro Oficial de Passagem de Plantão — Unidade Prisional RN</div>
    <table class="op-table">
      <tr><th>Parâmetro Operacional</th><th>Registro Oficial do Turno</th></tr>
      <tr><td>Chefia de Plantão & Efetivo</td><td><strong>${opData.chefe}</strong> • Efetivo ativo: <strong>${opData.efetivo} policiais</strong></td></tr>
      <tr><td>Canal de Rádio Tático</td><td><strong>${opData.radioCh}</strong></td></tr>
      <tr><td>Escolta Médica Externa</td><td>Viatura <strong>${opData.vtr}</strong> • Saída às <strong>${opData.horEscolta}</strong> • Destino: <strong>${opData.hospital}</strong></td></tr>
      <tr><td>Ocorrência da Revista Matinal</td><td>Apreensão de <strong>${opData.itemApr}</strong> no <strong>${opData.alaOcorr}</strong></td></tr>
      <tr><td>Interdição Estrutural & Malote</td><td><strong>${opData.celIsolada}</strong> interditada • Malote sob lacre <strong>${opData.lacre}</strong></td></tr>
    </table>
  `;
}

function startRecall() {
  clearInterval(timerId);
  phase = 'recall';
  timeLeft = CFG.tempoEvoc;
  document.getElementById('btnSkipToTest').style.display = 'none';
  document.getElementById('btnFinish').style.display = 'inline-block';
  document.getElementById('uiPhase').textContent = 'FASE 2 • RECONHECIMENTO';
  document.getElementById('uiClock').classList.remove('warn');
  document.getElementById('uiClock').textContent = fmtClock(timeLeft);
  renderRecallView();

  timerId = setInterval(() => {
    timeLeft--;
    const clk = document.getElementById('uiClock');
    clk.textContent = fmtClock(timeLeft);
    if (timeLeft <= 15) clk.classList.add('warn');
    if (timeLeft <= 0) finishTest();
  }, 1000);
}

function renderRecallView() {
  const box = document.getElementById('mainCanvas');
  const sub = CFG.subtipo;
  const done = (phase === 'done');

  if (sub === 'mvr_faces') {
    let h = '<div style="font-size:0.78rem;color:#334155;margin-bottom:8px;">Clique para marcar <strong>X</strong> apenas nos rostos que estavam na folha de estudo (lembre-se: a cada 2 erros, 1 acerto é anulado):</div><div class="pairs-grid">';
    for (let i = 0; i < mvrTestFaces.length; i += 2) {
      h += `<div class="pair-box"><div class="pair-hdr">ITEM ${String(Math.floor(i/2)+1).padStart(2,'0')}</div><div class="pair-faces">`;
      for (let k = 0; k < 2; k++) {
        const idx = i + k;
        if (idx >= mvrTestFaces.length) break;
        const f = mvrTestFaces[idx];
        let cls = 'face-slot';
        if (f.marked) cls += ' sel';
        if (done) {
          if (f.marked && f.isTarget) cls += ' cr-hit';
          else if (f.marked && !f.isTarget) cls += ' cr-err';
          else if (!f.marked && f.isTarget) cls += ' cr-omp';
        }
        h += `<div class="${cls}" onclick="toggleMvr(${idx})">${drawPortraitSvg(f.dna, f.testPose, 66)}<div class="mark-circle">${f.marked ? 'X' : ''}</div></div>`;
      }
      h += '</div></div>';
    }
    h += '</div>';
    box.innerHTML = h;
    return;
  }

  if (sub === 'tsp_rostos') {
    let h = '<div class="tsp-test-grid">';
    tspQuestions.forEach((q, qi) => {
      h += `<div class="tsp-qcard">
        <div style="text-align:center;">
          <div style="font-size:0.7rem;font-family:ui-monospace,monospace;font-weight:800;color:#64748b;margin-bottom:2px;">#${String(qi+1).padStart(2,'0')}</div>
          ${drawPortraitSvg(q.dna, q.pose, 68)}
        </div>
        <div class="tsp-qopts">`;
      q.opts.forEach((op, oi) => {
        let cls = 'tsp-opt-btn';
        if (q.userAns === oi) cls += ' sel';
        if (done) {
          if (oi === q.ansIdx) cls += ' ok';
          else if (q.userAns === oi) cls += ' bad';
        }
        h += `<button class="${cls}" onclick="pickTspMem(${qi}, ${oi})">${oi+1}. ${op}</button>`;
      });
      h += '</div></div>';
    });
    h += '</div>';
    box.innerHTML = h;
    return;
  }

  if (sub === 'bgfm_tmr') {
    let h = '<div style="font-size:0.78rem;color:#334155;margin-bottom:8px;">Clique para assinalar APENAS as figuras geométricas coloridas idênticas às mostradas na fase de estudo:</div><div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(84px,1fr));gap:8px;">';
    tmrPool.forEach((it, idx) => {
      let cls = 'face-slot';
      if (it.sel) cls += ' sel';
      if (done) {
        if (it.sel && it.isTarget) cls += ' cr-hit';
        else if (it.sel && !it.isTarget) cls += ' cr-err';
        else if (!it.sel && it.isTarget) cls += ' cr-omp';
      }
      h += `<div class="${cls}" style="border:1px solid #cbd5e1;background:#fff;" onclick="toggleTmr(${idx})">${drawTmrSvg(it.spec, 56)}<div class="mark-circle">${it.sel ? 'X' : ''}</div></div>`;
    });
    box.innerHTML = h + '</div>';
    return;
  }

  if (sub === 'pictorica') {
    let h = '<div style="font-size:0.78rem;color:#334155;margin-bottom:8px;">Selecione apenas os elementos presentes nos 3 setores da prancha (falsos reconhecimentos descontam pontuação):</div><div class="recall-grid">';
    picPool.forEach((it, idx) => {
      let cls = 'rec-item';
      if (it.sel) cls += ' sel';
      if (done) {
        if (it.sel && it.isTarget) cls += ' cr-hit';
        else if (it.sel && !it.isTarget) cls += ' cr-err';
        else if (!it.sel && it.isTarget) cls += ' cr-omp';
      }
      h += `<div class="${cls}" onclick="togglePic(${idx})">${it.name}</div>`;
    });
    h += '</div>';
    box.innerHTML = h;
    return;
  }

  // Operacional
  let h = '';
  opQuestions.forEach((q, qi) => {
    h += `<div style="border-bottom:1px solid #e2e8f0; padding:8px 4px;">
      <div style="font-size:0.84rem; font-weight:700; margin-bottom:6px;">${qi+1}. ${q.stem}</div>
      <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(180px, 1fr)); gap:6px;">`;
    q.opts.forEach((op, oi) => {
      let cls = 'tsp-opt-btn';
      if (q.userAns === oi) cls += ' sel';
      if (done) {
        if (oi === q.ansIdx) cls += ' ok';
        else if (q.userAns === oi) cls += ' bad';
      }
      h += `<button class="${cls}" style="padding:6px 9px;" onclick="pickOp(${qi}, ${oi})">${['A','B','C','D'][oi]}) ${op}</button>`;
    });
    h += '</div></div>';
  });
  box.innerHTML = h;
}

function toggleMvr(idx) {
  if (phase !== 'recall') return;
  mvrTestFaces[idx].marked = !mvrTestFaces[idx].marked;
  renderRecallView();
}
function pickTspMem(qi, oi) {
  if (phase !== 'recall') return;
  tspQuestions[qi].userAns = oi;
  renderRecallView();
}
function toggleTmr(idx) {
  if (phase !== 'recall') return;
  tmrPool[idx].sel = !tmrPool[idx].sel;
  renderRecallView();
}
function togglePic(idx) {
  if (phase !== 'recall') return;
  picPool[idx].sel = !picPool[idx].sel;
  renderRecallView();
}
function pickOp(qi, oi) {
  if (phase !== 'recall') return;
  opQuestions[qi].userAns = oi;
  renderRecallView();
}

function finishTest() {
  if (phase === 'done') return;
  clearInterval(timerId);
  phase = 'done';
  document.getElementById('btnFinish').style.display = 'none';
  document.getElementById('uiPhase').textContent = 'CORRIGIDO';

  let A = 0, E = 0, O = 0, P = 0, maxRef = 1;
  const sub = CFG.subtipo;

  if (sub === 'mvr_faces') {
    mvrTestFaces.forEach(f => {
      if (f.marked && f.isTarget) A++;
      else if (f.marked && !f.isTarget) E++;
      else if (!f.marked && f.isTarget) O++;
    });
    // Regra oficial do caderno de Memória de Faces: a cada 2 erros, anula-se 1 acerto
    P = Math.max(0, A - Math.floor(E / 2));
    maxRef = mvrTargets.length;
  } else if (sub === 'tsp_rostos') {
    tspQuestions.forEach(q => {
      if (q.userAns === null) O++;
      else if (q.userAns === q.ansIdx) A++;
      else E++;
    });
    P = A;
    maxRef = tspQuestions.length;
  } else if (sub === 'bgfm_tmr') {
    tmrPool.forEach(it => {
      if (it.sel && it.isTarget) A++;
      else if (it.sel && !it.isTarget) E++;
      else if (!it.sel && it.isTarget) O++;
    });
    P = Math.max(0, A - E);
    maxRef = tmrTargets.length;
  } else if (sub === 'pictorica') {
    picPool.forEach(it => {
      if (it.sel && it.isTarget) A++;
      else if (it.sel && !it.isTarget) E++;
      else if (!it.sel && it.isTarget) O++;
    });
    P = Math.max(0, A - E);
    maxRef = picPool.filter(x => x.isTarget).length;
  } else {
    opQuestions.forEach(q => {
      if (q.userAns === null) O++;
      else if (q.userAns === q.ansIdx) A++;
      else E++;
    });
    P = A;
    maxRef = opQuestions.length;
  }

  const ratio = P / Math.max(1, maxRef);
  const tab = [[0.20,5],[0.32,15],[0.42,25],[0.48,30],[0.56,45],[0.64,55],[0.72,70],[0.80,82],[0.88,92],[0.95,98]];
  let pct = 1;
  for (const [lim, pv] of tab) if (ratio >= lim) pct = pv;
  const apto = pct >= CFG.cortePercentil;

  renderRecallView();

  document.getElementById('resBar').style.display = 'block';
  document.getElementById('resText').textContent = `${CFG.sigla}: Acertos=${A} | Erros=${E} | Omissões=${O} | Pontuação Líquida=${P}/${maxRef}`;
  const b = document.getElementById('resBadge');
  b.textContent = apto ? `APTO • P${pct}` : `ABAIXO DO CORTE • P${pct}`;
  b.style.background = apto ? '#065f46' : '#991b1b';
  b.style.color = '#ffffff';

  const proto = `PSICO|MEMORIA|${sub.toUpperCase()}|NOME=${CFG.sigla}|CAT=MEMORIA|A=${A}|E=${E}|O=${O}|P=${P}|PCT=${pct}|QOK=1|DET=Liquido ${P}/${maxRef} (A=${A} E=${E})`;
  document.getElementById('protoOut').value = proto;
  const pb = document.querySelector('.proto-bar');
  if (pb) pb.style.display = CFG.modoBateria ? 'flex' : 'none';
  try {
    const KEY = 'pprn_psico_auto_hist_v2';
    const arr = JSON.parse(localStorage.getItem(KEY) || '[]');
    arr.push({
      data: new Date().toLocaleString('pt-BR', {day:'2-digit',month:'2-digit',hour:'2-digit',minute:'2-digit'}),
      sigla: CFG.sigla, cat: 'MEMORIA', P, pct, apto, det: `Liquido ${P}/${maxRef} (A=${A} E=${E})`
    });
    localStorage.setItem(KEY, JSON.stringify(arr.slice(-100)));
  } catch(e) {}
}

function copyCode(btn) {
  const el = document.getElementById('protoOut');
  el.select();
  navigator.clipboard.writeText(el.value);
  const old = btn.textContent;
  btn.textContent = 'Copiado!';
  setTimeout(() => btn.textContent = old, 1400);
}

function newSeed() {
  clearInterval(timerId);
  phase = 'idle';
  seedVal = (seedVal + 8191) % 2147483647;
  document.getElementById('coverArea').style.display = 'block';
  document.getElementById('mainCanvas').style.display = 'none';
  document.getElementById('resBar').style.display = 'none';
  document.getElementById('btnStart').style.display = 'inline-block';
  document.getElementById('btnSkipToTest').style.display = 'none';
  document.getElementById('btnFinish').style.display = 'none';
  document.getElementById('uiPhase').textContent = 'AGUARDANDO';
  document.getElementById('uiClock').classList.remove('warn');
  initUI();
}

initUI();
</script>
</body>
</html>"""

    html_app = html_template.replace("__CFG_JSON__", cfg_js)
    components.html(html_app, height=660, scrolling=True)
    render_barra_sincronizacao(
        key_prefix=key_prefix,
        tipo_esperado="MEMORIA",
        corte_percentil=corte_percentil,
        modo_bateria=modo_bateria,
        on_registro_callback=on_registro_callback,
    )
