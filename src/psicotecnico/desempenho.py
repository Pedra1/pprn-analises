"""
Seção de Histórico Automático (localStorage do navegador, sem necessidade de copiar/colar)
+ Histórico Consolidado da Sessão Python/Baterias, com exportação e restauração em JSON.
"""

import json
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
import streamlit.components.v1 as components


def render_aba_desempenho():
    """Renderiza o painel automático client-side (localStorage) + histórico de baterias."""
    st.markdown(
        """
        <div class="ws-panel">
            <div class="ws-panel-header">
                <span class="ws-panel-title">Painel Automático de Evolução (Salvo Automaticamente no Navegador)</span>
                <span class="ws-code">AUTO-SYNC</span>
            </div>
            <div style="font-size:0.83rem; color:#475569;">
                Todo simulado concluído no <strong>Catálogo de Testes</strong> ou nas <strong>Baterias</strong> é gravado
                automaticamente no armazenamento local do seu navegador — sem precisar copiar ou colar códigos —
                e permanece disponível quando você retornar amanhã.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    html_auto_dash = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<style>
  * { box-sizing: border-box; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }
  body { margin: 0; padding: 2px; background: #f8fafc; color: #0f172a; }
  .shell { background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; padding: 14px; }
  .kpis { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 10px; margin-bottom: 12px; }
  .kpi { border: 1px solid #cbd5e1; border-radius: 5px; padding: 9px 12px; background: #f8fafc; }
  .kl { font-size: 0.7rem; font-weight: 700; text-transform: uppercase; color: #64748b; }
  .kv { font-family: ui-monospace, Consolas, monospace; font-size: 1.3rem; font-weight: 800; color: #0f172a; margin-top: 2px; }
  .ks { font-size: 0.74rem; color: #475569; margin-top: 2px; }
  .chart-box { border: 1px solid #e2e8f0; border-radius: 5px; padding: 10px; margin-bottom: 12px; background: #fcfcfd; }
  table { width: 100%; border-collapse: collapse; font-size: 0.8rem; }
  th, td { border-bottom: 1px solid #e2e8f0; padding: 7px 8px; text-align: left; }
  th { background: #f1f5f9; font-size: 0.72rem; text-transform: uppercase; color: #334155; }
  .tag-ok { background: #dcfce7; color: #14532d; padding: 2px 7px; border-radius: 4px; font-weight: 700; font-size: 0.72rem; }
  .tag-no { background: #fee2e2; color: #991b1b; padding: 2px 7px; border-radius: 4px; font-weight: 700; font-size: 0.72rem; }
  .toolbar { display: flex; justify-content: space-between; align-items: center; gap: 8px; flex-wrap: wrap; margin-bottom: 10px; }
  .btn { cursor: pointer; border-radius: 4px; font-weight: 600; font-size: 0.78rem; padding: 6px 11px; border: 1px solid #cbd5e1; background: #fff; color: #0f172a; }
  .btn-dark { background: #0f172a; color: #fff; border-color: #0f172a; }
  .btn-red { background: #fef2f2; color: #991b1b; border-color: #fecaca; }
  .empty { text-align: center; padding: 28px 16px; color: #64748b; font-size: 0.86rem; }
</style>
</head>
<body>
<div class="shell">
  <div class="toolbar">
    <strong style="font-size:0.9rem;">Registros Automáticos do Navegador</strong>
    <div style="display:flex; gap:6px; flex-wrap:wrap;">
      <button class="btn btn-dark" onclick="exportJson()">Exportar Backup (.json)</button>
      <label class="btn" style="display:inline-block;">Importar (.json)<input type="file" accept=".json" onchange="importJson(event)" style="display:none;"/></label>
      <button class="btn btn-red" onclick="clearAll()">Limpar Tudo</button>
    </div>
  </div>
  <div id="content"></div>
</div>
<script>
const KEY = 'pprn_psico_auto_hist_v2';
function loadHist() {
  try { return JSON.parse(localStorage.getItem(KEY) || '[]'); } catch(e) { return []; }
}
function saveHist(arr) {
  try { localStorage.setItem(KEY, JSON.stringify(arr)); } catch(e) {}
}

function renderChart(hist) {
  const recent = hist.slice(-20);
  const W = 760, H = 175, padL = 38, padR = 16, padT = 16, padB = 28;
  const plotW = W - padL - padR, plotH = H - padT - padB;
  const yOf = p => padT + plotH * (1 - Math.max(0, Math.min(100, p)) / 100);
  const xOf = (i, n) => n <= 1 ? padL + plotW / 2 : padL + (i / (n - 1)) * plotW;

  let grid = '';
  for (const val of [0, 30, 50, 75, 100]) {
    const y = yOf(val);
    const stroke = val === 30 ? '#dc2626' : '#e2e8f0';
    const dash = val === 30 ? 'stroke-dasharray="5,4"' : '';
    grid += `<line x1="${padL}" y1="${y}" x2="${W-padR}" y2="${y}" stroke="${stroke}" ${dash} stroke-width="${val===30?1.5:1}"/>`;
    grid += `<text x="${padL-6}" y="${y+3}" text-anchor="end" font-size="10" fill="${val===30?'#dc2626':'#64748b'}">P${val}</text>`;
  }

  let pts = [];
  let dots = '';
  recent.forEach((h, i) => {
    const x = xOf(i, recent.length), y = yOf(h.pct || 0);
    pts.push(`${x.toFixed(1)},${y.toFixed(1)}`);
    const col = h.apto ? '#16a34a' : '#dc2626';
    dots += `<circle cx="${x}" cy="${y}" r="4.5" fill="${col}" stroke="#fff" stroke-width="1.5"/>`;
    dots += `<text x="${x}" y="${H-8}" text-anchor="middle" font-size="9" fill="#475569">${(h.sigla||'').slice(0,7)}</text>`;
  });
  const poly = pts.length > 1 ? `<polyline points="${pts.join(' ')}" fill="none" stroke="#0f172a" stroke-width="2"/>` : '';
  return `<svg viewBox="0 0 ${W} ${H}" style="width:100%; height:175px; display:block;">${grid}${poly}${dots}</svg>`;
}

function render() {
  const hist = loadHist();
  const box = document.getElementById('content');
  if (!hist.length) {
    box.innerHTML = '<div class="empty">Nenhum simulado concluído automaticamente neste navegador ainda. Finalize qualquer teste no <strong>Catálogo de Testes</strong> ou nas <strong>Baterias</strong> para ver seus indicadores aqui na hora.</div>';
    return;
  }
  const n = hist.length;
  const aptos = hist.filter(h => h.apto).length;
  const media = Math.round(hist.reduce((s, h) => s + (Number(h.pct) || 0), 0) / n);
  const last = hist[n - 1];

  let rows = '';
  hist.slice().reverse().forEach((h, idx) => {
    rows += `<tr>
      <td style="font-family:ui-monospace,monospace;color:#64748b;">${n - idx}</td>
      <td>${h.data || '—'}</td>
      <td><strong>${h.sigla || ''}</strong></td>
      <td>${h.cat || ''}</td>
      <td style="font-family:ui-monospace,monospace;">${h.P ?? 0}</td>
      <td style="font-family:ui-monospace,monospace;">P${h.pct ?? 0}</td>
      <td><span class="${h.apto ? 'tag-ok' : 'tag-no'}">${h.apto ? 'APTO' : 'TREINAR'}</span></td>
      <td style="color:#475569;">${h.det || '—'}</td>
    </tr>`;
  });

  box.innerHTML = `
    <div class="kpis">
      <div class="kpi"><div class="kl">Provas Concluídas</div><div class="kv">${n}</div><div class="ks">Persistido no navegador</div></div>
      <div class="kpi"><div class="kl">Taxa de Aptidão</div><div class="kv">${((aptos/n)*100).toFixed(1)}%</div><div class="ks">${aptos} de ${n} no perfil</div></div>
      <div class="kpi"><div class="kl">Percentil Médio</div><div class="kv">P${media}</div><div class="ks">Linha de corte: P30</div></div>
      <div class="kpi"><div class="kl">Último Exame</div><div class="kv">P${last.pct ?? 0}</div><div class="ks">${last.sigla} (${last.apto ? 'APTO' : 'TREINAR'})</div></div>
    </div>
    <div class="chart-box">
      <div style="font-size:0.74rem;font-weight:700;color:#475569;text-transform:uppercase;margin-bottom:4px;">Evolução de Percentil (Últimas 20 Provas • Tracejado Vermelho = Corte P30)</div>
      ${renderChart(hist)}
    </div>
    <div style="max-height:280px; overflow-y:auto;">
      <table>
        <thead><tr><th>#</th><th>Data/Hora</th><th>Prova</th><th>Competência</th><th>Escore</th><th>Percentil</th><th>Status</th><th>Detalhes</th></tr></thead>
        <tbody>${rows}</tbody>
      </table>
    </div>
  `;
}

function exportJson() {
  const data = JSON.stringify(loadHist(), null, 2);
  const blob = new Blob([data], {type: 'application/json'});
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'meu_historico_psicotecnico_pprn.json';
  a.click();
}

function importJson(ev) {
  const f = ev.target.files[0];
  if (!f) return;
  const r = new FileReader();
  r.onload = () => {
    try {
      const parsed = JSON.parse(r.result);
      if (Array.isArray(parsed)) { saveHist(parsed); render(); }
    } catch(e) {}
  };
  r.readAsText(f);
}

function clearAll() {
  if (confirm('Limpar todos os registros salvos automaticamente neste navegador?')) {
    saveHist([]);
    render();
  }
}

render();
</script>
</body>
</html>"""

    components.html(html_auto_dash, height=580, scrolling=True)

    # Histórico adicional sincronizado na sessão Python (Baterias Sequenciais & Palográfico)
    hist = st.session_state.setdefault("psico_historico", [])
    if hist:
        st.markdown("##### Registros Consolidados em Baterias Sequenciais (Sessão Atual)")
        df_h = pd.DataFrame([
            {
                "#": idx + 1,
                "Competência": h.get("categoria", ""),
                "Instrumento": h.get("exame", ""),
                "Escore": h.get("pontos", 0),
                "Percentil": f"P{h.get('percentil', 0)}",
                "Situação": "APTO" if h.get("apto") else "TREINAR",
                "Detalhe": h.get("detalhe_extra", "—"),
            }
            for idx, h in enumerate(reversed(hist))
        ])
        st.dataframe(df_h, width="stretch", hide_index=True)

        c1, c2 = st.columns(2)
        with c1:
            st.download_button(
                "Baixar Registros de Bateria (.json)",
                data=json.dumps(hist, ensure_ascii=False, indent=2).encode("utf-8"),
                file_name="baterias_psicotecnico_pprn.json",
                mime="application/json",
                width="stretch",
            )
        with c2:
            if st.button("Limpar Registros da Sessão Python", key="btn_clear_psico_hist", width="stretch"):
                st.session_state["psico_historico"] = []
                st.rerun()
