"""
Estação do Teste Palográfico (Expressivo / Ritmo Psicomotor):
- Fiscal Sonoro com Voz (Treino 5x30s e Exame Oficial 5x60s com comando "ATENÇÃO... COMEÇAR... TRAÇO... PARE!")
- Prancha Digital Interativa em HTML5 Canvas (suporte a Mouse, Trackpad e Caneta Stylus/Touch),
  com traços-modelo superiores à esquerda, contagem automática de traços por intervalo, medição de
  altura média/regularidade e cálculo instantâneo do NOR!
- Gerador de Folha Padrão A4 para Impressão (para treino real em papel sulfite com Lápis Preto nº 2)
- Calculadora Científica de Produtividade Total, Índice NOR e Diagnóstico da Curva de Trabalho.
"""

import plotly.graph_objects as go
import streamlit as st
import streamlit.components.v1 as components


def calcular_metricas_ritmo(tempos: list[int]):
    """
    Calcula Produtividade Total, Média por Tempo, NOR e Curva de Trabalho nos 5 intervalos:
        Produtividade = T1 + T2 + T3 + T4 + T5
        NOR = (|T2-T1| + |T3-T2| + |T4-T3| + |T5-T4|) * 100 / Produtividade
    """
    total = sum(tempos)
    if total <= 0:
        return None

    diffs = [abs(tempos[i + 1] - tempos[i]) for i in range(len(tempos) - 1)]
    soma_diffs = sum(diffs)
    nor = round((soma_diffs * 100.0) / total, 2)
    media = round(total / len(tempos), 1)

    if total < 320:
        faixa_prod = ("Baixa / Lenta", "danger", "Volume abaixo da média habitual em seleção policial (indício de baixa iniciativa/ritmo).")
    elif total < 450:
        faixa_prod = ("Média-Inferior", "warning", "Produtividade limítrofe; busque cadência constante entre 100 e 145 traços/min.")
    elif total <= 780:
        faixa_prod = ("Adequada (Faixa Equilibrada)", "success", "Volume de produção compatível com boa estabilidade e controle gráfico.")
    elif total <= 950:
        faixa_prod = ("Alta / Rápida", "primary", "Produção elevada; preserve altura (~7 mm), verticalidade e paralelismo.")
    else:
        faixa_prod = ("Muito Alta (Alerta de Precipitação)", "warning", "Velocidade excessiva tende a deformar o traçado e sugerir impulsividade.")

    if nor < 0.9:
        faixa_nor = ("Rigidez Excessiva (NOR < 0,9)", "warning", "Variação quase nula entre os minutos; evite contar traços mentalmente.")
    elif nor <= 8.5:
        faixa_nor = ("Estabilidade Ideal (0,9 ≤ NOR ≤ 8,5)", "success", "Constância rítmica equilibrada e boa resistência à fadiga.")
    elif nor <= 13.0:
        faixa_nor = ("Oscilação Moderada (8,5 < NOR ≤ 13,0)", "warning", "Oscilação dentro da margem tolerável, porém próxima ao teto.")
    else:
        faixa_nor = ("Instabilidade Elevada (NOR > 13,0)", "danger", "Variação brusca entre os tempos (vulnerabilidade à fadiga ou tensão).")

    t1, t2, t3, t4, t5 = tempos
    inicio = (t1 + t2) / 2.0
    meio = t3
    fim = (t4 + t5) / 2.0

    if max(tempos) - min(tempos) <= max(8, total * 0.03):
        curva = ("Estável / Uniforme", "Manutenção regular do compasso do 1º ao 5º minuto.")
    elif fim > inicio * 1.08 and t5 >= t1:
        curva = ("Ascendente", "Rendimento crescente ao longo dos minutos (boa adaptação).")
    elif fim < inicio * 0.88:
        curva = ("Descendente (Fadiga)", "Queda nos tempos finais; treine resistência do punho e postura.")
    elif meio < inicio * 0.92 and meio < fim * 0.92:
        curva = ("Côncava (Em U)", "Queda intermediária seguida de recuperação voluntária final.")
    elif meio > inicio * 1.08 and meio > fim * 1.08:
        curva = ("Convexa", "Aceleração intermediária com desaceleração nos minutos finais.")
    else:
        curva = ("Oscilante", "Alternância de ritmo entre os intervalos.")

    apto = (420 <= total <= 900) and (0.9 <= nor <= 13.0)
    pct_est = 78 if (460 <= total <= 800 and 1.2 <= nor <= 8.5) else (55 if apto else 22)

    return {
        "tempos": tempos,
        "diffs": diffs,
        "soma_diffs": soma_diffs,
        "total": total,
        "media": media,
        "nor": nor,
        "faixa_prod": faixa_prod,
        "faixa_nor": faixa_nor,
        "curva": curva,
        "apto": apto,
        "percentil": pct_est,
    }


