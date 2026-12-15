"""
Estação do Teste Palográfico (Expressivo / Ritmo Psicomotor):
- Fiscal Sonoro com Voz (Treino 5x30s e Exame Oficial 5x60s com comando "SINAL! / TRAÇO!")
- Gerador de Folha Padrão A4 para Impressão (com os traços-modelo superiores à esquerda
  e a grade 1º | 2º | 3º | 4º | 5º | Total à direita, fiel ao modelo de aplicação com Lápis nº 2)
- Aferidor Digital de Cadência na Tela (barra de espaço / clique)
- Calculadora de Produtividade Total, Índice NOR (Nível de Oscilação Rítmica) e Curva de Trabalho.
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
    """Renderiza o Fiscal Sonoro + Folha Padrão A4 Imprimível + Calculadora NOR."""
    st.markdown(
        """
        <div class="ws-panel">
            <div class="ws-panel-header">
                <span class="ws-panel-title">Execução Real em Papel Sulfite A4 + Lápis Preto nº 2 (Item 15.5.1)</span>
                <span class="ws-code">PALO • 5×60s</span>
            </div>
            <div style="font-size:0.84rem; color:#334155; line-height:1.5;">
                Utilize folha sem pauta (ou imprima a <strong>Folha Padrão de Treino</strong> no botão abaixo) e lápis preto nº 2.
                Execute traços verticais contínuos (~7 mm de altura, ~2,5 a 3 mm de espaçamento) da esquerda para a direita.
                A cada comando sonoro <strong>"TRAÇO!"</strong> do fiscal, faça um pequeno traço horizontal (<code>—</code>) e prossiga sem interromper o ritmo.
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
  body { margin: 0; padding: 2px; background: #f8fafc; color: #0f172a; }
  .box { background: #0f172a; color: #f8fafc; border-radius: 6px; padding: 14px 16px; border: 1px solid #1e293b; }
  .top { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 12px; }
  .clock {
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-size: 2rem; font-weight: 800; font-variant-numeric: tabular-nums; color: #93c5fd;
  }
  .btn {
    cursor: pointer; border-radius: 4px; font-weight: 600; font-size: 0.81rem;
    padding: 7px 13px; border: 1px solid transparent;
  }
  .b-blue { background: #2563eb; color: #fff; }
  .b-slate { background: #1e293b; color: #e2e8f0; border-color: #334155; }
  .b-red { background: #dc2626; color: #fff; }
  .intervals { display: grid; grid-template-columns: repeat(5, 1fr); gap: 6px; margin-top: 12px; }
  .iv {
    background: #1e293b; border: 1px solid #334155; border-radius: 4px; padding: 7px;
    text-align: center; font-family: ui-monospace, monospace; font-size: 0.8rem;
  }
  .iv.act { border-color: #60a5fa; background: #1e3a8a; color: #fff; font-weight: 700; }
  .iv.done { border-color: #10b981; color: #6ee7b7; }
  .tap-bar {
    margin-top: 10px; padding-top: 10px; border-top: 1px solid #1e293b;
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 8px;
    font-size: 0.79rem; color: #94a3b8;
  }
</style>
</head>
<body>
<div class="box">
  <div class="top">
    <div>
      <div style="font-size:0.7rem; text-transform:uppercase; letter-spacing:0.06em; color:#94a3b8; font-weight:700;">Fiscal Sonoro Automatizado</div>
      <div id="statusLbl" style="font-size:0.95rem; font-weight:700; margin-top:2px;">Pronto para iniciar</div>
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
    <div class="iv" id="iv0">1º Tempo<br><span id="c0">—</span></div>
    <div class="iv" id="iv1">2º Tempo<br><span id="c1">—</span></div>
    <div class="iv" id="iv2">3º Tempo<br><span id="c2">—</span></div>
    <div class="iv" id="iv3">4º Tempo<br><span id="c3">—</span></div>
    <div class="iv" id="iv4">5º Tempo<br><span id="c4">—</span></div>
  </div>

  <div class="tap-bar">
    <span>Cadência digital opcional (aperte <strong>ESPAÇO</strong> ou clique no botão durante a execução para medir ritmo na tela):</span>
    <button class="btn b-slate" onmousedown="registrarTraco()">Registrar Traço [Espaço]</button>
  </div>
</div>

<script>
let timer = null, dur = 60, left = 0, step = 0, running = false;
let counts = [0,0,0,0,0];

function falar(txt, freq=880) {
  try {
    const ctx = new (window.AudioContext || window.webkitAudioContext)();
    const o = ctx.createOscillator(), g = ctx.createGain();
    o.frequency.value = freq; o.connect(g); g.connect(ctx.destination);
    o.start(); g.gain.exponentialRampToValueAtTime(0.0001, ctx.currentTime + 0.2); o.stop(ctx.currentTime + 0.2);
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
  counts = [0,0,0,0,0];
  document.getElementById('btnStop').style.display = 'inline-block';
  document.getElementById('statusLbl').textContent = rotulo + ' — 1º Tempo em curso';
  document.getElementById('clk').textContent = fmt(left);
  atualizarCaixas();
  falar('Começar!', 780);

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
        document.getElementById('statusLbl').textContent = 'Tempo encerrado. Preencha a contagem dos 5 tempos abaixo.';
        falar('Pare! Largue o lápis.', 440);
      }
    }
  }, 1000);
}

function parar() {
  clearInterval(timer); running = false;
  document.getElementById('btnStop').style.display = 'none';
  document.getElementById('statusLbl').textContent = 'Sessão interrompida.';
}

function atualizarCaixas() {
  for (let i = 0; i < 5; i++) {
    const el = document.getElementById('iv' + i);
    el.className = 'iv' + (i === step && running ? ' act' : (i < step ? ' done' : ''));
    document.getElementById('c' + i).textContent = counts[i] > 0 ? (counts[i] + ' tr.') : '—';
  }
}

function registrarTraco() {
  if (!running || step > 4) return;
  counts[step]++;
  document.getElementById('c' + step).textContent = counts[step] + ' tr.';
}

document.addEventListener('keydown', (e) => {
  if (e.code === 'Space' && running) { e.preventDefault(); registrarTraco(); }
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
</script>
</body>
</html>"""

    components.html(html_fiscal, height=205, scrolling=False)

    st.markdown("**Contagem dos 5 Tempos (insira a soma de traços de cada minuto para cálculo do NOR)**")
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
        height=230,
        margin=dict(l=15, r=15, t=18, b=18),
    )
    st.plotly_chart(fig, width="stretch")

    st.caption(
        f"Produtividade: {res['faixa_prod'][0]} ({res['faixa_prod'][2]})  |  "
        f"Oscilação: {res['faixa_nor'][0]} ({res['faixa_nor'][2]})"
    )

    rotulo_btn = "Registrar Palográfico e Avançar Etapa" if modo_bateria else "Salvar Resultado no Histórico"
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
