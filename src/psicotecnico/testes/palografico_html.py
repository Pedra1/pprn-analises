"""
Estação de Treinamento Expressivo & Ritmo Psicomotor (Mecânica de Traços Sob Comando de Tempo):
1. Fiscal Virtual com Voz (Web Speech API + Sinais Sonoros):
   - Bloco de Treino Oficial: 5 tempos de 30 segundos (2m30s) com comando "SINAL / TRAÇO!"
   - Bloco Oficial de Exame: 5 tempos de 60 segundos (5m00s) com comando "SINAL / TRAÇO!"
   Ideal para o candidato treinar em casa com FOLHA SULFITE A4 SEM PAUTA e LÁPIS PRETO Nº 2
   (exigido expressamente no Item 15.5.1 do Edital PPRN!).
2. Modo Cadência Digital na Tela (Tecla ESPAÇO ou Clique) para aferir regularidade rítmica instantânea.
3. Calculadora Científica de Produtividade Total, Índice NOR (Nível de Oscilação Rítmica),
   Diagnóstico da Curva de Fadiga/Trabalho e Checklist de Qualidade Gráfica.
"""

import plotly.graph_objects as go
import streamlit as st
import streamlit.components.v1 as components


def calcular_metricas_ritmo(tempos: list[int]):
    """
    Calcula Produtividade Total, Média por Tempo, NOR (Nível de Oscilação Rítmica)
    e classifica a Curva de Trabalho/Fadiga nos 5 intervalos.
    Fórmula clássica da psicometria expressiva:
        Produtividade = T1 + T2 + T3 + T4 + T5
        SomaDiferencas = |T2-T1| + |T3-T2| + |T4-T3| + |T5-T4|
        NOR = (SomaDiferencas * 100) / Produtividade
    """
    total = sum(tempos)
    if total <= 0:
        return None

    diffs = [abs(tempos[i + 1] - tempos[i]) for i in range(len(tempos) - 1)]
    soma_diffs = sum(diffs)
    nor = round((soma_diffs * 100.0) / total, 2)
    media = round(total / len(tempos), 1)

    # Classificação de Produtividade (referência de treino para 5 min em adultos/concursos)
    if total < 320:
        faixa_prod = ("Baixa / Lenta", "danger", "Ritmo abaixo da média habitual em seleção policial (risco de baixa energia/iniciativa).")
    elif total < 450:
        faixa_prod = ("Média-Inferior", "warning", "Produtividade limítrofe; busque cadência fluida próxima de 100 a 145 traços/min sem perder qualidade.")
    elif total <= 780:
        faixa_prod = ("Adequada / Equilibrada (Faixa Ideal)", "success", "Excelente volume de produção com velocidade compatível com boa qualidade gráfica!")
    elif total <= 950:
        faixa_prod = ("Alta / Rápida", "primary", "Produção elevada; certifique-se de que os traços mantêm tamanho (~7 mm), paralelismo e retidão.")
    else:
        faixa_prod = ("Muito Alta (Alerta de Precipitação)", "warning", "Cuidado: velocidade extrema costuma deformar o traçado, gerar ganchos e indicar impulsividade.")

    # Classificação do NOR (Nível de Oscilação Rítmica — parâmetros normativos adultos)
    if nor < 0.9:
        faixa_nor = ("Rigidez Excessiva (NOR < 0,9)", "warning", "Variação quase nula entre os minutos; evite contar traços mentalmente durante a execução!")
    elif nor <= 8.5:
        faixa_nor = ("Estabilidade Rítmica Ideal (0,9 ≤ NOR ≤ 8,5)", "success", "Excelente equilíbrio emocional, resistência à fadiga e constância produtiva!")
    elif nor <= 13.0:
        faixa_nor = ("Oscilação Moderada (8,5 < NOR ≤ 13,0)", "warning", "Oscilação aceitável, porém próxima ao limite; treine manter o mesmo compasso do 1º ao 5º minuto.")
    else:
        faixa_nor = ("Instabilidade Rítmica Elevada (NOR > 13,0)", "danger", "Oscilação brusca entre os tempos (indício de vulnerabilidade à fadiga, ansiedade ou irregularidade).")

    # Diagnóstico da Curva nos 5 tempos
    t1, t2, t3, t4, t5 = tempos
    inicio = (t1 + t2) / 2.0
    meio = t3
    fim = (t4 + t5) / 2.0

    if max(tempos) - min(tempos) <= max(8, total * 0.03):
        curva = ("Curva Estável / Constante", "Ritmo uniforme do início ao fim — padrão altamente favorável para controle emocional.")
    elif fim > inicio * 1.08 and t5 >= t1:
        curva = ("Curva Ascendente (Aquecimento/Adaptação)", "Rendimento cresce ao longo da tarefa, demonstrando boa adaptação e dinamismo.")
    elif fim < inicio * 0.88:
        curva = ("Curva Descendente (Fadiga)", "Queda acentuada nos minutos finais. Treine resistência muscular do punho e postura.")
    elif meio < inicio * 0.92 and meio < fim * 0.92:
        curva = ("Curva Côncava / Em 'U'", "Queda no meio com recuperação final (reação a cansaço momentâneo seguida de esforço voluntário).")
    elif meio > inicio * 1.08 and meio > fim * 1.08:
        curva = ("Curva Convexa / Parabólica", "Arranque forte até o meio seguido de perda de fôlego nos minutos finais.")
    else:
        curva = ("Curva Oscilante / Irregular", "Alternância de picos e quedas entre os minutos; foque na respiração constante.")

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
    """Renderiza o Fiscal Virtual Sonoro (5x30s / 5x60s) + Calculadora Automática de NOR."""
    st.markdown("""
    <div class="card bg-light border-start border-4 border-primary p-3 rounded-3 mb-3">
        <div class="fw-bold text-primary mb-1">
            <i class="bi bi-pencil-fill me-1"></i> Como treinar igual ao dia da Avaliação Psicológica (Item 15.5.1 do Edital PPRN)
        </div>
        <div style="font-size:0.89rem; line-height:1.55; color:#212529;">
            No dia <strong>17/01/2027</strong>, o Edital exige que você leve <strong>Lápis Preto nº 2</strong>. Nos testes expressivos de ritmo (como o Palográfico),
            você recebe uma <strong>folha sulfite sem pauta</strong> e faz traços verticais contínuos da esquerda para a direita (~7 mm de altura, ~2,5 a 3 mm de distância).
            A cada <strong>1 minuto exato</strong>, o psicólogo comanda em voz alta: <strong>"SINAL!"</strong> (ou <strong>"TRAÇO!"</strong>) — nesse instante você faz um pequeno
            traço horizontal (<code>—</code>) e continua imediatamente os traços verticais!<br>
            👉 <strong>Pegue agora uma folha A4 branca e um lápis nº 2</strong>, dê o Play no <strong>Fiscal Virtual com Voz</strong> abaixo (ou use o Modo Cadência Digital na tela) e depois insira a contagem dos seus 5 tempos na calculadora!
        </div>
    </div>
    """, unsafe_allow_html=True)

    html_fiscal = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<style>
  * { box-sizing: border-box; font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; }
  body { margin: 0; padding: 6px; background: #f8f9fa; color: #212529; }
  .box { background: #fff; border: 1px solid #dee2e6; border-top: 4px solid #198754; border-radius: 10px; padding: 14px 16px; }
  .row-flex { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px; }
  .clock { font-size: 2rem; font-weight: 800; font-variant-numeric: tabular-nums; background: #e6fcf5; color: #087f5b; border: 2px solid #63e6be; border-radius: 8px; padding: 6px 18px; min-width: 155px; text-align: center; }
  .clock.flash { background: #fff3cd; color: #d9480f; border-color: #ffc107; transform: scale(1.06); }
  .btn { cursor: pointer; border: none; border-radius: 6px; font-weight: 700; padding: 9px 15px; font-size: 0.88rem; }
  .btn-green { background: #198754; color: #fff; }
  .btn-blue { background: #0d6efd; color: #fff; }
  .btn-red { background: #dc3545; color: #fff; }
  .btn-gray { background: #f1f3f5; color: #212529; border: 1px solid #ced4da; }
  .stage-pills { display: flex; gap: 6px; margin: 12px 0; flex-wrap: wrap; }
  .s-pill { flex: 1; min-width: 90px; padding: 8px; border-radius: 6px; border: 1px solid #dee2e6; background: #f8f9fa; text-align: center; font-size: 0.82rem; font-weight: 700; }
  .s-pill.active { background: #d1e7dd; border: 2px solid #198754; color: #0f5132; }
  .s-pill.done { background: #e7f1ff; border-color: #9ec5fe; color: #084298; }
  .tap-zone {
    margin-top: 10px; padding: 14px; border: 2px dashed #adb5bd; border-radius: 8px;
    background: #f8f9fa; text-align: center; cursor: pointer; user-select: none;
  }
  .tap-zone:active { background: #e7f1ff; border-color: #0d6efd; }
</style>
</head>
<body>
<div class="box">
  <div class="row-flex">
    <div>
      <span style="background:#d1e7dd;color:#0f5132;font-size:0.73rem;font-weight:800;padding:3px 9px;border-radius:50px;">🔊 FISCAL VIRTUAL COM COMANDO DE VOZ E ÁUDIO</span>
      <h3 style="margin:5px 0 2px 0; font-size:1.12rem;" id="modeLabel">Pronto para Iniciar Aplicação</h3>
      <div style="font-size:0.82rem; color:#6c757d;" id="statusMsg">Escolha Treino Prévio (5×30s) ou Exame Oficial (5×60s). Aumente o som!</div>
    </div>
    <div class="clock" id="clockEl">01:00</div>
  </div>

  <div class="stage-pills" id="pillsRow">
    <div class="s-pill" id="sp_0">1º Tempo<br><span id="cnt_0">-</span></div>
    <div class="s-pill" id="sp_1">2º Tempo<br><span id="cnt_1">-</span></div>
    <div class="s-pill" id="sp_2">3º Tempo<br><span id="cnt_2">-</span></div>
    <div class="s-pill" id="sp_3">4º Tempo<br><span id="cnt_3">-</span></div>
    <div class="s-pill" id="sp_4">5º Tempo<br><span id="cnt_4">-</span></div>
  </div>

  <div style="display:flex; flex-wrap:wrap; gap:8px; margin-bottom:8px;">
    <button class="btn btn-green" onclick="startFiscal(60)">▶️ Iniciar Exame Oficial (5 × 1 min = 5m00s)</button>
    <button class="btn btn-blue" onclick="startFiscal(30)">⏱️ Iniciar Bloco de Treino (5 × 30s = 2m30s)</button>
    <button class="btn btn-gray" onclick="testAudio()">🔊 Testar Voz do Fiscal</button>
    <button class="btn btn-red" onclick="stopFiscal()" id="btnStop" style="display:none;">⏹️ Interromper</button>
  </div>

  <div class="tap-zone" id="tapZone" onclick="registerDigitalStroke()">
    <strong>⌨️ MODO CADÊNCIA DIGITAL OPCIONAL (Sem Papel):</strong><br>
    <span style="font-size:0.82rem; color:#495057;">Se não estiver com papel e lápis agora, clique aqui ou aperte a tecla <strong>ESPAÇO</strong> ritmadamente durante os 5 tempos para medir seu NOR digital!</span>
  </div>
</div>

<script>
let intervalDur = 60;
let currentStage = 0;
let timerId = null;
let stageStart = 0;
let running = false;
let digitalCounts = [0, 0, 0, 0, 0];

function speakCommand(text, freq=880) {
  try {
    const ctx = new (window.AudioContext || window.webkitAudioContext)();
    const osc = ctx.createOscillator();
    const g = ctx.createGain();
    osc.frequency.value = freq;
    g.gain.setValueAtTime(0.25, ctx.currentTime);
    g.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.28);
    osc.connect(g); g.connect(ctx.destination);
    osc.start(); osc.stop(ctx.currentTime + 0.28);
  } catch(e) {}
  try {
    if ('speechSynthesis' in window) {
      window.speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(text);
      u.lang = "pt-BR";
      u.rate = 1.12;
      u.pitch = 1.0;
      window.speechSynthesis.speak(u);
    }
  } catch(e) {}
}

function testAudio() {
  speakCommand("Atenção candidatos! Teste de áudio do fiscal confirmado. Sinal!", 880);
}

function fmt(s) {
  const m = Math.floor(s / 60);
  const sec = s % 60;
  return String(m).padStart(2, "0") + ":" + String(sec).padStart(2, "0");
}

function updatePills() {
  for (let i = 0; i < 5; i++) {
    const el = document.getElementById(`sp_${i}`);
    el.className = "s-pill" + (i === currentStage && running ? " active" : (i < currentStage ? " done" : ""));
    document.getElementById(`cnt_${i}`).textContent = digitalCounts[i] > 0 ? `${digitalCounts[i]} toques` : (i < currentStage ? "Concluído" : "-");
  }
}

function startFiscal(secPerStage) {
  stopFiscal();
  intervalDur = secPerStage;
  currentStage = 0;
  digitalCounts = [0, 0, 0, 0, 0];
  running = true;
  document.getElementById("btnStop").style.display = "inline-block";
  document.getElementById("modeLabel").textContent = secPerStage === 60
    ? "Exame Oficial em Andamento (5 Tempos de 1 Minuto)"
    : "Treino Prévio em Andamento (5 Tempos de 30 Segundos)";
  document.getElementById("statusMsg").textContent = "1º Tempo ativo! Faça os traços verticais continuamente...";
  speakCommand("Atenção! Podem começar!", 784);
  stageStart = Date.now();
  updatePills();

  timerId = setInterval(() => {
    const elapsed = Math.floor((Date.now() - stageStart) / 1000);
    const rem = Math.max(0, intervalDur - elapsed);
    const clk = document.getElementById("clockEl");
    clk.textContent = fmt(rem);

    if (rem <= 0) {
      if (currentStage < 4) {
        currentStage++;
        stageStart = Date.now();
        clk.classList.add("flash");
        setTimeout(() => clk.classList.remove("flash"), 700);
        speakCommand("Sinal! Continue!", 988);
        document.getElementById("statusMsg").textContent = `🔔 SINAL! Faça o traço horizontal e siga no ${currentStage + 1}º Tempo!`;
        updatePills();
      } else {
        running = false;
        clearInterval(timerId);
        document.getElementById("btnStop").style.display = "none";
        speakCommand("Atenção, parar! Larguem o lápis sobre a mesa.", 440);
        currentStage = 5;
        updatePills();
        const sumDig = digitalCounts.reduce((a,b)=>a+b, 0);
        document.getElementById("statusMsg").innerHTML = sumDig > 0
          ? `✅ Tempo encerrado! Contagem digital registrada: <strong>${digitalCounts.join(" | ")}</strong> (Total: ${sumDig}). Digite abaixo na calculadora!`
          : `✅ Tempo encerrado! Conte agora os traços feitos em cada um dos 5 intervalos na sua folha A4 e insira abaixo na Calculadora de NOR!`;
      }
    }
  }, 150);
}

function stopFiscal() {
  running = false;
  if (timerId) clearInterval(timerId);
  document.getElementById("btnStop").style.display = "none";
  document.getElementById("statusMsg").textContent = "Aplicação interrompida/pronta.";
}

function registerDigitalStroke() {
  if (!running || currentStage >= 5) return;
  digitalCounts[currentStage]++;
  document.getElementById(`cnt_${currentStage}`).textContent = `${digitalCounts[currentStage]} toques`;
}

window.addEventListener("keydown", (e) => {
  if (e.code === "Space" && running) {
    e.preventDefault();
    registerDigitalStroke();
  }
});
</script>
</body>
</html>"""

    components.html(html_fiscal, height=315, scrolling=False)

    st.markdown("#### 🧮 Calculadora Científica de Produtividade, NOR & Curva de Fadiga")
    st.caption(
        "Conte quantos traços verticais você produziu em cada um dos 5 intervalos (separados pelos sinais horizontais `—`) "
        "e clique em **Analisar Meu Protocolo Expressivo**:"
    )

    ct1, ct2, ct3, ct4, ct5 = st.columns(5)
    with ct1:
        t1 = st.number_input("1º Tempo (T1)", min_value=1, max_value=400, value=118, step=1, key=f"{key_prefix}_t1")
    with ct2:
        t2 = st.number_input("2º Tempo (T2)", min_value=1, max_value=400, value=122, step=1, key=f"{key_prefix}_t2")
    with ct3:
        t3 = st.number_input("3º Tempo (T3)", min_value=1, max_value=400, value=120, step=1, key=f"{key_prefix}_t3")
    with ct4:
        t4 = st.number_input("4º Tempo (T4)", min_value=1, max_value=400, value=125, step=1, key=f"{key_prefix}_t4")
    with ct5:
        t5 = st.number_input("5º Tempo (T5)", min_value=1, max_value=400, value=123, step=1, key=f"{key_prefix}_t5")

    with st.expander("✅ Autoavaliação Qualitativa do Traçado no Papel (Marque o que observou na sua folha A4)", expanded=False):
        q1 = st.checkbox("Tamanho uniforme dos traços próximo de ~7 mm (sem aumentar nem diminuir bruscamente)", value=True, key=f"{key_prefix}_q1")
        q2 = st.checkbox("Traços verticais firmes e retos (sem inclinar para trás e sem tremores/ganchos nas pontas)", value=True, key=f"{key_prefix}_q2")
        q3 = st.checkbox("Linhas horizontais retas (sem 'cair/descer' no final da folha — sinal de fadiga/desânimo)", value=True, key=f"{key_prefix}_q3")
        q4 = st.checkbox("Margens esquerda/direita organizadas e pressão média do lápis (sem rasgar ou apagar demais)", value=True, key=f"{key_prefix}_q4")
        score_qual = sum([q1, q2, q3, q4])

    btn_lbl = "📊 Calcular NOR, Diagnosticar Curva e Avançar Etapa →" if modo_bateria else "📊 Calcular NOR & Diagnosticar Meu Ritmo"
    if st.button(btn_lbl, type="primary", width="stretch", key=f"{key_prefix}_btn_calc"):
        res = calcular_metricas_ritmo([int(t1), int(t2), int(t3), int(t4), int(t5)])
        if res:
            st.session_state[f"{key_prefix}_last_res"] = (res, score_qual)
            reg = {
                "categoria": "Controle Emocional & Ritmo",
                "exame": "Expressivo / Ritmo Psicomotor (5×1 min)",
                "subtipo": "palografico",
                "acertos": res["total"],
                "erros": int(round(res["nor"])),
                "omissoes": 4 - score_qual,
                "pontos": res["total"],
                "percentil": res["percentil"],
                "tempo_seg": 300,
                "apto": res["apto"] and score_qual >= 3,
                "corte_percentil": 30,
                "detalhe_extra": f"Produtividade={res['total']} | NOR={res['nor']} | {res['curva'][0]}",
            }
            st.session_state.setdefault("psico_historico", []).append(reg)
            if on_registro_callback:
                on_registro_callback(reg)

    if f"{key_prefix}_last_res" in st.session_state:
        res, score_qual = st.session_state[f"{key_prefix}_last_res"]
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Produtividade Total", f"{res['total']} traços", f"Média: {res['media']}/min")
        m2.metric("Índice NOR (Oscilação)", f"{res['nor']:.2f}", "Ideal: 0,9 a 8,5")
        m3.metric("Soma das Diferenças", f"{res['soma_diffs']}", f"Δ: {res['diffs']}")
        m4.metric("Qualidade Gráfica", f"{score_qual}/4 itens", "APTO SIMULADO" if (res["apto"] and score_qual >= 3) else "AJUSTAR")

        st.markdown(f"""
        <div class="card border-start border-4 border-{res['faixa_nor'][1]} p-3 rounded-3 mb-2 bg-white">
            <div><strong>🎯 Estabilidade Rítmica (NOR):</strong> <span class="text-{res['faixa_nor'][1]} fw-bold">{res['faixa_nor'][0]}</span> — {res['faixa_nor'][2]}</div>
            <div class="mt-1"><strong>⚡ Volume Produtivo:</strong> <span class="text-{res['faixa_prod'][1]} fw-bold">{res['faixa_prod'][0]}</span> — {res['faixa_prod'][2]}</div>
            <div class="mt-1"><strong>📈 Curva de Trabalho:</strong> <strong>{res['curva'][0]}</strong> — {res['curva'][1]}</div>
        </div>
        """, unsafe_allow_html=True)

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=["1º Min (T1)", "2º Min (T2)", "3º Min (T3)", "4º Min (T4)", "5º Min (T5)"],
            y=res["tempos"],
            mode="lines+markers+text",
            name="Traços por Minuto",
            text=[str(v) for v in res["tempos"]],
            textposition="top center",
            line=dict(color="#0d6efd", width=3),
            marker=dict(size=10, color="#0d6efd"),
        ))
        fig.add_hline(y=res["media"], line_dash="dash", line_color="#198754", annotation_text=f"Média ({res['media']})")
        fig.update_layout(
            title=dict(text="Curva de Ritmo e Resistência à Fadiga (5 Tempos)", font=dict(size=13, color="#212529")),
            yaxis=dict(title="Nº de Traços", range=[max(0, min(res["tempos"]) - 30), max(res["tempos"]) + 30], gridcolor="#dee2e6"),
            xaxis=dict(gridcolor="#dee2e6"),
            template="plotly_white",
            height=260,
            margin=dict(l=15, r=15, t=35, b=20),
        )
        st.plotly_chart(fig, width="stretch")