def render_fiscal_palografico(
    modo_bateria: bool = False,
    key_prefix: str = "palo_solo",
    on_registro_callback=None,
):
    """Renderiza o Fiscal Sonoro + Prancha Digital Canvas + Folha A4 Imprimível + Calculadora NOR."""
    st.markdown(
        """
        <div class="ws-panel">
            <div class="ws-panel-header">
                <span class="ws-panel-title">Palográfico • Fiscal Sonoro, Prancha de Desenho (Mouse/Caneta) e Folha A4</span>
                <span class="ws-code">PALO • 5×60s</span>
            </div>
            <div style="font-size:0.84rem; color:#334155; line-height:1.5;">
                Treine de duas formas: <strong>(1) No papel sulfite A4 com Lápis Preto nº 2</strong> (obrigatório pelo Item 15.5.1 do Edital PPRN — clique em <em>Folha A4 p/ Impressão</em>) ouvindo o fiscal sonoro; ou <strong>(2) Diretamente na Prancha Digital abaixo</strong> desenhando traços verticais com mouse, trackpad ou caneta stylus (com contagem automática por minuto, análise de altura/regularidade e cálculo instantâneo do índice <code>NOR</code>).
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    html_fiscal = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<style>
  * { box-sizing: border-box; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }
  body { margin: 0; padding: 2px; background: #f8fafc; color: #0f172a; user-select: none; }
  .box { background: #0f172a; color: #f8fafc; border-radius: 6px 6px 0 0; padding: 12px 14px; }
  .top { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px; }
  .clock {
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-size: 1.85rem; font-weight: 800; font-variant-numeric: tabular-nums; color: #93c5fd;
  }
  .btn {
    cursor: pointer; border-radius: 4px; font-weight: 600; font-size: 0.8rem;
    padding: 6px 11px; border: 1px solid transparent;
  }
  .b-blue { background: #2563eb; color: #fff; }
  .b-slate { background: #1e293b; color: #e2e8f0; border-color: #334155; }
  .b-red { background: #dc2626; color: #fff; }
  .intervals { display: grid; grid-template-columns: repeat(5, 1fr); gap: 6px; margin-top: 10px; }
  .iv {
    background: #1e293b; border: 1px solid #334155; border-radius: 4px; padding: 6px;
    text-align: center; font-family: ui-monospace, monospace; font-size: 0.78rem;
  }
  .iv.act { border-color: #60a5fa; background: #1e3a8a; color: #fff; font-weight: 700; }
  .iv.done { border-color: #10b981; color: #6ee7b7; }

  .sheet-wrap {
    background: #ffffff; border: 1px solid #cbd5e1; border-top: none;
    border-radius: 0 0 6px 6px; padding: 10px 12px;
  }
  .sheet-toolbar {
    display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;
    gap: 8px; margin-bottom: 8px; font-size: 0.78rem; color: #475569;
  }
  canvas {
    width: 100%; height: 295px; border: 1.5px solid #94a3b8; border-radius: 4px;
    background: #ffffff; cursor: crosshair; touch-action: none; display: block;
  }
  .live-stats {
    display: none; margin-top: 8px; padding: 8px 10px; border-radius: 4px;
    background: #f1f5f9; border: 1px solid #cbd5e1; font-size: 0.8rem;
    font-family: ui-monospace, monospace; color: #0f172a;
  }
</style>
</head>
<body>
<div class="box">
  <div class="top">
    <div>
      <div style="font-size:0.68rem; text-transform:uppercase; letter-spacing:0.06em; color:#94a3b8; font-weight:700;">Fiscal Sonoro &amp; Captura Gráfica</div>
      <div id="statusLbl" style="font-size:0.92rem; font-weight:700; margin-top:2px;">Pronto para iniciar</div>
    </div>
    <div class="clock" id="clk">00:00</div>
    <div style="display:flex; gap:6px; flex-wrap:wrap;">
      <button class="btn b-slate" onclick="iniciar(30, 'Treino Prévio (5×30s)')">Treino 5×30s</button>
      <button class="btn b-blue" onclick="iniciar(60, 'Exame Oficial (5×60s)')">Exame 5×60s</button>
      <button class="btn b-red" id="btnStop" style="display:none;" onclick="parar()">Parar</button>
      <button class="btn b-slate" onclick="imprimirFolha()">Folha A4 p/ Impressão</button>
    </div>
  </div>

  <div class="intervals">
    <div class="iv" id="iv0">1º Tempo<br><span id="c0">0 tr.</span></div>
    <div class="iv" id="iv1">2º Tempo<br><span id="c1">0 tr.</span></div>
    <div class="iv" id="iv2">3º Tempo<br><span id="c2">0 tr.</span></div>
    <div class="iv" id="iv3">4º Tempo<br><span id="c3">0 tr.</span></div>
    <div class="iv" id="iv4">5º Tempo<br><span id="c4">0 tr.</span></div>
  </div>
</div>

<div class="sheet-wrap">
  <div class="sheet-toolbar">
    <span><strong>Prancha Digital (Mouse / Stylus / Toque):</strong> desenhe os palos verticais (<code>|</code>) continuamente ou aperte <code>ESPAÇO</code> para cadência por teclado. Ao comando <strong>"TRAÇO!"</strong>, a cor do marcador muda automaticamente por tempo.</span>
    <div style="display:flex; gap:6px;">
      <button class="btn b-slate" style="background:#f1f5f9;color:#0f172a;border-color:#cbd5e1;" onclick="registrarCadenciaTecla()">+1 Traço [Espaço]</button>
      <button class="btn b-slate" style="background:#fff;color:#0f172a;border-color:#cbd5e1;" onclick="limparCanvas()">Limpar Folha</button>
    </div>
  </div>
  <canvas id="paloCanvas" width="960" height="300"></canvas>
  <div class="live-stats" id="liveStats"></div>
</div>

<script>
const canvas = document.getElementById('paloCanvas');
const ctx = canvas.getContext('2d');
let timer = null, dur = 60, left = 0, step = 0, running = false;
let counts = [0,0,0,0,0];
let heights = [];
let drawing = false, startX = 0, startY = 0, lastX = 0, lastY = 0;

const STEP_COLORS = ['#0f172a', '#1d4ed8', '#0f766e', '#7c2d12', '#4c1d95'];

function desenharModeloTopo() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  // Linhas-guia muito sutis (apenas referência visual opcional)
  ctx.strokeStyle = '#f1f5f9';
  ctx.lineWidth = 1;
  for (let y = 55; y < canvas.height; y += 44) {
    ctx.beginPath(); ctx.moveTo(14, y); ctx.lineTo(canvas.width - 14, y); ctx.stroke();
  }
  // Traços-modelo impressos no canto superior esquerdo (fiel à folha oficial: ||| e |)
  ctx.strokeStyle = '#0f172a';
  ctx.lineWidth = 2;
  ctx.beginPath();
  [22, 32, 42].forEach(x => { ctx.moveTo(x, 16); ctx.lineTo(x, 42); });
  ctx.moveTo(22, 60); ctx.lineTo(22, 86);
  ctx.stroke();
}

function getPos(e) {
  const rect = canvas.getBoundingClientRect();
  const sx = canvas.width / rect.width, sy = canvas.height / rect.height;
  return { x: (e.clientX - rect.left) * sx, y: (e.clientY - rect.top) * sy };
}

canvas.addEventListener('pointerdown', (e) => {
  if (!running || step > 4) return;
  canvas.setPointerCapture(e.pointerId);
  drawing = true;
  const p = getPos(e);
  startX = lastX = p.x; startY = lastY = p.y;
});

canvas.addEventListener('pointermove', (e) => {
  if (!drawing) return;
  const p = getPos(e);
  ctx.strokeStyle = STEP_COLORS[step % 5];
  ctx.lineWidth = 2.1;
  ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(lastX, lastY); ctx.lineTo(p.x, p.y); ctx.stroke();
  lastX = p.x; lastY = p.y;
});

canvas.addEventListener('pointerup', (e) => {
  if (!drawing) return;
  drawing = false;
  const dy = Math.abs(lastY - startY), dx = Math.abs(lastX - startX);
  // Conta apenas traços verticais reais (evita contar micro-toques ou o traço horizontal separador)
  if (dy >= 6 && dy >= dx * 0.8) {
    counts[step]++;
    heights.push(dy);
    document.getElementById('c' + step).textContent = counts[step] + ' tr.';
  }
});

function limparCanvas() {
  desenharModeloTopo();
  counts = [0,0,0,0,0];
  heights = [];
  atualizarCaixas();
  document.getElementById('liveStats').style.display = 'none';
}

function falar(txt, freq=880) {
  try {
    const ac = new (window.AudioContext || window.webkitAudioContext)();
    const o = ac.createOscillator(), g = ac.createGain();
    o.frequency.value = freq; o.connect(g); g.connect(ac.destination);
    o.start(); g.gain.exponentialRampToValueAtTime(0.0001, ac.currentTime + 0.18); o.stop(ac.currentTime + 0.18);
  } catch(e) {}
  try {
    if ('speechSynthesis' in window) {
      window.speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(txt);
      u.lang = 'pt-BR'; u.rate = 1.15;
      window.speechSynthesis.speak(u);
    }
  } catch(e) {}
}

function fmt(s) {
  return String(Math.floor(s/60)).padStart(2,'0') + ':' + String(s%60).padStart(2,'0');
}

function iniciar(segPorTempo, rotulo) {
  clearInterval(timer);
  dur = segPorTempo; left = dur; step = 0; running = true;
  limparCanvas();
  document.getElementById('btnStop').style.display = 'inline-block';
  document.getElementById('statusLbl').textContent = rotulo + ' — 1º Tempo em curso';
  document.getElementById('clk').textContent = fmt(left);
  atualizarCaixas();
  falar('Atenção. Começar!', 780);

  timer = setInterval(() => {
    left--;
    document.getElementById('clk').textContent = fmt(Math.max(0, left));
    if (left <= 0) {
      if (step < 4) {
        step++;
        left = dur;
        document.getElementById('clk').textContent = fmt(left);
        document.getElementById('statusLbl').textContent = rotulo + ' — ' + (step+1) + 'º Tempo em curso';
        atualizarCaixas();
        falar('Traço!', 960);
      } else {
        clearInterval(timer);
        running = false;
        step = 5;
        atualizarCaixas();
        document.getElementById('btnStop').style.display = 'none';
        document.getElementById('statusLbl').textContent = 'Tempo encerrado! Confira a análise rítmica abaixo.';
        falar('Pare! Largue o lápis.', 440);
        exibirResumoDigital();
      }
    }
  }, 1000);
}

function exibirResumoDigital() {
  const tot = counts.reduce((a,b) => a+b, 0);
  if (tot <= 0) return;
  let diffs = 0;
  for (let i = 0; i < 4; i++) diffs += Math.abs(counts[i+1] - counts[i]);
  const nor = ((diffs * 100) / tot).toFixed(2);
  let avgH = '—', cvH = '—';
  if (heights.length >= 5) {
    const m = heights.reduce((a,b)=>a+b,0) / heights.length;
    const sd = Math.sqrt(heights.reduce((s,v)=>s + (v-m)*(v-m), 0) / heights.length);
    avgH = m.toFixed(1) + ' px';
    cvH = ((sd / Math.max(1,m)) * 100).toFixed(1) + '% variação';
  }
  const el = document.getElementById('liveStats');
  el.style.display = 'block';
  el.innerHTML = `<strong>Captura Digital:</strong> T1=${counts[0]} | T2=${counts[1]} | T3=${counts[2]} | T4=${counts[3]} | T5=${counts[4]} &nbsp;•&nbsp; Total=${tot} &nbsp;•&nbsp; NOR=${nor} &nbsp;•&nbsp; Altura média=${avgH} (${cvH})`;

  // Auto-salva no localStorage se teve produção real
  if (tot >= 20) {
    try {
      const KEY = 'pprn_psico_auto_hist_v2';
      const arr = JSON.parse(localStorage.getItem(KEY) || '[]');
      const norNum = parseFloat(nor);
      const apto = (norNum >= 0.9 && norNum <= 13.0);
      arr.push({
        data: new Date().toLocaleString('pt-BR', {day:'2-digit',month:'2-digit',hour:'2-digit',minute:'2-digit'}),
        sigla: 'PALO-DIG',
        cat: 'CONTROLE EMOCIONAL / RITMO',
        P: tot,
        pct: apto ? 75 : 25,
        apto,
        det: `NOR=${nor} (${counts.join('/')})`
      });
      localStorage.setItem(KEY, JSON.stringify(arr.slice(-100)));
    } catch(e) {}
  }
}

function parar() {
  clearInterval(timer); running = false;
  document.getElementById('btnStop').style.display = 'none';
  document.getElementById('statusLbl').textContent = 'Sessão interrompida.';
  exibirResumoDigital();
}

function atualizarCaixas() {
  for (let i = 0; i < 5; i++) {
    const el = document.getElementById('iv' + i);
    el.className = 'iv' + (i === step && running ? ' act' : (i < step ? ' done' : ''));
    document.getElementById('c' + i).textContent = counts[i] + ' tr.';
  }
}

function registrarCadenciaTecla() {
  if (!running || step > 4) return;
  counts[step]++;
  document.getElementById('c' + step).textContent = counts[step] + ' tr.';
}

document.addEventListener('keydown', (e) => {
  if (e.code === 'Space' && running) { e.preventDefault(); registrarCadenciaTecla(); }
});

function imprimirFolha() {
  const w = window.open('', '_blank');
  if (!w) return;
  w.document.write(`<!DOCTYPE html><html><head><title>Folha de Treino Palográfico A4</title>
  <style>
    @page { size: A4 portrait; margin: 12mm; }
    body { font-family: Arial, sans-serif; margin: 0; padding: 0; color: #000; }
    .hdr { display: flex; justify-content: space-between; align-items: flex-start; padding-bottom: 8mm; }
    .models { font-family: monospace; font-size: 22pt; letter-spacing: 3mm; line-height: 11mm; font-weight: 400; }
    table { border-collapse: collapse; font-size: 8.5pt; }
    th, td { border: 1px solid #000; width: 12mm; height: 6.5mm; text-align: center; }
  </style></head><body onload="window.print()">
    <div class="hdr">
      <div class="models">|||<br>|</div>
      <table>
        <tr><th>1º</th><th>2º</th><th>3º</th><th>4º</th><th>5º</th><th>Total</th></tr>
        <tr><td></td><td></td><td></td><td></td><td></td><td></td></tr>
      </table>
    </div>
  </body></html>`);
  w.document.close();
}

desenharModeloTopo();
</script>
</body>
</html>"""

    components.html(html_fiscal, height=560, scrolling=False)

    st.markdown("**Calculadora de Produtividade & NOR (para folha em papel A4 com Lápis nº 2)**")
    cols_t = st.columns(5)
    padroes = [124, 128, 125, 127, 126]
    tempos_input = []
    for idx in range(5):
        with cols_t[idx]:
            val = st.number_input(
                f"{idx + 1}º Minuto",
                min_value=1,
                max_value=350,
                value=padroes[idx],
                step=1,
                key=f"{key_prefix}_t{idx + 1}",
            )
            tempos_input.append(int(val))

    res = calcular_metricas_ritmo(tempos_input)
    if not res:
        return

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Produtividade Total", f"{res['total']} traços", f"Média: {res['media']}/min")
    m2.metric("Índice NOR", f"{res['nor']:.2f}", "Meta ideal: 0,9 a 8,5")
    m3.metric("Curva de Trabalho", res["curva"][0])
    m4.metric("Parecer Simulado", "APTO" if res["apto"] else "AJUSTAR RITMO")

    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=["1º Min", "2º Min", "3º Min", "4º Min", "5º Min"],
            y=res["tempos"],
            mode="lines+markers+text",
            text=[str(v) for v in res["tempos"]],
            textposition="top center",
            line=dict(color="#0f172a", width=2.5),
            marker=dict(size=9, color="#2563eb"),
        )
    )
    fig.update_layout(
        yaxis=dict(
            title="Traços / min",
            range=[max(0, min(res["tempos"]) - 25), max(res["tempos"]) + 25],
            gridcolor="#e2e8f0",
        ),
        xaxis=dict(gridcolor="#e2e8f0"),
        template="plotly_white",
        height=220,
        margin=dict(l=15, r=15, t=18, b=18),
    )
    st.plotly_chart(fig, width="stretch")

    st.caption(
        f"Produtividade: {res['faixa_prod'][0]} ({res['faixa_prod'][2]})  |  "
        f"Oscilação: {res['faixa_nor'][0]} ({res['faixa_nor'][2]})"
    )

    rotulo_btn = "Registrar Palográfico e Avançar Etapa" if modo_bateria else "Salvar Resultado no Histórico da Sessão"
    if st.button(rotulo_btn, type="primary", width="stretch", key=f"{key_prefix}_save"):
        reg = {
            "categoria": "CONTROLE EMOCIONAL / INICIATIVA",
            "exame": "Palográfico (5×60s)",
            "subtipo": "palografico",
            "acertos": res["total"],
            "erros": 0,
            "omissoes": 0,
            "pontos": res["total"],
            "percentil": res["percentil"],
            "corte": 30,
            "apto": res["apto"],
            "detalhe_extra": f"Prod={res['total']} | NOR={res['nor']} | {res['curva'][0]}",
        }
        st.session_state.setdefault("psico_historico", []).append(reg)
        if on_registro_callback is not None:
            on_registro_callback(reg)
        elif not modo_bateria:
            st.success(f"Registrado: Produtividade {res['total']} | NOR {res['nor']:.2f}.")
