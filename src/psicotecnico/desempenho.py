"""
Aba 4: Painel "Meu Desempenho & Histórico de Treinos" do Portal Psicotécnico PPRN.
Exibe evolução de percentis, resumo por competência da Tabela 15.1 e permite
Exportar / Importar o histórico em JSON para o candidato acompanhar sua evolução diária.
"""

import json
import pandas as pd
import plotly.graph_objects as go
import streamlit as st


def render_aba_desempenho():
    """Renderiza o painel analítico de histórico de simulados do candidato."""
    st.subheader("📊 Meu Desempenho & Evolução nos Simulados")

    hist = st.session_state.setdefault("psico_historico", [])

    with st.expander("💾 Salvar ou Restaurar Seu Histórico Entre Sessões (Backup em Arquivo JSON)", expanded=False):
        c_exp, c_imp = st.columns(2)
        with c_exp:
            st.caption("Baixe seu histórico atual para continuar acompanhando sua evolução amanhã:")
            dados_json = json.dumps(hist, ensure_ascii=False, indent=2)
            st.download_button(
                "⬇️ Baixar Meu Histórico de Treinos (.json)",
                data=dados_json.encode("utf-8"),
                file_name="meu_historico_psicotecnico_pprn.json",
                mime="application/json",
                width="stretch",
                disabled=(len(hist) == 0),
            )
        with c_imp:
            arq = st.file_uploader("Restaurar arquivo .json salvo anteriormente:", type=["json"], key="psico_up_hist")
            if arq is not None:
                try:
                    carregado = json.loads(arq.read().decode("utf-8"))
                    if isinstance(carregado, list):
                        st.session_state["psico_historico"] = carregado
                        st.success(f"✅ {len(carregado)} registros restaurados com sucesso!")
                        st.rerun()
                except Exception:
                    st.error("Arquivo JSON inválido.")

    if not hist:
        st.info(
            "📭 Você ainda não registrou simulados concluídos nesta sessão. "
            "Realize a **Bateria Padrão** na 1ª aba ou qualquer **Simulado Personalizado** na 2ª aba para visualizar seus gráficos de evolução aqui!"
        )
        return

    total_sim = len(hist)
    aptos_sim = sum(1 for h in hist if h.get("apto"))
    taxa_aprov = (aptos_sim / total_sim) * 100.0
    media_pct = sum(h.get("percentil", 0) for h in hist) / total_sim

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Exames Concluídos", str(total_sim))
    k2.metric("Taxa de Aptidão", f"{taxa_aprov:.1f}%", f"{aptos_sim}/{total_sim} aptos")
    k3.metric("Percentil Médio", f"P{media_pct:.0f}", "Meta segura ≥ P40")
    ultimo = hist[-1]
    k4.metric("Último Exame", f"P{ultimo.get('percentil', 0)}", "APTO" if ultimo.get("apto") else "TREINAR")

    # Gráfico de evolução dos percentis ao longo dos treinos
    fig = go.Figure()
    x_labels = [f"#{i+1} {h.get('subtipo', '')[:6].upper()}" for i, h in enumerate(hist)]
    y_pcts = [h.get("percentil", 0) for h in hist]
    cores_pts = ["#198754" if h.get("apto") else "#dc3545" for h in hist]

    fig.add_trace(go.Scatter(
        x=x_labels,
        y=y_pcts,
        mode="lines+markers+text",
        text=[f"P{v}" for v in y_pcts],
        textposition="top center",
        line=dict(color="#0d6efd", width=2.5),
        marker=dict(size=11, color=cores_pts, line=dict(width=1.5, color="#ffffff")),
        name="Percentil Obtido",
    ))
    fig.add_hline(y=30, line_dash="dash", line_color="#dc3545", annotation_text="Linha de Corte Padrão (P30)")
    fig.update_layout(
        title=dict(text="Curva de Evolução de Percentil ao Longo dos Treinos", font=dict(size=13, color="#212529")),
        yaxis=dict(range=[0, 105], title="Percentil Estimado", gridcolor="#dee2e6"),
        xaxis=dict(gridcolor="#dee2e6"),
        template="plotly_white",
        height=290,
        margin=dict(l=15, r=15, t=35, b=25),
    )
    st.plotly_chart(fig, width="stretch")

    # Tabela detalhada
    df_h = pd.DataFrame([
        {
            "#": idx + 1,
            "Área (Edital)": h.get("categoria", ""),
            "Exame": h.get("exame", ""),
            "Acertos": h.get("acertos", 0),
            "Erros": h.get("erros", 0),
            "Omissões": h.get("omissoes", 0),
            "Pontos / Escore": h.get("pontos", 0),
            "Percentil": f"P{h.get('percentil', 0)}",
            "Resultado": "✅ Apto" if h.get("apto") else "⚠️ Treinar",
            "Observações": h.get("detalhe_extra", "—"),
        }
        for idx, h in enumerate(reversed(hist))
    ])
    st.dataframe(df_h, width="stretch", hide_index=True)

    if st.button("🗑️ Limpar Histórico da Sessão Atual", key="btn_clear_psico_hist"):
        st.session_state["psico_historico"] = []
        st.rerun()
