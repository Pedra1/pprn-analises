"""
Motor HTML5 / JS para Testes Cronometrados de Memória (Tabela 15.1 — MEMÓRIA):
1. Memória Visual Pictórica Categorizada (Exposição bloqueada de 60s -> Evocação de 120s
   em 3 zonas espaciais: Ar/Monitoramento, Terra/Pátio e Água/Suporte — mecânica inspirada
   na literatura de memória pictórica e reconhecimento visual, penalizando falsos reconhecimentos).
2. Memória Operacional Policial Penal (Quadro de Plantão Penitenciário: galerias, viaturas,
   prontuários, horários e ocorrências — Exposição cronometrada -> Questionário objetivo).
"""

import json
import streamlit as st
import streamlit.components.v1 as components
from src.psicotecnico.testes.atencao_html import parse_protocolo_psico


SUBTIPOS_MEMORIA_INFO = {
    "pictorica": {
        "nome": "Memória Visual Categorizada (Exposição + Reconhecimento)",
        "sigla": "MEM-V",
        "tempo_memo": 60,
        "tempo_evoc": 120,
        "qtd_padrao": 36,
        "descricao": (
            "Observe atentamente o painel dividido em 3 setores espaciais durante o tempo de memorização "
            "(sem anotar nada!). Assim que o cronômetro zerar, o painel desaparecerá automaticamente "
            "e você terá o tempo de evocação para assinalar APENAS os itens que estavam presentes, "
            "evitando os distratores falsos."
        ),
    },
    "operacional": {
        "nome": "Memória Operacional de Plantão Policial Penal",
        "sigla": "MEM-OP",
        "tempo_memo": 60,
        "tempo_evoc": 120,
        "qtd_padrao": 10,
        "descricao": (
            "Memorize os dados críticos do Quadro de Passagem de Plantão Penitenciário "
            "(alas/pavilhões, prefixos de escolta, horários, itens apreendidos e alertas de segurança). "
            "Quando o quadro fechar, responda às questões objetivas de evocação."
        ),
    },
}


