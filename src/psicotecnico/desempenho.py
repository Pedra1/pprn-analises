"""
Seção de Histórico da Sessão e Curva de Evolução de Percentis.
"""

import json
import pandas as pd
import plotly.graph_objects as go
import streamlit as st


def render_aba_desempenho():
    """Renderiza histórico de provas concluídas, gráfico de evolução e backup JSON."""
    hist = st.session_state.setdefault("psico_historico", [])

    with st.expander("Exportar ou Restaurar Histórico em Arquivo JSON", expanded=False):
        c_exp, c_imp = st.columns(2)
        with c_exp:
            dados_json = json.dumps(hist, ensure_ascii=False, indent=2)
            st.download_button(
                "Baixar Histórico (.json)",
                data=dados_json.encode("utf-8"),
                file_name="historico_psicotecnico_pprn.json",
                mime="application/json",
                width="stretch",
                disabled=(len(hist) == 0),
            )
        with c_imp:
            arq = st.file_uploader("Carregar arquivo .json salvo:", type=["json"], key="psico_up_hist")
            if arq is not None:
                try:
                    carregado = json.loads(arq.read().decode("utf-8"))
                    if isinstance(carregado, list):
                        st.session_state["psico_historico"] = carregado
                        st.success(f"{len(carregado)} registros carregados.")
                        st.rerun()
                except Exception:
                    st.error("Arquivo JSON inválido.")

    if not hist:
        st.markdown(
            """
            <div class="ws-panel">
                <div class="ws-panel-header">
                    <span class="ws-panel-title">Nenhum resultado salvo nesta sessão</span>
                    <span class="ws-code">0 REGISTROS</span>
                </div>
                <div style="font-size:0.84rem; color:#475569;">
                    Conclua qualquer prova em <strong>Baterias de Simulado</strong> ou no <strong>Catálogo de Testes</strong>,
                    copie o código gerado ao final da folha e clique em <em>Salvar no Histórico</em> para acompanhar sua curva de evolução.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        return

    total_sim = len(hist)
    aptos_sim = sum(1 for h in hist if h.get("apto"))
    taxa_aprov = (aptos_sim / total_sim) * 100.0
    media_pct = sum(h.get("percentil", 0) for h in hist) / total_sim

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Provas Registradas", str(total_sim))
    k2.metric("Índice de Aptidão", f"{taxa_aprov:.1f}%", f"{aptos_sim}/{total_sim}")
    k3.metric("Percentil Médio", f"P{media_pct:.0f}", "Meta ≥ P40")
    ultimo = hist[-1]
    k4.metric("Último Registro", f"P{ultimo.get('percentil', 0)}", "APTO" if ultimo.get("apto") else "ABAIXO DO CORTE")

    fig = go.Figure()
    x_labels = [f"#{i+1} {h.get('exame', '')[:10]}" for i, h in enumerate(hist)]
    y_pcts = [h.get("percentil", 0) for h in hist]
    cores_pts = ["#16a34a" if h.get("apto") else "#dc2626" for h in hist]

    fig.add_trace(
        go.Scatter(
            x=x_labels,
            y=y_pcts,
            mode="lines+markers+text",
            text=[f"P{v}" for v in y_pcts],
            textposition="top center",
            line=dict(color="#0f172a", width=2.2),
            marker=dict(size=10, color=cores_pts, line=dict(width=1.5, color="#ffffff")),
        )
    )
    fig.add_hline(y=30, line_dash="dash", line_color="#dc2626", annotation_text="Corte Padrão (P30)")
    fig.update_layout(
        yaxis=dict(range=[0, 105], title="Percentil", gridcolor="#e2e8f0"),
        xaxis=dict(gridcolor="#e2e8f0"),
        template="plotly_white",
        height=275,
        margin=dict(l=15, r=15, t=22, b=20),
    )
    st.plotly_chart(fig, width="stretch")

    df_h = pd.DataFrame([
        {
            "#": idx + 1,
            "Competência": h.get("categoria", ""),
            "Instrumento": h.get("exame", ""),
            "Acertos": h.get("acertos", 0),
            "Erros": h.get("erros", 0),
            "Omissões": h.get("omissoes", 0),
            "Escore": h.get("pontos", 0),
            "Percentil": f"P{h.get('percentil', 0)}",
            "Situação": "APTO" if h.get("apto") else "TREINAR",
            "Detalhe": h.get("detalhe_extra", "—"),
        }
        for idx, h in enumerate(reversed(hist))
    ])
    st.dataframe(df_h, width="stretch", hide_index=True)

    if st.button("Limpar Histórico da Sessão", key="btn_clear_psico_hist"):
        st.session_state["psico_historico"] = []
        st.rerun()
