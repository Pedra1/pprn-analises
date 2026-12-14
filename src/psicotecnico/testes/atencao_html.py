"""
Motor HTML5 / SVG / JS de Zero-Latência para Testes Cronometrados de Atenção:
1. Atenção Concentrada (Foco Sustentado — 3 Alvos Fixos no Topo)
2. Atenção Alternada (Mudança de Alvo a Cada Linha Horizontal)
3. Atenção Dividida (Monitoramento Simultâneo de 4 Estímulos Multi-Atributo)
4. Diferenciação Perceptual de Pares (Comparação Rápida Igual '=' vs Diferente '≠')

Inclui:
- Linha de Treino Prévio obrigatória/opcional (fiel à sala de aplicação real)
- Regra real da caneta no papel: 1º clique risca (/), 2º clique circula/anula o erro (⭕)
- Bloqueio automático instantâneo ao zerar o cronômetro com comando sonoro "PARAR!"
- Correção psicométrica rigorosa: P = A - (E + O), contando Omissões (O) estritamente
  até o último item alcançado pelo candidato
- Crivo visual completo célula a célula + Código de Protocolo para sincronização com a Bateria.
"""

import json
import streamlit as st
import streamlit.components.v1 as components


SUBTIPOS_ATENCAO_INFO = {
    "concentrada": {
        "nome": "Atenção Concentrada (Foco Sustentado)",
        "sigla": "AC",
        "tempo_padrao": 120,
        "itens_padrao": 400,
        "cols": 20,
        "descricao": (
            "Selecione da esquerda para a direita, linha por linha, todos os símbolos "
            "IDÊNTICOS aos 3 modelos fixos destacados no quadro superior."
        ),
    },
    "alternada": {
        "nome": "Atenção Alternada (Alvo Variável por Linha)",
        "sigla": "AA",
        "tempo_padrao": 150,
        "itens_padrao": 400,
        "cols": 20,
        "descricao": (
            "A cada nova linha horizontal, observe o MODELO-ALVO exclusivo indicado à esquerda "
            "daquela linha e risque todas as ocorrências iguais a ele apenas naquela linha."
        ),
    },
    "dividida": {
        "nome": "Atenção Dividida (Busca Simultânea Multi-Critério)",
        "sigla": "AD",
        "tempo_padrao": 240,
        "itens_padrao": 400,
        "cols": 20,
        "descricao": (
            "Monitore simultaneamente os 4 mostradores geométricos complexos do topo "
            "(combinando moldura, direção do ponteiro e ponto interno) e risque todos na grade."
        ),
    },
    "diferenciacao": {
        "nome": "Diferenciação Perceptual de Pares (= ou ≠)",
        "sigla": "TDO",
        "tempo_padrao": 120,
        "itens_padrao": 80,
        "cols": 2,
        "descricao": (
            "Compare rapidamente os dois conjuntos de símbolos/códigos de cada item e marque "
            "'=' se forem rigorosamente idênticos ou '≠' se houver qualquer diferença mínima."
        ),
    },
}


def parse_protocolo_psico(codigo: str):
    """Interpreta um código de protocolo copiado dos simuladores HTML5."""
    if not codigo or not isinstance(codigo, str):
        return None
    codigo = codigo.strip()
    if not codigo.startswith("PSICO|"):
        return None
    try:
        partes = codigo.split("|")
        dados = {"tipo": partes[1].lower(), "subtipo": partes[2].lower()}
        for p in partes[3:]:
            if "=" in p:
                k, v = p.split("=", 1)
                try:
                    dados[k] = int(v) if v.lstrip("-").isdigit() else float(v)
                except ValueError:
                    dados[k] = v
        return dados
    except Exception:
        return None


def estimar_percentil_atencao(pontos: int, max_alvos_esperados: int, erros_omissoes: int) -> int:
    """
    Converte a pontuação líquida P = A - (E + O) em percentil estimado de treino (1 a 99),
    calibrado proporcionalmente à meta esperada para o tempo e densidade configurados.
    """
    if max_alvos_esperados <= 0:
        return 1
    razao = pontos / max(1.0, float(max_alvos_esperados))
    # Em testes cronometrados de alta densidade, completar ~55% dos alvos totais com poucos erros ~ P50
    # Completar ~38% líquidos ~ P30 (corte padrão); completar >= 78% líquidos ~ P90+
    tabela = [
        (0.15, 5),
        (0.24, 15),
        (0.32, 25),
        (0.37, 30),
        (0.43, 40),
        (0.50, 50),
        (0.57, 60),
        (0.64, 70),
        (0.70, 75),
        (0.76, 85),
        (0.83, 90),
        (0.90, 95),
        (0.96, 99),
    ]
    pct = 1
    for limiar, p_val in tabela:
        if razao >= limiar:
            pct = p_val
    # Penalidade extra de qualidade caso E + O seja excessivo (> 8 falhas)
    if erros_omissoes > 10:
        pct = max(5, pct - 15)
    elif erros_omissoes > 6:
        pct = max(10, pct - 8)
    return int(pct)