def render_simulador_memoria(
    subtipo: str = "pictorica",
    tempo_memo_seg: int = 60,
    tempo_evoc_seg: int = 120,
    qtd_itens: int = 36,
    corte_percentil: int = 30,
    seed: int = 20270117,
    key_prefix: str = "mem_solo",
    modo_bateria: bool = False,
    on_registro_callback=None,
):
    """Renderiza o simulador cronometrado de Memória Visual ou Operacional."""
    info = SUBTIPOS_MEMORIA_INFO.get(subtipo, SUBTIPOS_MEMORIA_INFO["pictorica"])
    cfg_json = json.dumps({
        "subtipo": subtipo,
        "nome": info["nome"],
        "sigla": info["sigla"],
        "descricao": info["descricao"],
        "tempoMemo": int(tempo_memo_seg),
        "tempoEvoc": int(tempo_evoc_seg),
        "qtdItens": int(qtd_itens),
        "cortePercentil": int(corte_percentil),
        "seed": int(seed),
    })

    html_code = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
  * {{ box-sizing: border-box; font-family: system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif; }}
  body {{ margin: 0; padding: 8px; background: #f8f9fa; color: #212529; user-select: none; }}
  .shell {{
    background: #ffffff; border: 1px solid #dee2e6; border-top: 4px solid #6f42c1;
    border-radius: 10px; padding: 16px; box-shadow: 0 2px 8px rgba(0,0,0,0.06);
  }}
  .top-bar {{
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center;
    gap: 10px; padding-bottom: 12px; border-bottom: 1px solid #e9ecef; margin-bottom: 12px;
  }}
  .badge-purple {{
    display: inline-block; background: #f3f0ff; color: #5f3dc4; border: 1px solid #d0bfff;
    font-size: 0.74rem; font-weight: 700; padding: 3px 10px; border-radius: 50px; text-transform: uppercase;
  }}
  .timer-box {{
    font-size: 1.5rem; font-weight: 800; font-variant-numeric: tabular-nums;
    padding: 6px 16px; border-radius: 8px; background: #f3f0ff; color: #5f3dc4; border: 2px solid #b197fc;
    min-width: 145px; text-align: center;
  }}
  .btn {{
    cursor: pointer; border: none; border-radius: 6px; font-weight: 700;
    padding: 9px 16px; font-size: 0.9rem; transition: all 0.15s;
  }}
  .btn-purple {{ background: #6f42c1; color: #fff; }}
  .btn-purple:hover {{ background: #59359a; }}
  .btn-primary {{ background: #0d6efd; color: #fff; }}
  .btn-danger {{ background: #dc3545; color: #fff; }}
  .btn-outline {{ background: #fff; color: #212529; border: 1px solid #ced4da; }}

  .zone-board {{ display: grid; grid-template-columns: 1fr; gap: 10px; }}
  .zone-card {{ border-radius: 8px; padding: 10px 12px; border: 1px solid #dee2e6; }}
  .zone-air {{ background: #eef7ff; border-color: #b6d4fe; }}
  .zone-land {{ background: #f4fce3; border-color: #c0eb75; }}
  .zone-water {{ background: #e6fcf5; border-color: #96f2d7; }}
  .zone-title {{ font-size: 0.8rem; font-weight: 800; text-transform: uppercase; margin-bottom: 8px; color: #343a40; }}
  .items-flex {{ display: flex; flex-wrap: wrap; gap: 8px; }}
  .stim-pill {{
    background: #ffffff; border: 1px solid rgba(0,0,0,0.12); border-radius: 8px;
    padding: 6px 10px; display: flex; align-items: center; gap: 6px;
    font-size: 0.88rem; font-weight: 600; box-shadow: 0 1px 2px rgba(0,0,0,0.04);
  }}
  .recall-grid {{
    display: grid; grid-template-columns: repeat(auto-fill, minmax(165px, 1fr)); gap: 7px;
    max-height: 450px; overflow-y: auto; padding: 6px; border: 1px solid #dee2e6; border-radius: 8px;
  }}
  .recall-opt {{
    padding: 8px 10px; border: 1px solid #dee2e6; border-radius: 7px; background: #fff;
    cursor: pointer; display: flex; align-items: center; gap: 7px; font-size: 0.86rem; font-weight: 600;
  }}
  .recall-opt:hover {{ background: #f8f9fa; }}
  .recall-opt.selected {{ background: #e7f1ff; border: 2px solid #0d6efd; color: #084298; }}
  .recall-opt.hit {{ background: #d1e7dd !important; border: 2px solid #198754 !important; }}
  .recall-opt.false-pos {{ background: #f8d7da !important; border: 2px solid #dc3545 !important; }}
  .recall-opt.missed {{ background: #fff3cd !important; border: 2px dashed #fd7e14 !important; }}

  .op-table {{ width: 100%; border-collapse: collapse; font-size: 0.88rem; margin-top: 6px; }}
  .op-table th, .op-table td {{ border: 1px solid #dee2e6; padding: 8px 10px; text-align: left; }}
  .op-table th {{ background: #f1f3f5; font-weight: 700; }}
  .q-card {{
    background: #f8f9fa; border: 1px solid #dee2e6; border-radius: 8px;
    padding: 10px 12px; margin-bottom: 8px;
  }}
  .q-opts {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 6px; margin-top: 6px; }}
  .q-btn {{
    text-align: left; padding: 7px 10px; border: 1px solid #ced4da; border-radius: 6px;
    background: #fff; cursor: pointer; font-size: 0.85rem; font-weight: 600;
  }}
  .q-btn.active {{ background: #6f42c1; color: #fff; border-color: #6f42c1; }}
  .kpi-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(120px, 1fr)); gap: 10px; margin: 12px 0; }}
  .kpi-card {{ background: #fff; border: 1px solid #dee2e6; border-radius: 8px; padding: 10px; text-align: center; }}
  .kpi-lbl {{ font-size: 0.72rem; text-transform: uppercase; font-weight: 700; color: #6c757d; }}
  .kpi-val {{ font-size: 1.4rem; font-weight: 800; margin-top: 2px; }}
  .proto-bar {{
    display: flex; flex-wrap: wrap; gap: 8px; align-items: center;
    background: #f3f0ff; border: 1px solid #d0bfff; border-radius: 8px; padding: 10px 12px; margin-top: 10px;
  }}
  .proto-input {{
    flex: 1; min-width: 200px; padding: 7px 10px; border: 1px solid #b197fc;
    border-radius: 5px; font-family: monospace; font-size: 0.84rem; background: #fff; color: #5f3dc4; font-weight: 700;
  }}
</style>
</head>
<body>
<div class="shell">
  <div class="top-bar">
    <div>
      <span class="badge-purple" id="phaseBadge">MEMÓRIA • DUPLA FASE CRONOMETRADA</span>
      <h3 style="margin: 5px 0 2px 0; font-size: 1.16rem;" id="memTitle"></h3>
      <div style="font-size: 0.82rem; color: #6c757d;" id="memSubtitle"></div>
    </div>
    <div class="timer-box" id="timerBox">00:00</div>
  </div>

  <div id="setupDiv">
    <div style="background:#f8f9fa; border-left:4px solid #6f42c1; padding:12px 15px; border-radius:6px; margin-bottom:14px; font-size:0.9rem; line-height:1.55;">
      <strong>🧠 Regra Oficial de Execução (Proibido usar papel ou celular):</strong><br>
      <span id="memDesc"></span><br>
      • <strong>Estratégia recomendada:</strong> Agrupe mentalmente os estímulos por setor/categoria e crie associações visuais.<br>
      • <strong>Pontuação com controle de chute:</strong> Nos testes de reconhecimento visual, marcar itens que <em>não</em> estavam na prancha gera desconto por falso reconhecimento (<code>Pontos = Acertos − Falsos Positivos</code>).
    </div>
    <div style="display:flex; gap:10px; flex-wrap:wrap;">
      <button class="btn btn-purple" onclick="startMemorization()" style="font-size:1rem; padding:11px 22px;">
        👁️ INICIAR FASE 1: MEMORIZAÇÃO ({tempo_memo_seg}s)
      </button>
      <button class="btn btn-outline" onclick="newSeed()">🔄 Sortear Novo Painel</button>
    </div>
  </div>

  <div id="memoDiv" style="display:none;"></div>
  <div id="evocDiv" style="display:none;"></div>
  <div id="resDiv" style="display:none; background:#f8f9fa; border:2px solid #dee2e6; border-radius:10px; padding:16px; margin-top:12px;"></div>
</div>

<script>
const CFG = {cfg_json};
let seed = CFG.seed;
function mulberry32(a) {{
  return function() {{
    var t = a += 0x6D2B79F5;
    t = Math.imul(t ^ t >>> 15, t | 1);
    t ^= t + Math.imul(t ^ t >>> 7, t | 61);
    return ((t ^ t >>> 14) >>> 0) / 4294967296;
  }}
}}

// Banco Pictórico Categorizado (96 itens concretos distintos: 32 Ar/Alto, 32 Terra/Pátio, 32 Água/Suporte)
const BANK_AIR = [
  ["🚁","Helicóptero"],["🦅","Águia"],["🛰️","Satélite"],["🎈","Balão"],["✈️","Avião"],["🦉","Coruja"],
  ["🪁","Pipa"],["☁️","Nuvem"],["🌙","Lua Crescente"],["☀️","Sol"],["⚡","Raio"],["🦜","Papagaio"],
  ["🦇","Morcego"],["🕊️","Pomba"],["🚀","Foguete"],["🛸","Drone"],["🌈","Arco-íris"],["⭐","Estrela"],
  ["🔭","Luneta"],["📡","Antena"],["🪂","Paraquedas"],["🐝","Abelha"],["🦋","Borboleta"],["🌩️","Tempestade"]
];
const BANK_LAND = [
  ["🚓","Viatura"],["🐕","Cão Policial"],["🔑","Molho de Chaves"],["🛡️","Escudo"],["🔦","Lanterna"],["📻","Rádio HT"],
  ["🔒","Cadeado"],["🚒","Caminhão"],["🏍️","Motocicleta"],["🚲","Bicicleta"],["🌳","Árvore"],["🏠","Guarita"],
  ["🧱","Muralha"],["🪑","Cadeira"],["📚","Livros"],["⏰","Relógio"],["🧭","Bússola"],["🧰","Maleta"],
  ["🪓","Machado"],["🪜","Escada"],["🧯","Extintor"],["📷","Câmera"],["🔔","Sino"],["🚧","Barreira"],
  ["🐎","Cavalo"],["🐈","Gato"],["🎒","Mochila"],["🕶️","Óculos"],["🧤","Luvas"],["⛑️","Capacete"]
];
const BANK_WATER = [
  ["⚓","Âncora"],["🚤","Lancha"],["⛵","Veleiro"],["🛟","Boia"],["🐟","Peixe"],["🦈","Tubarão"],
  ["🐢","Tartaruga"],["🦀","Caranguejo"],["🐙","Polvo"],["🐬","Golfinho"],["🐳","Baleia"],["🛶","Canoa"],
  ["🌉","Ponte"],["🏝️","Ilha"],["🪣","Balde"],["🚰","Torneira"],["🧊","Cubo de Gelo"],["🤿","Máscara Mergulho"],
  ["🪝","Anzol"],["🐚","Concha"],["🦆","Pato"],["🦢","Cisne"],["🐸","Sapo"],["🐊","Jacaré"]
];

let timerInt = null;
let selectedTargets = [];
let recallPool = [];
let userSelectedSet = new Set();
let opQuestions = [];

document.getElementById("memTitle").textContent = CFG.nome;
document.getElementById("memDesc").textContent = CFG.descricao;
document.getElementById("memSubtitle").textContent =
  `Exposição: ${{CFG.tempoMemo}}s • Evocação: ${{CFG.tempoEvoc}}s • Corte: Percentil ${{CFG.cortePercentil}}`;
document.getElementById("timerBox").textContent = `MEMO ${{CFG.tempoMemo}}s`;

function newSeed() {{
  seed = Math.floor(Math.random() * 89999999) + 10000000;
  document.getElementById("resDiv").style.display = "none";
}}

function shuffle(arr, rng) {{
  const a = [...arr];
  for (let i = a.length - 1; i > 0; i--) {{
    const j = Math.floor(rng() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }}
  return a;
}}

function startMemorization() {{
  const rng = mulberry32(seed);
  document.getElementById("setupDiv").style.display = "none";
  document.getElementById("resDiv").style.display = "none";
  document.getElementById("evocDiv").style.display = "none";
  const memoDiv = document.getElementById("memoDiv");
  memoDiv.style.display = "block";
  userSelectedSet = new Set();

  if (CFG.subtipo === "pictorica") {{
    const totalT = Math.min(48, Math.max(18, CFG.qtdItens));
    const perZone = Math.floor(totalT / 3);
    const rem = totalT - perZone * 3;
    const sAir = shuffle(BANK_AIR, rng);
    const sLand = shuffle(BANK_LAND, rng);
    const sWater = shuffle(BANK_WATER, rng);

    const tAir = sAir.slice(0, perZone);
    const tLand = sLand.slice(0, perZone + rem);
    const tWater = sWater.slice(0, perZone);

    const dAir = sAir.slice(perZone, perZone + Math.ceil(perZone * 0.65));
    const dLand = sLand.slice(perZone + rem, perZone + rem + Math.ceil((perZone + rem) * 0.65));
    const dWater = sWater.slice(perZone, perZone + Math.ceil(perZone * 0.65));

    selectedTargets = [...tAir, ...tLand, ...tWater].map(x => x[1]);
    const distractors = [...dAir, ...dLand, ...dWater];
    recallPool = shuffle([
      ...[...tAir, ...tLand, ...tWater].map(x => ({{ icon: x[0], label: x[1], isTarget: true }})),
      ...distractors.map(x => ({{ icon: x[0], label: x[1], isTarget: false }}))
    ], rng);

    memoDiv.innerHTML = `
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">
        <strong style="color:#5f3dc4;">👁️ FASE 1: Memorize os ${{selectedTargets.length}} elementos distribuídos nos 3 setores abaixo!</strong>
        <button class="btn btn-outline" onclick="startRecallPhase()" style="padding:5px 12px; font-size:0.8rem;">Avançar p/ Evocação →</button>
      </div>
      <div class="zone-board">
        <div class="zone-card zone-air">
          <div class="zone-title">☁️ Setor Superior (Ar / Monitoramento Aéreo — ${{tAir.length}} itens)</div>
          <div class="items-flex">${{tAir.map(x => `<div class="stim-pill"><span>${{x[0]}}</span><span>${{x[1]}}</span></div>`).join("")}}</div>
        </div>
        <div class="zone-card zone-land">
          <div class="zone-title">🛡️ Setor Central (Solo / Pátio & Equipamentos — ${{tLand.length}} itens)</div>
          <div class="items-flex">${{tLand.map(x => `<div class="stim-pill"><span>${{x[0]}}</span><span>${{x[1]}}</span></div>`).join("")}}</div>
        </div>
        <div class="zone-card zone-water">
          <div class="zone-title">⚓ Setor Inferior (Água / Suporte Fluvial — ${{tWater.length}} itens)</div>
          <div class="items-flex">${{tWater.map(x => `<div class="stim-pill"><span>${{x[0]}}</span><span>${{x[1]}}</span></div>`).join("")}}</div>
        </div>
      </div>
    `;
  }} else {{
    // Memória Operacional Policial Penal (gerada algoritmicamente por seed)
    const pavs = shuffle(["Pavilhão Alfa", "Pavilhão Bravo", "Pavilhão Charlie", "Pavilhão Delta", "Ala de Triagem", "Enfermaria Central"], rng);
    const vtrs = shuffle(["VTR-401", "VTR-208", "VTR-519", "VTR-312", "ESC-704", "ESC-115"], rng);
    const chefes = shuffle(["Insp. Medeiros", "Insp. Moura", "Ag. Fernandes", "Ag. Bezerra", "Insp. Dantas", "Ag. Queiroz"], rng);
    const horas = shuffle(["06h15", "07h40", "09h20", "11h05", "14h30", "16h50"], rng);
    const itensApr = shuffle(["1 celular + 2 chips", "estilete artesanal", "corda trançada (teresa)", "anotação cifrada", "carregador improvisado", "chave micha metálica"], rng);
    const efetivos = shuffle(["14 internos", "18 internos", "22 internos", "09 internos", "26 internos", "12 internos"], rng);

    const rows = [0, 1, 2, 3].map(i => ({{
      pav: pavs[i], vtr: vtrs[i], chefe: chefes[i], hora: horas[i], item: itensApr[i], efetivo: efetivos[i]
    }}));
    const codigoAlerta = `RN-${{100 + Math.floor(rng()*899)}}-${{["AZUL","ÂMBAR","LARANJA","VERMELHO"][Math.floor(rng()*4)]}}`;
    const postoMuralha = `Guarita 0${{2 + Math.floor(rng()*6)}} (Setor ${{["Norte","Sul","Leste","Oeste"][Math.floor(rng()*4)]}})`;

    memoDiv.innerHTML = `
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">
        <strong style="color:#5f3dc4;">📋 QUADRO DE PASSAGEM DE PLANTÃO PENITENCIÁRIO (Memorize todos os detalhes!):</strong>
        <button class="btn btn-outline" onclick="startRecallPhase()" style="padding:5px 12px; font-size:0.8rem;">Ir p/ Perguntas →</button>
      </div>
      <div style="background:#fff3cd; border:1px solid #ffecb5; padding:8px 12px; border-radius:6px; margin-bottom:8px; font-size:0.9rem;">
        <strong>🚨 Código Tático do Turno:</strong> <code>${{codigoAlerta}}</code> &nbsp;|&nbsp;
        <strong>🔭 Reforço Prioritário de Muralha:</strong> <strong>${{postoMuralha}}</strong>
      </div>
      <table class="op-table">
        <thead><tr><th>Setor / Pavilhão</th><th>Prefixo Escolta</th><th>Responsável</th><th>Horário Revista</th><th>Movimentação</th><th>Ocorrência / Apreensão</th></tr></thead>
        <tbody>
          ${{rows.map(r => `<tr><td><strong>${{r.pav}}</strong></td><td><code>${{r.vtr}}</code></td><td>${{r.chefe}}</td><td>${{r.hora}}</td><td>${{r.efetivo}}</td><td>${{r.item}}</td></tr>`).join("")}}
        </tbody>
      </table>
    `;

    // Gerar 10 perguntas objetivas verificáveis
    opQuestions = [
      {{ q: `Qual era o Código Tático do Turno informado no cabeçalho?`, ans: codigoAlerta, opts: shuffle([codigoAlerta, codigoAlerta.replace(/\\d+/, String(100+Math.floor(rng()*899))), `RN-${{200+Math.floor(rng()*700)}}-VERDE`, `RN-${{300+Math.floor(rng()*600)}}-PRETO`], rng) }},
      {{ q: `Qual posto recebeu Reforço Prioritário de Muralha?`, ans: postoMuralha, opts: shuffle([postoMuralha, "Guarita 01 (Portão Principal)", "Guarita 09 (Pátio Externo)", "Guarita 05 (Subsolo)"], rng) }},
      {{ q: `Qual prefixo de escolta estava alocado no ${{rows[0].pav}}?`, ans: rows[0].vtr, opts: shuffle([rows[0].vtr, rows[1].vtr, rows[2].vtr, vtrs[4]], rng) }},
      {{ q: `O que foi apreendido/registrado durante a revista em ${{rows[1].pav}}?`, ans: rows[1].item, opts: shuffle([rows[1].item, rows[0].item, rows[2].item, itensApr[4]], rng) }},
      {{ q: `Quem era o responsável designado para ${{rows[2].pav}}?`, ans: rows[2].chefe, opts: shuffle([rows[2].chefe, rows[0].chefe, rows[3].chefe, chefes[4]], rng) }},
      {{ q: `Qual foi o horário exato da revista em ${{rows[3].pav}}?`, ans: rows[3].hora, opts: shuffle([rows[3].hora, rows[1].hora, rows[2].hora, horas[4]], rng) }},
      {{ q: `Qual setor registrou movimentação de ${{rows[2].efetivo}}?`, ans: rows[2].pav, opts: shuffle([rows[2].pav, rows[0].pav, rows[1].pav, rows[3].pav], rng) }},
      {{ q: `A ocorrência "${{rows[0].item}}" aconteceu em qual horário?`, ans: rows[0].hora, opts: shuffle([rows[0].hora, rows[1].hora, rows[2].hora, rows[3].hora], rng) }},
      {{ q: `Qual viatura/escolta estava sob responsabilidade de ${{rows[1].chefe}}?`, ans: rows[1].vtr, opts: shuffle([rows[1].vtr, rows[0].vtr, rows[3].vtr, vtrs[5]], rng) }},
      {{ q: `Quantos internos foram movimentados no setor atendido pela ${{rows[3].vtr}}?`, ans: rows[3].efetivo, opts: shuffle([rows[3].efetivo, rows[0].efetivo, rows[1].efetivo, efetivos[4]], rng) }}
    ].map((item, idx) => ({{ ...item, idx, chosen: null }}));
  }}

  let rem = CFG.tempoMemo;
  const tb = document.getElementById("timerBox");
  document.getElementById("phaseBadge").textContent = "FASE 1 DE 2 • MEMORIZAÇÃO ATIVA";
  tb.textContent = `MEMO ${{rem}}s`;
  if (timerInt) clearInterval(timerInt);
  const t0 = Date.now();
  timerInt = setInterval(() => {{
    rem = Math.max(0, CFG.tempoMemo - Math.floor((Date.now() - t0) / 1000));
    tb.textContent = `MEMO ${{rem}}s`;
    if (rem <= 0) {{
      startRecallPhase();
    }}
  }}, 200);
}}

function startRecallPhase() {{
  if (timerInt) clearInterval(timerInt);
  // Remove completamente o estímulo do DOM (impossível colar inspecionando!)
  const memoDiv = document.getElementById("memoDiv");
  memoDiv.innerHTML = "";
  memoDiv.style.display = "none";

  const evocDiv = document.getElementById("evocDiv");
  evocDiv.style.display = "block";
  document.getElementById("phaseBadge").textContent = "FASE 2 DE 2 • EVOCAÇÃO / RECONHECIMENTO";

  if (CFG.subtipo === "pictorica") {{
    evocDiv.innerHTML = `
      <div style="display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:8px; margin-bottom:10px;">
        <div>
          <strong>✍️ Folha de Evocação: Clique APENAS nos itens que estavam presentes no painel!</strong>
          <div style="font-size:0.8rem; color:#6c757d;">Selecionados: <span id="selCount">0</span> (Total real no painel: ${{selectedTargets.length}} itens)</div>
        </div>
        <button class="btn btn-danger" id="btnEndEvoc" onclick="finishMemoryExam()">⏹️ Finalizar Evocação</button>
      </div>
      <div class="recall-grid" id="recallGrid"></div>
    `;
    const rg = document.getElementById("recallGrid");
    recallPool.forEach((it, idx) => {{
      const d = document.createElement("div");
      d.className = "recall-opt";
      d.id = `ropt_${{idx}}`;
      d.innerHTML = `<span>${{it.icon}}</span><span>${{it.label}}</span>`;
      d.onclick = () => {{
        if (d.dataset.locked === "1") return;
        if (userSelectedSet.has(idx)) {{ userSelectedSet.delete(idx); d.classList.remove("selected"); }}
        else {{ userSelectedSet.add(idx); d.classList.add("selected"); }}
        document.getElementById("selCount").textContent = userSelectedSet.size;
      }};
      rg.appendChild(d);
    }});
  }} else {{
    evocDiv.innerHTML = `
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
        <strong>✍️ Responda com base no Quadro de Plantão memorizado:</strong>
        <button class="btn btn-danger" id="btnEndEvoc" onclick="finishMemoryExam()">⏹️ Entregar Respostas</button>
      </div>
      <div id="opQList"></div>
    `;
    const ql = document.getElementById("opQList");
    opQuestions.forEach((q) => {{
      const qc = document.createElement("div");
      qc.className = "q-card";
      qc.id = `qcard_${{q.idx}}`;
      qc.innerHTML = `<div style="font-weight:700; font-size:0.9rem;">${{q.idx+1}}. ${{q.q}}</div><div class="q-opts" id="qopts_${{q.idx}}"></div>`;
      ql.appendChild(qc);
      const qo = document.getElementById(`qopts_${{q.idx}}`);
      q.opts.forEach((opt) => {{
        const b = document.createElement("button");
        b.className = "q-btn";
        b.textContent = opt;
        b.onclick = () => {{
          if (qc.dataset.locked === "1") return;
          q.chosen = opt;
          Array.from(qo.children).forEach(ch => ch.classList.remove("active"));
          b.classList.add("active");
        }};
        qo.appendChild(b);
      }});
    }});
  }}

  let rem = CFG.tempoEvoc;
  const tb = document.getElementById("timerBox");
  tb.textContent = `EVOC ${{rem}}s`;
  const t0 = Date.now();
  timerInt = setInterval(() => {{
    rem = Math.max(0, CFG.tempoEvoc - Math.floor((Date.now() - t0) / 1000));
    tb.textContent = `EVOC ${{rem}}s`;
    if (rem <= 0) {{
      finishMemoryExam();
    }}
  }}, 200);
}}

function finishMemoryExam() {{
  if (timerInt) clearInterval(timerInt);
  const btn = document.getElementById("btnEndEvoc");
  if (btn) btn.style.display = "none";

  let A = 0, E = 0, O = 0, P = 0, totalTargets = 0;

  if (CFG.subtipo === "pictorica") {{
    totalTargets = selectedTargets.length;
    recallPool.forEach((it, idx) => {{
      const el = document.getElementById(`ropt_${{idx}}`);
      el.dataset.locked = "1";
      const marked = userSelectedSet.has(idx);
      if (marked && it.isTarget) {{ A++; el.classList.add("hit"); }}
      else if (marked && !it.isTarget) {{ E++; el.classList.add("false-pos"); }}
      else if (!marked && it.isTarget) {{ O++; el.classList.add("missed"); }}
    }});
    P = Math.max(0, A - E);
  }} else {{
    totalTargets = opQuestions.length;
    opQuestions.forEach((q) => {{
      const qc = document.getElementById(`qcard_${{q.idx}}`);
      qc.dataset.locked = "1";
      if (q.chosen === null) {{
        O++;
        qc.style.borderColor = "#fd7e14";
        qc.style.background = "#fff3cd";
      }} else if (q.chosen === q.ans) {{
        A++;
        qc.style.borderColor = "#198754";
        qc.style.background = "#d1e7dd";
      }} else {{
        E++;
        qc.style.borderColor = "#dc3545";
        qc.style.background = "#f8d7da";
      }}
      const gab = document.createElement("div");
      gab.style.fontSize = "0.8rem";
      gab.style.marginTop = "5px";
      gab.innerHTML = `<strong>Gabarito:</strong> ${{q.ans}}`;
      qc.appendChild(gab);
    }});
    P = A;
  }}

  const ratio = P / Math.max(1, totalTargets);
  const tbl = [[0.20,10],[0.35,20],[0.45,30],[0.55,45],[0.64,60],[0.72,70],[0.80,80],[0.88,90],[0.95,98]];
  let pct = 5;
  for (const [lim, pv] of tbl) {{ if (ratio >= lim) pct = pv; }}
  const apto = pct >= CFG.cortePercentil;
  const proto = `PSICO|MEMORIA|${{CFG.subtipo}}|A=${{A}}|E=${{E}}|O=${{O}}|P=${{P}}|PCT=${{pct}}|APTO=${{apto?1:0}}`;

  const resDiv = document.getElementById("resDiv");
  resDiv.style.display = "block";
  resDiv.innerHTML = `
    <div style="display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:8px;">
      <strong style="font-size:1.08rem;">🧠 Resultado da Prova de Memória (${{CFG.sigla}})</strong>
      <span style="background:${{apto?'#198754':'#dc3545'}}; color:#fff; padding:4px 12px; border-radius:50px; font-weight:800; font-size:0.85rem;">
        ${{apto ? `✅ APTO NO SIMULADO (P${{pct}})` : `⚠️ ABAIXO DO CORTE (P${{pct}} < P${{CFG.cortePercentil}})`}}
      </span>
    </div>
    <div class="kpi-grid">
      <div class="kpi-card"><div class="kpi-lbl">Recordados (A)</div><div class="kpi-val" style="color:#198754;">${{A}}/${{totalTargets}}</div></div>
      <div class="kpi-card"><div class="kpi-lbl">Falsos / Erros (E)</div><div class="kpi-val" style="color:#dc3545;">${{E}}</div></div>
      <div class="kpi-card"><div class="kpi-lbl">Esquecidos (O)</div><div class="kpi-val" style="color:#fd7e14;">${{O}}</div></div>
      <div class="kpi-card"><div class="kpi-lbl">Escore Líquido</div><div class="kpi-val" style="color:#0d6efd;">${{P}}</div></div>
      <div class="kpi-card"><div class="kpi-lbl">Percentil</div><div class="kpi-val" style="color:#6f42c1;">P${{pct}}</div></div>
    </div>
    <div class="proto-bar">
      <span style="font-size:0.83rem; font-weight:700;">📋 Código para salvar no Boletim:</span>
      <input class="proto-input" id="memProtoOut" value="${{proto}}" readonly onclick="this.select()"/>
      <button class="btn btn-purple" onclick="copyMemProto()">📋 Copiar Resultado</button>
      <button class="btn btn-outline" onclick="resetMem()">🔁 Novo Painel</button>
    </div>
    <div id="memCopyMsg" style="font-size:0.8rem; color:#198754; font-weight:700; margin-top:4px;"></div>
  `;
  resDiv.scrollIntoView({{ behavior: "smooth", block: "nearest" }});
}}

function copyMemProto() {{
  const inp = document.getElementById("memProtoOut");
  inp.select();
  navigator.clipboard.writeText(inp.value).catch(() => document.execCommand("copy"));
  document.getElementById("memCopyMsg").textContent = "✅ Código copiado! Cole abaixo para registrar no Boletim/Bateria.";
}}

function resetMem() {{
  newSeed();
  document.getElementById("evocDiv").style.display = "none";
  document.getElementById("resDiv").style.display = "none";
  document.getElementById("setupDiv").style.display = "block";
}}
</script>
</body>
</html>"""

    components.html(html_code, height=740, scrolling=True)

    c1, c2 = st.columns([3, 1])
    with c1:
        proto_str = st.text_input(
            "Código de Protocolo de Memória",
            placeholder="Cole aqui o código copiado (Ex: PSICO|MEMORIA|pictorica|A=26|E=1|...)",
            key=f"{key_prefix}_proto_in",
            label_visibility="collapsed",
        )
    with c2:
        btn_label = "💾 Salvar e Avançar →" if modo_bateria else "💾 Salvar no Histórico"
        if st.button(btn_label, key=f"{key_prefix}_btn_save", type="primary", width="stretch"):
            parsed = parse_protocolo_psico(proto_str)
            if parsed and parsed.get("tipo") == "memoria":
                reg = {
                    "categoria": "Memória",
                    "exame": info["nome"],
                    "subtipo": subtipo,
                    "acertos": parsed.get("A", 0),
                    "erros": parsed.get("E", 0),
                    "omissoes": parsed.get("O", 0),
                    "pontos": parsed.get("P", 0),
                    "percentil": parsed.get("PCT", 1),
                    "tempo_seg": tempo_memo_seg + tempo_evoc_seg,
                    "apto": bool(parsed.get("APTO", 0) == 1),
                    "corte_percentil": corte_percentil,
                }
                st.session_state.setdefault("psico_historico", []).append(reg)
                if on_registro_callback:
                    on_registro_callback(reg)
                else:
                    st.success(
                        f"✅ Memória registrada! Escore Líquido: {reg['pontos']} | Percentil: P{reg['percentil']}"
                    )
            else:
                st.warning("⚠️ Cole um Código de Protocolo de Memória válido gerado acima.")