def render_simulador_atencao(
    subtipo: str = "concentrada",
    tempo_seg: int = 120,
    qtd_itens: int = 400,
    permitir_anulacao: bool = True,
    corte_percentil: int = 30,
    seed: int = 20270117,
    key_prefix: str = "att_solo",
    modo_bateria: bool = False,
    on_registro_callback=None,
):
    """Renderiza o simulador interativo de Atenção com cronômetro real e crivo completo."""
    info = SUBTIPOS_ATENCAO_INFO.get(subtipo, SUBTIPOS_ATENCAO_INFO["concentrada"])
    cfg_json = json.dumps({
        "subtipo": subtipo,
        "nome": info["nome"],
        "sigla": info["sigla"],
        "descricao": info["descricao"],
        "tempoSeg": int(tempo_seg),
        "qtdItens": int(qtd_itens),
        "cols": int(info["cols"]),
        "permitirAnulacao": bool(permitir_anulacao),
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
  .exam-shell {{
    background: #ffffff; border: 1px solid #dee2e6; border-top: 4px solid #0d6efd;
    border-radius: 10px; padding: 16px; box-shadow: 0 2px 8px rgba(0,0,0,0.06);
  }}
  .top-bar {{
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center;
    gap: 10px; padding-bottom: 12px; border-bottom: 1px solid #e9ecef; margin-bottom: 12px;
  }}
  .title-badge {{
    display: inline-block; background: #e7f1ff; color: #084298; border: 1px solid #b6d4fe;
    font-size: 0.74rem; font-weight: 700; padding: 3px 10px; border-radius: 50px; text-transform: uppercase;
  }}
  .timer-box {{
    font-size: 1.55rem; font-weight: 800; font-variant-numeric: tabular-nums;
    padding: 6px 16px; border-radius: 8px; background: #f1f3f5; color: #212529; border: 2px solid #ced4da;
    min-width: 125px; text-align: center;
  }}
  .timer-running {{ background: #e7f5ff; border-color: #0d6efd; color: #084298; }}
  .timer-warn {{ background: #fff3cd; border-color: #ffc107; color: #664d03; animation: pulse 1s infinite; }}
  .timer-danger {{ background: #f8d7da; border-color: #dc3545; color: #842029; animation: pulse 0.6s infinite; }}
  @keyframes pulse {{ 0% {{ transform: scale(1); }} 50% {{ transform: scale(1.03); }} 100% {{ transform: scale(1); }} }}

  .models-banner {{
    position: sticky; top: 0; z-index: 30; background: #ffffff;
    border: 2px solid #212529; border-radius: 8px; padding: 10px 14px;
    margin-bottom: 14px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between;
    gap: 12px; box-shadow: 0 3px 10px rgba(0,0,0,0.08);
  }}
  .models-group {{ display: flex; align-items: center; gap: 12px; flex-wrap: wrap; }}
  .model-chip {{
    width: 46px; height: 46px; border: 2px solid #0d6efd; border-radius: 8px;
    background: #f8fbff; display: flex; align-items: center; justify-content: center;
  }}
  .btn {{
    cursor: pointer; border: none; border-radius: 6px; font-weight: 700;
    padding: 9px 16px; font-size: 0.9rem; transition: all 0.15s;
  }}
  .btn-primary {{ background: #0d6efd; color: #fff; }}
  .btn-primary:hover {{ background: #0b5ed7; }}
  .btn-success {{ background: #198754; color: #fff; }}
  .btn-success:hover {{ background: #157347; }}
  .btn-danger {{ background: #dc3545; color: #fff; }}
  .btn-outline {{ background: #fff; color: #212529; border: 1px solid #ced4da; }}
  .btn-outline:hover {{ background: #f1f3f5; }}

  .instruction-card {{
    background: #f8f9fa; border-left: 4px solid #0d6efd; border-radius: 6px;
    padding: 12px 15px; margin-bottom: 14px; font-size: 0.9rem; line-height: 1.55;
  }}
  .train-box {{
    background: #fff9db; border: 1px dashed #fab005; border-radius: 8px;
    padding: 12px 15px; margin-bottom: 14px;
  }}
  .grid-scroll {{
    max-height: 540px; overflow-y: auto; overflow-x: auto;
    border: 1px solid #dee2e6; border-radius: 8px; padding: 10px; background: #ffffff;
  }}
  .stim-row {{
    display: flex; align-items: center; gap: 4px; margin-bottom: 5px;
    padding: 2px 4px; border-bottom: 1px dotted #f1f3f5;
  }}
  .row-num {{
    width: 28px; min-width: 28px; font-size: 0.72rem; font-weight: 700;
    color: #6c757d; text-align: right; padding-right: 5px;
  }}
  .row-target {{
    width: 40px; min-width: 40px; height: 36px; border: 2px solid #6f42c1;
    background: #f3f0ff; border-radius: 6px; display: flex; align-items: center;
    justify-content: center; margin-right: 8px;
  }}
  .stim-cell {{
    width: 34px; min-width: 34px; height: 34px; border: 1px solid #e9ecef;
    border-radius: 5px; display: flex; align-items: center; justify-content: center;
    cursor: pointer; position: relative; background: #ffffff; transition: background 0.08s;
  }}
  .stim-cell:hover {{ background: #f1f7ff; border-color: #9ec5fe; }}
  .stim-cell.marked {{ background: #e7f1ff; border-color: #0d6efd; }}
  .stim-cell.marked::after {{
    content: ""; position: absolute; width: 3px; height: 30px;
    background: #0d6efd; transform: rotate(26deg); border-radius: 2px; pointer-events: none;
  }}
  .stim-cell.annulled {{ background: #fff3cd; border-color: #fd7e14; cursor: not-allowed; }}
  .stim-cell.annulled::after {{
    content: ""; position: absolute; width: 2px; height: 26px;
    background: #adb5bd; transform: rotate(26deg); pointer-events: none;
  }}
  .stim-cell.annulled::before {{
    content: ""; position: absolute; width: 26px; height: 26px;
    border: 2.5px solid #dc3545; border-radius: 50%; pointer-events: none;
  }}

  /* Cores do Crivo Pós-Prova */
  .stim-cell.crivo-hit {{ background: #d1e7dd !important; border: 2px solid #198754 !important; }}
  .stim-cell.crivo-err {{ background: #f8d7da !important; border: 2px solid #dc3545 !important; }}
  .stim-cell.crivo-omi {{ background: #fff3cd !important; border: 2px dashed #fd7e14 !important; }}
  .stim-cell.crivo-unreached {{ opacity: 0.42; }}

  /* Pares de Diferenciação (= ou !=) */
  .pairs-grid {{
    display: grid; grid-template-columns: repeat(auto-fill, minmax(310px, 1fr)); gap: 8px;
  }}
  .pair-card {{
    display: flex; align-items: center; justify-content: space-between;
    padding: 7px 10px; border: 1px solid #dee2e6; border-radius: 6px; background: #fff;
    font-size: 0.92rem;
  }}
  .pair-seq {{
    font-family: "Consolas", "Courier New", monospace; font-weight: 700;
    letter-spacing: 0.08em; font-size: 0.95rem; color: #212529;
  }}
  .pair-btns {{ display: flex; gap: 5px; }}
  .pair-btn {{
    width: 34px; height: 30px; border-radius: 5px; border: 1px solid #ced4da;
    background: #f8f9fa; font-weight: 800; font-size: 1rem; cursor: pointer;
  }}
  .pair-btn.sel-eq {{ background: #0d6efd; color: #fff; border-color: #0d6efd; }}
  .pair-btn.sel-neq {{ background: #6f42c1; color: #fff; border-color: #6f42c1; }}

  .results-panel {{
    background: #f8f9fa; border: 2px solid #dee2e6; border-radius: 10px;
    padding: 16px; margin-top: 14px;
  }}
  .kpi-grid {{
    display: grid; grid-template-columns: repeat(auto-fit, minmax(125px, 1fr));
    gap: 10px; margin: 12px 0;
  }}
  .kpi-card {{
    background: #ffffff; border: 1px solid #dee2e6; border-radius: 8px;
    padding: 10px 12px; text-align: center;
  }}
  .kpi-lbl {{ font-size: 0.72rem; text-transform: uppercase; font-weight: 700; color: #6c757d; }}
  .kpi-val {{ font-size: 1.45rem; font-weight: 800; color: #212529; margin-top: 2px; }}
  .proto-bar {{
    display: flex; flex-wrap: wrap; gap: 8px; align-items: center;
    background: #e7f1ff; border: 1px solid #b6d4fe; border-radius: 8px; padding: 10px 12px; margin-top: 10px;
  }}
  .proto-input {{
    flex: 1; min-width: 200px; padding: 7px 10px; border: 1px solid #9ec5fe;
    border-radius: 5px; font-family: monospace; font-size: 0.84rem; background: #fff; color: #084298; font-weight: 700;
  }}
</style>
</head>
<body>
<div class="exam-shell">
  <div class="top-bar">
    <div>
      <span class="title-badge" id="badgeSigla">SIMULADOR RIGOROSO</span>
      <h3 style="margin: 5px 0 2px 0; font-size: 1.18rem;" id="examTitle">Teste de Atenção</h3>
      <div style="font-size: 0.83rem; color: #6c757d;" id="examRuleSub"></div>
    </div>
    <div style="display:flex; align-items:center; gap:10px;">
      <div class="timer-box" id="timerDisplay">00:00</div>
    </div>
  </div>

  <!-- FASE 1: INSTRUÇÕES E LINHA DE TREINO -->
  <div id="setupPhase">
    <div class="instruction-card">
      <strong>📋 Instruções Padronizadas de Sala (Leia antes de iniciar):</strong><br>
      <span id="examDesc"></span><br>
      • Trabalhe sempre <strong>da esquerda para a direita, linha por linha</strong>, com rapidez e máxima atenção.<br>
      • <strong>Fórmula Oficial de Pontuação:</strong> <code>Pontos = Acertos − (Erros + Omissões)</code>. As omissões são contadas apenas até o último item que você alcançar.<br>
      • <span id="penRuleText"></span>
    </div>

    <div class="train-box" id="trainContainer">
      <div style="display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:8px; margin-bottom:8px;">
        <div>
          <strong>✏️ Fase Preliminar de Treino (10 itens — Sem contar tempo):</strong>
          <div style="font-size:0.82rem; color:#664d03;">Marque os alvos na linha de exemplo abaixo para testar o clique antes de virar a folha oficial.</div>
        </div>
        <div id="trainModels" style="display:flex; align-items:center; gap:6px;"></div>
      </div>
      <div id="trainRow" style="display:flex; flex-wrap:wrap; gap:6px; align-items:center; margin-bottom:8px;"></div>
      <div id="trainFeedback" style="font-size:0.84rem; font-weight:700; color:#0f5132;"></div>
    </div>

    <div style="display:flex; flex-wrap:wrap; gap:10px; align-items:center;">
      <button class="btn btn-primary" onclick="startOfficialExam()" style="font-size:1rem; padding:11px 22px;">
        ▶️ ATENÇÃO, COMEÇAR! (Virar Folha e Iniciar Cronômetro)
      </button>
      <button class="btn btn-outline" onclick="regenerateSeed()">
        🔄 Gerar Nova Folha Aleatória
      </button>
    </div>
  </div>

  <!-- FASE 2: FOLHA DE PROVA ATIVA -->
  <div id="examPhase" style="display:none;">
    <div class="models-banner" id="stickyBanner">
      <div class="models-group" id="officialModelsBox"></div>
      <div style="display:flex; align-items:center; gap:10px;">
        <span id="liveMarkedCount" style="font-size:0.84rem; font-weight:700; color:#495057;">Marcados: 0</span>
        <button class="btn btn-danger" id="btnFinishNow" onclick="finishExam(false)">
          ⏹️ Entregar Folha
        </button>
      </div>
    </div>

    <div class="grid-scroll" id="gridViewport"></div>
  </div>

  <!-- FASE 3: LAUDO IMEDIATO & CRIVO VISUAL -->
  <div id="resultPhase" class="results-panel" style="display:none;"></div>
</div>

<script>
const CFG = {cfg_json};
let currentSeed = CFG.seed;
function mulberry32(a) {{
  return function() {{
    var t = a += 0x6D2B79F5;
    t = Math.imul(t ^ t >>> 15, t | 1);
    t ^= t + Math.imul(t ^ t >>> 7, t | 61);
    return ((t ^ t >>> 14) >>> 0) / 4294967296;
  }}
}}

function beepAlert(freq=880, dur=0.22) {{
  try {{
    const ctx = new (window.AudioContext || window.webkitAudioContext)();
    const osc = ctx.createOscillator();
    const gain = ctx.createGain();
    osc.frequency.value = freq;
    osc.type = "sine";
    gain.gain.setValueAtTime(0.18, ctx.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + dur);
    osc.connect(gain); gain.connect(ctx.destination);
    osc.start(); osc.stop(ctx.currentTime + dur);
  }} catch(e) {{}}
}}

// Biblioteca de 12 Vetores Geométricos Autorais Nítidos (para AC e AA)
function renderVectorSVG(typeId, size=24) {{
  const dirs = [0, 90, 180, 270];
  const rot = dirs[typeId % 4];
  const styleGroup = Math.floor(typeId / 4); // 0: preenchido, 1: vazado c/ ponto, 2: vazado c/ traço interno
  let inner = "";
  if (styleGroup === 0) {{
    inner = `<polygon points="16,3 28,27 16,21 4,27" fill="#181c20" stroke="#181c20" stroke-width="1.4"/>`;
  }} else if (styleGroup === 1) {{
    inner = `<polygon points="16,3 28,27 16,21 4,27" fill="none" stroke="#181c20" stroke-width="2.1"/>
             <circle cx="16" cy="16.5" r="2.6" fill="#181c20"/>`;
  }} else {{
    inner = `<polygon points="16,3 28,27 16,21 4,27" fill="none" stroke="#181c20" stroke-width="2.1"/>
             <line x1="16" y1="6" x2="16" y2="20" stroke="#181c20" stroke-width="2"/>`;
  }}
  return `<svg width="${{size}}" height="${{size}}" viewBox="0 0 32 32"><g transform="rotate(${{rot}} 16 16)">${{inner}}</g></svg>`;
}}

// Biblioteca de 16 Mostradores Multi-Atributo (para Atenção Dividida AD)
function renderDialSVG(typeId, size=25) {{
  const isSquare = (typeId % 2) === 1;
  const angle = (Math.floor(typeId / 2) % 4) * 90; // 0, 90, 180, 270
  const hasDot = Math.floor(typeId / 8) === 1;
  const frame = isSquare
    ? `<rect x="4" y="4" width="24" height="24" rx="2" fill="none" stroke="#181c20" stroke-width="2.1"/>`
    : `<circle cx="16" cy="16" r="12" fill="none" stroke="#181c20" stroke-width="2.1"/>`;
  const pointer = `<line x1="16" y1="16" x2="16" y2="5" stroke="#181c20" stroke-width="2.4" stroke-linecap="round"/>`;
  const dot = hasDot
    ? `<circle cx="16" cy="22" r="2.5" fill="#181c20"/>`
    : `<circle cx="16" cy="16" r="2.1" fill="#181c20"/>`;
  return `<svg width="${{size}}" height="${{size}}" viewBox="0 0 32 32">${{frame}}<g transform="rotate(${{angle}} 16 16)">${{pointer}}${{dot}}</g></svg>`;
}}

function drawSymbol(id, size=24) {{
  return CFG.subtipo === "dividida" ? renderDialSVG(id, size) : renderVectorSVG(id, size);
}}

// Estado da Prova
let examData = [];
let targetModels = [];
let rowTargets = [];
let pairItems = [];
let timerInterval = null;
let remainingSec = CFG.tempoSeg;
let startTimestamp = 0;
let isFinished = false;

function formatTime(sec) {{
  const m = Math.floor(Math.max(0, sec) / 60);
  const s = Math.max(0, sec) % 60;
  return String(m).padStart(2, "0") + ":" + String(s).padStart(2, "0");
}}

function buildExamSheet() {{
  const rng = mulberry32(currentSeed);
  document.getElementById("badgeSigla").textContent = `${{CFG.sigla}} • SIMULADOR CRONOMETRADO AUTORAL`;
  document.getElementById("examTitle").textContent = CFG.nome;
  document.getElementById("examDesc").textContent = CFG.descricao;
  document.getElementById("timerDisplay").textContent = formatTime(CFG.tempoSeg);
  document.getElementById("examRuleSub").textContent =
    `${{CFG.qtdItens}} estímulos • Tempo rigoroso: ${{formatTime(CFG.tempoSeg)}} • Corte: Percentil ${{CFG.cortePercentil}}`;
  document.getElementById("penRuleText").innerHTML = CFG.permitirAnulacao
    ? "<strong>Marcação e Correção (Padrão Papel):</strong> 1 clique <strong>risca (/)</strong> o item; caso perceba erro, dê um 2º clique para <strong>circular e anular (⭕)</strong> (uma vez circulado, não pode mais ser refeito)."
    : "<strong>Modo Caneta Definitiva (Hardcore):</strong> 1 clique <strong>risca (/)</strong> definitivamente o símbolo, sem possibilidade de anulação.";

  examData = [];
  targetModels = [];
  rowTargets = [];
  pairItems = [];

  if (CFG.subtipo === "diferenciacao") {{
    document.getElementById("trainContainer").style.display = "none";
    const alphabet = ["A","B","E","F","G","H","K","M","N","P","R","S","T","V","X","Z","2","3","4","5","6","7","8","9","Δ","Θ","Ω","Σ","Ψ"];
    const similarMap = {{"B":"8","8":"B","E":"F","F":"E","M":"N","N":"M","P":"R","R":"P","5":"S","S":"5","2":"Z","Z":"2","6":"G","G":"6","Δ":"A","Θ":"O"}};
    for (let i = 0; i < CFG.qtdItens; i++) {{
      const len = 5 + (i % 3);
      let leftArr = [];
      for (let c = 0; c < len; c++) {{
        leftArr.push(alphabet[Math.floor(rng() * alphabet.length)]);
      }}
      const isEqual = rng() < 0.48;
      let rightArr = [...leftArr];
      if (!isEqual) {{
        const pos = Math.floor(rng() * len);
        if (rng() < 0.5 && pos < len - 1 && leftArr[pos] !== leftArr[pos+1]) {{
          // inversão sutil de posição adjacente
          const tmp = rightArr[pos]; rightArr[pos] = rightArr[pos+1]; rightArr[pos+1] = tmp;
        }} else {{
          const ch = rightArr[pos];
          if (similarMap[ch]) rightArr[pos] = similarMap[ch];
          else {{
            let rep = ch;
            while (rep === ch) rep = alphabet[Math.floor(rng() * alphabet.length)];
            rightArr[pos] = rep;
          }}
        }}
      }}
      pairItems.push({{
        idx: i,
        left: leftArr.join(""),
        right: rightArr.join(""),
        isEqual: isEqual,
        ans: null // "eq" ou "neq"
      }});
    }}
    return;
  }}

  // Para AC, AA, AD:
  const totalTypes = CFG.subtipo === "dividida" ? 16 : 12;
  const numTargets = CFG.subtipo === "dividida" ? 4 : 3;
  let pool = [];
  for (let t = 0; t < totalTypes; t++) pool.push(t);
  // Embaralhar pool
  for (let i = pool.length - 1; i > 0; i--) {{
    const j = Math.floor(rng() * (i + 1));
    [pool[i], pool[j]] = [pool[j], pool[i]];
  }}

  if (CFG.subtipo === "concentrada" || CFG.subtipo === "dividida") {{
    targetModels = pool.slice(0, numTargets);
  }} else {{
    // Alternada: 1 modelo para o treino
    targetModels = [pool[0]];
  }}

  // Montar Linha de Treino (10 itens com 3 ou 4 alvos garantidos)
  const trainModelsEl = document.getElementById("trainModels");
  trainModelsEl.innerHTML = `<span style="font-size:0.78rem; font-weight:700;">MODELO(S):</span>` +
    targetModels.map(m => `<div class="model-chip" style="width:36px;height:36px;">${{drawSymbol(m, 22)}}</div>`).join("");

  const nonTargetsTrain = pool.filter(x => !targetModels.includes(x));
  let trainItems = [];
  for (let k = 0; k < 10; k++) {{
    const isT = (k === 1 || k === 4 || k === 7);
    const sym = isT
      ? targetModels[Math.floor(rng() * targetModels.length)]
      : nonTargetsTrain[Math.floor(rng() * nonTargetsTrain.length)];
    trainItems.push({{ sym, isTarget: isT, state: 0 }});
  }}
  const trainRowEl = document.getElementById("trainRow");
  trainRowEl.innerHTML = "";
  trainItems.forEach((it, idx) => {{
    const d = document.createElement("div");
    d.className = "stim-cell";
    d.innerHTML = drawSymbol(it.sym, 22);
    d.onclick = () => {{
      if (it.state === 0) {{ it.state = 1; d.classList.add("marked"); }}
      else if (it.state === 1 && CFG.permitirAnulacao) {{ it.state = 2; d.classList.remove("marked"); d.classList.add("annulled"); }}
      const hits = trainItems.filter(x => x.isTarget && x.state === 1).length;
      const errs = trainItems.filter(x => !x.isTarget && x.state === 1).length;
      const fb = document.getElementById("trainFeedback");
      if (hits === 3 && errs === 0) fb.innerHTML = "✅ Linha de treino perfeita (3/3 alvos marcados, 0 erros)! Pronto para iniciar.";
      else fb.innerHTML = `Treino: ${{hits}}/3 alvos marcados | Erros ativos: ${{errs}}`;
    }};
    trainRowEl.appendChild(d);
  }});

  // Montar Grade Oficial (exatamente ~30% a 35% de alvos garantidos por linha, como nos testes reais)
  const cols = CFG.cols;
  const rows = Math.ceil(CFG.qtdItens / cols);
  let globalIdx = 0;
  for (let r = 0; r < rows; r++) {{
    let activeTargetsForRow = targetModels;
    if (CFG.subtipo === "alternada") {{
      const rowTargetSym = pool[r % totalTypes];
      rowTargets.push(rowTargetSym);
      activeTargetsForRow = [rowTargetSym];
    }}
    const rowNonTargets = pool.filter(x => !activeTargetsForRow.includes(x));
    const itemsInRow = Math.min(cols, CFG.qtdItens - globalIdx);
    const targetCountInRow = Math.max(2, Math.round(itemsInRow * 0.32)); // ~6 a 7 alvos em linha de 20
    let mask = Array(itemsInRow).fill(false);
    for (let t = 0; t < targetCountInRow; t++) mask[t] = true;
    for (let i = mask.length - 1; i > 0; i--) {{
      const j = Math.floor(rng() * (i + 1));
      [mask[i], mask[j]] = [mask[j], mask[i]];
    }}
    for (let c = 0; c < itemsInRow; c++) {{
      const isT = mask[c];
      const sym = isT
        ? activeTargetsForRow[Math.floor(rng() * activeTargetsForRow.length)]
        : rowNonTargets[Math.floor(rng() * rowNonTargets.length)];
      examData.push({{
        idx: globalIdx,
        row: r,
        col: c,
        sym: sym,
        isTarget: isT,
        state: 0 // 0=limpo, 1=riscado, 2=circulado(anulado)
      }});
      globalIdx++;
    }}
  }}
}}

function regenerateSeed() {{
  currentSeed = Math.floor(Math.random() * 89999999) + 10000000;
  document.getElementById("trainFeedback").textContent = "";
  buildExamSheet();
}}

function startOfficialExam() {{
  isFinished = false;
  remainingSec = CFG.tempoSeg;
  startTimestamp = Date.now();
  document.getElementById("setupPhase").style.display = "none";
  document.getElementById("resultPhase").style.display = "none";
  document.getElementById("examPhase").style.display = "block";
  document.getElementById("btnFinishNow").style.display = "inline-block";

  const modelsBox = document.getElementById("officialModelsBox");
  if (CFG.subtipo === "concentrada" || CFG.subtipo === "dividida") {{
    modelsBox.innerHTML = `<span style="font-weight:800; font-size:0.86rem;">MODELOS A RISCAR:</span>` +
      targetModels.map(m => `<div class="model-chip">${{drawSymbol(m, 28)}}</div>`).join("");
  }} else if (CFG.subtipo === "alternada") {{
    modelsBox.innerHTML = `<span style="font-weight:800; font-size:0.86rem; color:#6f42c1;">🟣 ATENÇÃO ALTERNADA: Risque em cada linha apenas o símbolo igual ao quadro roxo à esquerda daquela linha!</span>`;
  }} else {{
    modelsBox.innerHTML = `<span style="font-weight:800; font-size:0.86rem;">Marque [=] para pares idênticos e [≠] para pares com diferença:</span>`;
  }}

  renderViewportGrid();
  beepAlert(660, 0.18);

  const tBox = document.getElementById("timerDisplay");
  tBox.className = "timer-box timer-running";
  timerInterval = setInterval(() => {{
    const elapsed = Math.floor((Date.now() - startTimestamp) / 1000);
    remainingSec = Math.max(0, CFG.tempoSeg - elapsed);
    tBox.textContent = formatTime(remainingSec);
    if (remainingSec <= 10) tBox.className = "timer-box timer-danger";
    else if (remainingSec <= 30) tBox.className = "timer-box timer-warn";
    if (remainingSec <= 0) {{
      finishExam(true);
    }}
  }}, 200);
}}

function renderViewportGrid() {{
  const vp = document.getElementById("gridViewport");
  vp.innerHTML = "";
  if (CFG.subtipo === "diferenciacao") {{
    const pg = document.createElement("div");
    pg.className = "pairs-grid";
    pairItems.forEach((p) => {{
      const card = document.createElement("div");
      card.className = "pair-card";
      card.id = `pcard_${{p.idx}}`;
      card.innerHTML = `
        <span style="font-size:0.74rem; color:#6c757d; font-weight:700; width:26px;">${{p.idx+1}}.</span>
        <span class="pair-seq">${{p.left}}</span>
        <span style="color:#adb5bd; font-size:0.75rem;">••••</span>
        <span class="pair-seq">${{p.right}}</span>
        <div class="pair-btns">
          <button class="pair-btn" id="pbtn_eq_${{p.idx}}"> = </button>
          <button class="pair-btn" id="pbtn_neq_${{p.idx}}"> ≠ </button>
        </div>
      `;
      pg.appendChild(card);
      setTimeout(() => {{
        const bEq = document.getElementById(`pbtn_eq_${{p.idx}}`);
        const bNeq = document.getElementById(`pbtn_neq_${{p.idx}}`);
        bEq.onclick = () => selectPairAns(p, "eq", bEq, bNeq);
        bNeq.onclick = () => selectPairAns(p, "neq", bEq, bNeq);
      }}, 0);
    }});
    vp.appendChild(pg);
    return;
  }}

  const cols = CFG.cols;
  const rows = Math.ceil(examData.length / cols);
  for (let r = 0; r < rows; r++) {{
    const rowDiv = document.createElement("div");
    rowDiv.className = "stim-row";
    const numSpan = document.createElement("div");
    numSpan.className = "row-num";
    numSpan.textContent = String(r + 1).padStart(2, "0");
    rowDiv.appendChild(numSpan);

    if (CFG.subtipo === "alternada") {{
      const rt = document.createElement("div");
      rt.className = "row-target";
      rt.title = `Alvo exclusivo da linha ${{r+1}}`;
      rt.innerHTML = drawSymbol(rowTargets[r], 23);
      rowDiv.appendChild(rt);
    }}

    const slice = examData.slice(r * cols, (r + 1) * cols);
    slice.forEach((cell) => {{
      const cDiv = document.createElement("div");
      cDiv.className = "stim-cell";
      cDiv.id = `scell_${{cell.idx}}`;
      cDiv.innerHTML = drawSymbol(cell.sym, 22);
      cDiv.onclick = () => onCellClick(cell, cDiv);
      rowDiv.appendChild(cDiv);
    }});
    vp.appendChild(rowDiv);
  }}
}}

function selectPairAns(p, choice, bEq, bNeq) {{
  if (isFinished) return;
  if (p.ans !== null && !CFG.permitirAnulacao) return;
  p.ans = choice;
  bEq.className = "pair-btn" + (choice === "eq" ? " sel-eq" : "");
  bNeq.className = "pair-btn" + (choice === "neq" ? " sel-neq" : "");
  const count = pairItems.filter(x => x.ans !== null).length;
  document.getElementById("liveMarkedCount").textContent = `Respondidos: ${{count}}/${{pairItems.length}}`;
}}

function onCellClick(cell, el) {{
  if (isFinished) return;
  if (cell.state === 0) {{
    cell.state = 1;
    el.classList.add("marked");
  }} else if (cell.state === 1 && CFG.permitirAnulacao) {{
    cell.state = 2;
    el.classList.remove("marked");
    el.classList.add("annulled");
  }}
  const activeCount = examData.filter(x => x.state === 1).length;
  document.getElementById("liveMarkedCount").textContent = `Marcados: ${{activeCount}}`;
}}

function computePercentileJS(pontos, maxAlvos, falhas) {{
  if (maxAlvos <= 0) return 1;
  const r = pontos / maxAlvos;
  const tbl = [[0.15,5],[0.24,15],[0.32,25],[0.37,30],[0.43,40],[0.50,50],[0.57,60],[0.64,70],[0.70,75],[0.76,85],[0.83,90],[0.90,95],[0.96,99]];
  let pct = 1;
  for (const [lim, pv] of tbl) {{ if (r >= lim) pct = pv; }}
  if (falhas > 10) pct = Math.max(5, pct - 15);
  else if (falhas > 6) pct = Math.max(10, pct - 8);
  return pct;
}}

function finishExam(byTimeout) {{
  if (isFinished) return;
  isFinished = true;
  if (timerInterval) clearInterval(timerInterval);
  beepAlert(440, 0.35);
  setTimeout(() => beepAlert(330, 0.45), 220);

  document.getElementById("btnFinishNow").style.display = "none";
  const elapsedSec = Math.min(CFG.tempoSeg, Math.max(1, Math.round((Date.now() - startTimestamp) / 1000)));
  document.getElementById("timerDisplay").className = "timer-box";

  let A = 0, E = 0, O = 0, lastIdx = -1, totalAlvosFolha = 0;

  if (CFG.subtipo === "diferenciacao") {{
    totalAlvosFolha = pairItems.length;
    pairItems.forEach((p) => {{
      if (p.ans !== null) lastIdx = p.idx;
    }});
    pairItems.forEach((p) => {{
      const card = document.getElementById(`pcard_${{p.idx}}`);
      if (p.idx > lastIdx) {{
        card.style.opacity = "0.45";
        return;
      }}
      if (p.ans === null) {{
        O++;
        card.style.background = "#fff3cd";
        card.style.borderColor = "#fd7e14";
      }} else {{
        const rightChoice = p.isEqual ? "eq" : "neq";
        if (p.ans === rightChoice) {{
          A++;
          card.style.background = "#d1e7dd";
          card.style.borderColor = "#198754";
        }} else {{
          E++;
          card.style.background = "#f8d7da";
          card.style.borderColor = "#dc3545";
        }}
      }}
    }});
  }} else {{
    totalAlvosFolha = examData.filter(x => x.isTarget).length;
    examData.forEach((c) => {{
      if (c.state === 1 || c.state === 2) lastIdx = c.idx;
    }});
    examData.forEach((c) => {{
      const el = document.getElementById(`scell_${{c.idx}}`);
      if (c.idx > lastIdx) {{
        el.classList.add("crivo-unreached");
        return;
      }}
      if (c.state === 1 && c.isTarget) {{
        A++;
        el.classList.add("crivo-hit");
      }} else if (c.state === 1 && !c.isTarget) {{
        E++;
        el.classList.add("crivo-err");
      }} else if (c.state !== 1 && c.isTarget) {{
        O++;
        el.classList.add("crivo-omi");
      }}
    }});
  }}

  const P = A - (E + O);
  const pct = computePercentileJS(P, totalAlvosFolha, E + O);
  const apto = pct >= CFG.cortePercentil && (E + O) <= Math.max(12, Math.round(A * 0.22));
  const statusBadge = apto
    ? `<span style="background:#198754;color:#fff;padding:4px 12px;border-radius:50px;font-weight:800;font-size:0.86rem;">✅ APTO NO SIMULADO (Percentil ${{pct}} ≥ ${{CFG.cortePercentil}})</span>`
    : `<span style="background:#dc3545;color:#fff;padding:4px 12px;border-radius:50px;font-weight:800;font-size:0.86rem;">⚠️ REQUER TREINO / ABAIXO DO CORTE (Percentil ${{pct}})</span>`;

  const proto = `PSICO|ATENCAO|${{CFG.subtipo}}|A=${{A}}|E=${{E}}|O=${{O}}|P=${{P}}|PCT=${{pct}}|T=${{elapsedSec}}|APTO=${{apto?1:0}}`;
  try {{
    const hist = JSON.parse(localStorage.getItem("pprn_psico_hist") || "[]");
    hist.push({{ ts: new Date().toISOString(), proto, nome: CFG.nome, P, pct, apto }});
    localStorage.setItem("pprn_psico_hist", JSON.stringify(hist.slice(-50)));
  }} catch(e) {{}}

  const resEl = document.getElementById("resultPhase");
  resEl.style.display = "block";
  resEl.innerHTML = `
    <div style="display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:8px;">
      <div>
        <strong style="font-size:1.1rem;">${{byTimeout ? "⏰ TEMPO ESGOTADO — LÁPIS NA MESA!" : "✅ FOLHA ENTREGUE E CORRIGIDA!"}}</strong>
        <div style="font-size:0.84rem; color:#6c757d;">Alcance na folha: item ${{lastIdx + 1}} de ${{CFG.qtdItens}} • Tempo gasto: ${{elapsedSec}}s</div>
      </div>
      ${{statusBadge}}
    </div>

    <div class="kpi-grid">
      <div class="kpi-card"><div class="kpi-lbl">Acertos (A)</div><div class="kpi-val" style="color:#198754;">${{A}}</div></div>
      <div class="kpi-card"><div class="kpi-lbl">Erros (E)</div><div class="kpi-val" style="color:#dc3545;">${{E}}</div></div>
      <div class="kpi-card"><div class="kpi-lbl">Omissões (O)</div><div class="kpi-val" style="color:#fd7e14;">${{O}}</div></div>
      <div class="kpi-card"><div class="kpi-lbl">Pontos [A−(E+O)]</div><div class="kpi-val" style="color:#0d6efd;">${{P}}</div></div>
      <div class="kpi-card"><div class="kpi-lbl">Percentil Treino</div><div class="kpi-val" style="color:#6f42c1;">P${{pct}}</div></div>
    </div>

    <div style="font-size:0.85rem; line-height:1.5; background:#fff; padding:10px 12px; border-radius:6px; border:1px solid #dee2e6;">
      <strong>🔍 Legenda do Crivo na Grade Acima:</strong>
      <span style="background:#d1e7dd;padding:2px 7px;border-radius:4px;margin-left:6px;">Verde = Acerto</span>
      <span style="background:#f8d7da;padding:2px 7px;border-radius:4px;margin-left:6px;">Vermelho = Erro (marcou indevido)</span>
      <span style="background:#fff3cd;padding:2px 7px;border-radius:4px;margin-left:6px;">Amarelo = Omissão (pulou alvo)</span>
      <span style="opacity:0.6;padding:2px 7px;margin-left:6px;">Esmaecido = Não alcançado (não desconta)</span>
    </div>

    <div class="proto-bar">
      <span style="font-size:0.83rem; font-weight:700; color:#084298;">📋 Código para salvar no Boletim/Bateria:</span>
      <input class="proto-input" id="protoOut" value="${{proto}}" readonly onclick="this.select()"/>
      <button class="btn btn-primary" onclick="copyProto()">📋 Copiar Resultado</button>
      <button class="btn btn-outline" onclick="resetToSetup()">🔁 Novo Treino</button>
    </div>
    <div id="copyMsg" style="font-size:0.8rem; color:#198754; font-weight:700; margin-top:4px;"></div>
  `;
  resEl.scrollIntoView({{ behavior: "smooth", block: "nearest" }});
}}

function copyProto() {{
  const inp = document.getElementById("protoOut");
  inp.select();
  navigator.clipboard.writeText(inp.value).catch(() => document.execCommand("copy"));
  document.getElementById("copyMsg").textContent = "✅ Código copiado! Cole abaixo em 'Registrar Resultado no Boletim' para avançar.";
}}

function resetToSetup() {{
  regenerateSeed();
  document.getElementById("examPhase").style.display = "none";
  document.getElementById("resultPhase").style.display = "none";
  document.getElementById("setupPhase").style.display = "block";
}}

buildExamSheet();
</script>
</body>
</html>"""

    components.html(html_code, height=820, scrolling=True)

    # Barra integrada no Streamlit para registrar o resultado no histórico da sessão / avançar etapa da bateria
    with st.container():
        st.markdown(
            """<div class="card bg-light border p-3 rounded-3 mt-1">
            <div class="fw-bold text-primary mb-1" style="font-size:0.9rem;">
                <i class="bi bi-clipboard2-check-fill me-1"></i> Registrar Resultado no Histórico / Boletim da Bateria
            </div>
            <div class="text-secondary" style="font-size:0.82rem;">
                Ao concluir a folha acima, clique em <strong>"Copiar Resultado"</strong> e cole o código abaixo (ou informe manualmente Acertos, Erros e Omissões) para gravar no seu Boletim Integrado:
            </div>
            </div>""",
            unsafe_allow_html=True,
        )
        c1, c2 = st.columns([3, 1])
        with c1:
            proto_str = st.text_input(
                "Código de Protocolo do Exame",
                placeholder="Ex: PSICO|ATENCAO|concentrada|A=96|E=2|O=5|P=89|PCT=62|T=120|APTO=1",
                key=f"{key_prefix}_proto_in",
                label_visibility="collapsed",
            )
        with c2:
            btn_label = "💾 Salvar e Avançar →" if modo_bateria else "💾 Salvar no Histórico"
            if st.button(btn_label, key=f"{key_prefix}_btn_save", type="primary", width="stretch"):
                parsed = parse_protocolo_psico(proto_str)
                if parsed and parsed.get("tipo") == "atencao":
                    reg = {
                        "categoria": "Capacidade Atencional",
                        "exame": info["nome"],
                        "subtipo": subtipo,
                        "acertos": parsed.get("A", 0),
                        "erros": parsed.get("E", 0),
                        "omissoes": parsed.get("O", 0),
                        "pontos": parsed.get("P", 0),
                        "percentil": parsed.get("PCT", 1),
                        "tempo_seg": parsed.get("T", tempo_seg),
                        "apto": bool(parsed.get("APTO", 0) == 1),
                        "corte_percentil": corte_percentil,
                    }
                    st.session_state.setdefault("psico_historico", []).append(reg)
                    if on_registro_callback:
                        on_registro_callback(reg)
                    else:
                        st.success(
                            f"✅ Resultado registrado! Pontos: {reg['pontos']} | Percentil: P{reg['percentil']} | "
                            f"Status: {'APTO' if reg['apto'] else 'REQUER TREINO'}"
                        )
                else:
                    st.warning("⚠️ Cole um Código de Protocolo válido gerado ao final do teste acima.")
