"""
Aba: Análise Estatística do Resultado Preliminar do TAF (29/12/2026).
Apresenta desempenho por modalidade (mantendo Regulares e Sub Judice liminares
claramente separados), atrito por faixa de nota objetiva, impacto nas 200 vagas
imediatas, curva de posições ganhas no TAF, estimativa de recursos e explorador filtrável.
"""

import io
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.config import (
    TAF_REG_APTOS,
    TAF_REG_ATIVOS,
    TAF_REG_AUSENTES,
    TAF_REG_GESTANTES,
    TAF_REG_INAPTOS,
    TAF_SJ_APTOS,
    TAF_SJ_AUSENTES,
    TAF_SJ_AVALIADOS,
    TAF_SJ_FORA_BASE_OBJETIVA,
    TAF_SJ_INAPTOS,
    TAF_TOTAL_APTOS,
    TAF_TOTAL_AUSENTES,
    TAF_TOTAL_AVALIADOS,
    TAF_TOTAL_GESTANTES,
    TAF_TOTAL_INAPTOS,
)
from src.data_loader import normalizar_texto
from src.utils_ui import safe_fragment


_FONT_FAMILY = "Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif"


@st.cache_data(show_spinner=False)
def _gerar_excel_analise_taf(df_export: pd.DataFrame) -> bytes:
    """Gera bytes Excel (.xlsx) do recorte filtrado da aba Análise do TAF."""
    buf = io.BytesIO()
    with pd.ExcelWriter(buf, engine="openpyxl") as writer:
        df_export.to_excel(writer, index=False, sheet_name="Analise_TAF")
    return buf.getvalue()


def _pct(num: int, den: int) -> float:
    return (num / den * 100.0) if den > 0 else 0.0


def _fmt_pct(val: float) -> str:
    return f"{val:.1f}%".replace(".", ",")


def _linha_modalidade(nome_grupo: str, n_apto: int, n_gest: int, n_inapto: int, n_aus: int) -> dict:
    aval = n_apto + n_gest + n_inapto + n_aus
    presentes = n_apto + n_inapto  # gestantes terão nova data pelo Art. 4º
    elim = n_inapto + n_aus
    return {
        "Grupo": nome_grupo,
        "Avaliados": aval,
        "APTO": n_apto,
        "GESTANTE": n_gest,
        "INAPTO": n_inapto,
        "AUSENTE": n_aus,
        "% Abstenção": _fmt_pct(_pct(n_aus, aval)),
        "% Inaptidão (Presentes)": _fmt_pct(_pct(n_inapto, presentes)),
        "% Eliminação": _fmt_pct(_pct(elim, aval)),
        "_pct_apto": _pct(n_apto, aval),
        "_pct_gest": _pct(n_gest, aval),
        "_pct_inapto": _pct(n_inapto, aval),
        "_pct_aus": _pct(n_aus, aval),
    }


@safe_fragment
def render_tab_analise_taf(df_base: pd.DataFrame):
    """Renderiza a aba dedicada de análise estatística do Resultado Preliminar do TAF (29/12/2026)."""
    if "Status_TAF" not in df_base.columns:
        st.info("Os dados do Resultado Preliminar do TAF ainda não estão disponíveis na base.")
        return

    st.markdown(
        """<div class="ws-panel" style="border-left: 4px solid #1d4ed8;">
        <div class="ws-panel-header">
            <span class="ws-panel-title">Análise do Resultado Preliminar do TAF (29/12/2026)</span>
            <span class="ws-tag ws-tag-dark">RECURSOS: 30 E 31/12/2026</span>
        </div>
        <div style="font-size:0.86rem; color:#334155; line-height:1.55;">
            Leitura consolidada dos <strong>2.071 candidatos</strong> publicados no Anexo Único de 29/12/2026,
            mantendo <strong>regulares</strong> (1.883 no Anexo Único) e <strong>Sub Judice liminares</strong> (188)
            em recortes separados. Candidatos inaptos têm acesso aos vídeos de execução no portal do Instituto Avalia
            para fundamentar recurso até <strong>31/12/2026 (23h59)</strong>.
        </div>
        </div>""",
        unsafe_allow_html=True,
    )

    # Preparação das bases
    modalidades_reg = {
        "Ampla Concorrência (AC)",
        "Cota Étnico-Racial (ÉT-R)",
        "Cota PCD (PCD)",
    }
    is_sj = df_base["Is_Sub_Judice"].fillna(False).astype(bool)
    mask_reg_anx = (
        df_base["Modalidade_Convocacao_TAF"].isin(modalidades_reg)
        & (~is_sj)
        & (df_base["Status_TAF"].isin(["APTO", "GESTANTE", "INAPTO", "AUSENTE"]))
    )
    df_reg = df_base[mask_reg_anx].copy()
    df_sj_anx = df_base[is_sj & df_base["Status_TAF"].isin(["APTO", "GESTANTE", "INAPTO", "AUSENTE"])].copy()

    # 1. KPIs Executivos
    total_presentes = TAF_TOTAL_APTOS + TAF_TOTAL_INAPTOS  # exclui ausentes e 5 gestantes remarcadas
    pct_abst = _pct(TAF_TOTAL_AUSENTES, TAF_TOTAL_AVALIADOS)
    pct_inapt_pres = _pct(TAF_TOTAL_INAPTOS, total_presentes)
    total_ativos = TAF_REG_ATIVOS + TAF_SJ_APTOS

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.markdown(
            f"""<div class="stat-card kpi-accent-blue">
            <div class="stat-label"><i class="bi bi-clipboard2-data"></i> Avaliados (Anexo Único)</div>
            <div class="stat-value">{f"{TAF_TOTAL_AVALIADOS:,}".replace(",", ".")}</div>
            <div class="stat-sub">1.883 regulares + {TAF_SJ_AVALIADOS} Sub Judice</div>
            </div>""",
            unsafe_allow_html=True,
        )
    with k2:
        st.markdown(
            f"""<div class="stat-card kpi-accent-emerald">
            <div class="stat-label"><i class="bi bi-person-check-fill"></i> Ativos Pós-TAF</div>
            <div class="stat-value" style="color:#047857 !important;">{f"{total_ativos:,}".replace(",", ".")}</div>
            <div class="stat-sub stat-sub-ok">1.590 regulares + {TAF_SJ_APTOS} Sub Judice</div>
            </div>""",
            unsafe_allow_html=True,
        )
    with k3:
        st.markdown(
            f"""<div class="stat-card kpi-accent-amber">
            <div class="stat-label"><i class="bi bi-person-dash"></i> Abstenção (Ausentes)</div>
            <div class="stat-value">{_fmt_pct(pct_abst)}</div>
            <div class="stat-sub">{TAF_TOTAL_AUSENTES} ausentes ({TAF_REG_AUSENTES} reg. + {TAF_SJ_AUSENTES} SJ)</div>
            </div>""",
            unsafe_allow_html=True,
        )
    with k4:
        st.markdown(
            f"""<div class="stat-card" style="border-top: 3px solid #dc2626 !important;">
            <div class="stat-label"><i class="bi bi-x-circle" style="color:#dc2626 !important;"></i> Inaptidão entre Presentes</div>
            <div class="stat-value" style="color:#991b1b !important;">{_fmt_pct(pct_inapt_pres)}</div>
            <div class="stat-sub">{TAF_TOTAL_INAPTOS} inaptos de {f"{total_presentes:,}".replace(",", ".")} avaliados em pista</div>
            </div>""",
            unsafe_allow_html=True,
        )

    st.write("")

    # 2. Desempenho por Modalidade (Tabela + Gráfico Empilhado 100%)
    st.markdown("#### Desempenho por Modalidade (Regulares vs. Sub Judice)")
    linhas_mod = []
    for mod_key, mod_lbl in (
        ("Ampla Concorrência (AC)", "Ampla Concorrência (AC)"),
        ("Cota Étnico-Racial (ÉT-R)", "Reserva Étnico-Racial (ÉT-R)"),
        ("Cota PCD (PCD)", "Cota PCD"),
    ):
        sub = df_reg[df_reg["Modalidade_Convocacao_TAF"] == mod_key]
        vc = sub["Status_TAF"].value_counts()
        linhas_mod.append(
            _linha_modalidade(
                mod_lbl,
                int(vc.get("APTO", 0)),
                int(vc.get("GESTANTE", 0)),
                int(vc.get("INAPTO", 0)),
                int(vc.get("AUSENTE", 0)),
            )
        )

    linhas_mod.append(
        _linha_modalidade("Subtotal Regulares", TAF_REG_APTOS, TAF_REG_GESTANTES, TAF_REG_INAPTOS, TAF_REG_AUSENTES)
    )
    linhas_mod.append(
        _linha_modalidade("Sub Judice Liminares (Separado)", TAF_SJ_APTOS, 0, TAF_SJ_INAPTOS, TAF_SJ_AUSENTES)
    )
    linhas_mod.append(
        _linha_modalidade("Total Geral (Anexo Único)", TAF_TOTAL_APTOS, TAF_TOTAL_GESTANTES, TAF_TOTAL_INAPTOS, TAF_TOTAL_AUSENTES)
    )

    df_mod = pd.DataFrame(linhas_mod)
    cols_mod_show = [
        "Grupo",
        "Avaliados",
        "APTO",
        "GESTANTE",
        "INAPTO",
        "AUSENTE",
        "% Abstenção",
        "% Inaptidão (Presentes)",
        "% Eliminação",
    ]
    st.dataframe(df_mod[cols_mod_show], width="stretch", hide_index=True)

    df_plot_mod = df_mod[~df_mod["Grupo"].isin(["Subtotal Regulares", "Total Geral (Anexo Único)"])].iloc[::-1]
    fig_mod = go.Figure()
    for col_p, nome_p, cor_p in (
        ("_pct_apto", "APTO", "#059669"),
        ("_pct_gest", "GESTANTE (Art. 4º)", "#0284c7"),
        ("_pct_inapto", "INAPTO", "#dc2626"),
        ("_pct_aus", "AUSENTE", "#94a3b8"),
    ):
        fig_mod.add_trace(
            go.Bar(
                y=df_plot_mod["Grupo"],
                x=df_plot_mod[col_p],
                name=nome_p,
                orientation="h",
                marker_color=cor_p,
                text=[f"{v:.1f}%" if v >= 4.5 else "" for v in df_plot_mod[col_p]],
                textposition="inside",
                insidetextanchor="middle",
                textfont=dict(color="#ffffff", size=11, family=_FONT_FAMILY),
                hovertemplate="%{y}<br>" + nome_p + ": %{x:.1f}%<extra></extra>",
            )
        )
    fig_mod.update_layout(
        barmode="stack",
        xaxis=dict(title="Percentual (%)", range=[0, 100], gridcolor="#e2e8f0"),
        yaxis=dict(title=""),
        plot_bgcolor="#ffffff",
        paper_bgcolor="#ffffff",
        font=dict(family=_FONT_FAMILY, color="#0f172a"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        margin=dict(l=10, r=16, t=42, b=34),
        height=265,
    )
    st.plotly_chart(fig_mod, width="stretch")
    st.caption(
        "Nota: o percentual de inaptidão entre presentes considera apenas APTO + INAPTO (excluindo ausentes e as 5 candidatas gestantes que realizarão o TAF em nova data)."
    )

    st.write("")

    # 3. Atrito por Faixa de Nota Objetiva (Somente Regulares)
    st.markdown("#### Abstenção e Inaptidão por Faixa de Nota (Somente Regulares)")
    bins = [72, 99, 113, 118, 124, 129, 145]
    labels = ["73–99 pts", "100–113 pts", "114–118 pts", "119–124 pts", "125–129 pts", "130–138 pts"]
    df_reg["Faixa"] = pd.cut(df_reg["Nota Objetiva"], bins=bins, labels=labels)
    ct_fx = pd.crosstab(df_reg["Faixa"], df_reg["Status_TAF"])
    for c_req in ("APTO", "GESTANTE", "INAPTO", "AUSENTE"):
        if c_req not in ct_fx.columns:
            ct_fx[c_req] = 0

    linhas_fx = []
    for fx in labels:
        if fx not in ct_fx.index:
            continue
        r_fx = ct_fx.loc[fx]
        n_ap = int(r_fx["APTO"])
        n_ge = int(r_fx["GESTANTE"])
        n_in = int(r_fx["INAPTO"])
        n_au = int(r_fx["AUSENTE"])
        tot_fx = n_ap + n_ge + n_in + n_au
        pres_fx = n_ap + n_in
        linhas_fx.append(
            {
                "Faixa de Nota": fx,
                "Avaliados": tot_fx,
                "APTO": n_ap,
                "GESTANTE": n_ge,
                "INAPTO": n_in,
                "AUSENTE": n_au,
                "% Abstenção": _fmt_pct(_pct(n_au, tot_fx)),
                "% Inaptidão (Presentes)": _fmt_pct(_pct(n_in, pres_fx)),
                "_abst": _pct(n_au, tot_fx),
                "_inapt": _pct(n_in, pres_fx),
            }
        )
    df_fx = pd.DataFrame(linhas_fx)

    c_fx1, c_fx2 = st.columns([1.35, 1.0])
    with c_fx1:
        fig_fx = go.Figure()
        fig_fx.add_trace(
            go.Bar(
                x=df_fx["Faixa de Nota"],
                y=df_fx["_abst"],
                name="% Abstenção (Ausentes)",
                marker_color="#64748b",
                text=[_fmt_pct(v) for v in df_fx["_abst"]],
                textposition="outside",
                hovertemplate="%{x}<br>Abstenção: %{y:.1f}%<extra></extra>",
            )
        )
        fig_fx.add_trace(
            go.Bar(
                x=df_fx["Faixa de Nota"],
                y=df_fx["_inapt"],
                name="% Inaptidão (Presentes)",
                marker_color="#dc2626",
                text=[_fmt_pct(v) for v in df_fx["_inapt"]],
                textposition="outside",
                hovertemplate="%{x}<br>Inaptidão: %{y:.1f}%<extra></extra>",
            )
        )
        max_y = max(float(df_fx["_abst"].max()), float(df_fx["_inapt"].max()), 10.0)
        fig_fx.update_layout(
            barmode="group",
            yaxis=dict(title="Taxa (%)", range=[0, max_y * 1.25], gridcolor="#e2e8f0"),
            xaxis=dict(title=""),
            plot_bgcolor="#ffffff",
            paper_bgcolor="#ffffff",
            font=dict(family=_FONT_FAMILY, color="#0f172a"),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
            margin=dict(l=10, r=10, t=42, b=32),
            height=300,
        )
        st.plotly_chart(fig_fx, width="stretch")
    with c_fx2:
        st.dataframe(
            df_fx[["Faixa de Nota", "Avaliados", "APTO", "INAPTO", "AUSENTE", "% Abstenção", "% Inaptidão (Presentes)"]],
            width="stretch",
            hide_index=True,
            height=275,
        )

    st.write("")

    # 4. Impacto nas 200 Vagas Imediatas e Curva de Posições Ganhas no TAF
    st.markdown("#### Impacto nas 200 Vagas Imediatas e Ganho de Posições no TAF")
    v_ac = df_base[df_base["Modalidade_Vaga_Pos_TAF"] == "Vaga Imediata — Ampla (140 vagas)"].sort_values("Pos_Ampla_Pos_TAF")
    v_etn = df_base[df_base["Modalidade_Vaga_Pos_TAF"] == "Vaga Imediata — Cota Étnica (40 vagas)"].sort_values("Pos_Etnico_Pos_TAF")
    v_pcd = df_base[df_base["Modalidade_Vaga_Pos_TAF"] == "Vaga Imediata — Cota PCD (20 vagas)"].sort_values("Pos_PCD_Pos_TAF")

    ult_ac = int(v_ac["Posição_Geral"].max()) if not v_ac.empty else 140
    nota_ac = int(v_ac["Nota Objetiva"].min()) if not v_ac.empty else 0
    ult_etn = int(v_etn["Nova_Pos_Lista_Etnico_Definitivo"].max()) if not v_etn.empty else 40
    nota_etn = int(v_etn["Nota Objetiva"].min()) if not v_etn.empty else 0
    ult_pcd = int(v_pcd["Nova_Pos_Lista_PCD_Definitivo"].max()) if not v_pcd.empty else 20
    nota_pcd = int(v_pcd["Nota Objetiva"].min()) if not v_pcd.empty else 0

    top140_vc = df_base.sort_values("Posição_Geral").head(140)["Status_TAF"].value_counts()
    saidas_top140 = int(top140_vc.get("INAPTO", 0) + top140_vc.get("AUSENTE", 0))

    iv1, iv2, iv3 = st.columns(3)
    with iv1:
        st.markdown(
            f"""<div class="stat-card kpi-accent-blue">
            <div class="stat-label">Ampla (140 Vagas Imediatas)</div>
            <div class="stat-value" style="color:#1d4ed8 !important;">Até {ult_ac}º geral</div>
            <div class="stat-sub">Nota mín.: {nota_ac} pts • {saidas_top140} saídas no Top 140</div>
            </div>""",
            unsafe_allow_html=True,
        )
    with iv2:
        st.markdown(
            f"""<div class="stat-card kpi-accent-purple">
            <div class="stat-label">Cota Étnica (40 Vagas Imediatas)</div>
            <div class="stat-value" style="color:#6d28d9 !important;">Até {ult_etn}º cota</div>
            <div class="stat-sub">Nota mín.: {nota_etn} pts • +{ult_etn - 40} posições abertas</div>
            </div>""",
            unsafe_allow_html=True,
        )
    with iv3:
        st.markdown(
            f"""<div class="stat-card kpi-accent-emerald">
            <div class="stat-label">Cota PCD (20 Vagas Imediatas)</div>
            <div class="stat-value" style="color:#047857 !important;">Até {ult_pcd}º PCD</div>
            <div class="stat-sub">Nota mín.: {nota_pcd} pts • +{ult_pcd - 20} posições abertas</div>
            </div>""",
            unsafe_allow_html=True,
        )

    # Curva Posições Subidas no TAF vs Posição Pré-TAF
    fig_gain = go.Figure()
    for col_x, col_y, nome_l, cor_l in (
        ("Pos_Ampla_Pre_TAF", "Ganho_Ampla_Pos_TAF", "Ampla ≥119 pts (975 ativos)", "#1d4ed8"),
        ("Nova_Pos_Lista_Etnico_Definitivo", "Ganho_Etnico_Pos_TAF", "Cota Étnica ≥114 pts (474 ativos)", "#6d28d9"),
        ("Nova_Pos_Lista_PCD_Definitivo", "Ganho_PCD_Pos_TAF", "Cota PCD (385 ativos)", "#059669"),
    ):
        if col_x in df_base.columns and col_y in df_base.columns:
            sub_g = df_base.dropna(subset=[col_x, col_y]).sort_values(col_x)
            fig_gain.add_trace(
                go.Scatter(
                    x=sub_g[col_x],
                    y=sub_g[col_y],
                    mode="lines",
                    name=nome_l,
                    line=dict(color=cor_l, width=2.2),
                    hovertemplate=f"{nome_l}<br>Pré-TAF: %{{x:.0f}}º<br>Subiu: +%{{y:.0f}} pos.<extra></extra>",
                )
            )
    fig_gain.update_layout(
        title=dict(text="Posições ganhas exclusivamente pelo TAF conforme a posição pré-TAF", font=dict(size=14, family=_FONT_FAMILY)),
        xaxis=dict(title="Posição Pré-TAF na Respectiva Fila", gridcolor="#e2e8f0"),
        yaxis=dict(title="Posições Subidas (+)", gridcolor="#e2e8f0"),
        plot_bgcolor="#ffffff",
        paper_bgcolor="#ffffff",
        font=dict(family=_FONT_FAMILY, color="#0f172a"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        margin=dict(l=10, r=16, t=58, b=36),
        height=310,
    )
    st.plotly_chart(fig_gain, width="stretch")

    with st.expander("Quem subiu para as 200 vagas imediatas e candidatas gestantes (Art. 4º)", expanded=False):
        tg1, tg2, tg3, tg4 = st.tabs(["Entraram na AC", "Entraram na Cota Étnica", "Entraram na Cota PCD", "Gestantes (5)"])
        with tg1:
            n_ac = v_ac[v_ac["Posição_Geral"] > 140]
            st.dataframe(
                n_ac[["Pos_Ampla_Pos_TAF", "Posição_Geral", "Ganho_Ampla_Pos_TAF", "Nome", "Inscrição", "Nota Objetiva"]].rename(
                    columns={"Pos_Ampla_Pos_TAF": "Pos. AC Pós-TAF", "Posição_Geral": "Pos. Objetiva", "Ganho_Ampla_Pos_TAF": "Subiu (TAF)", "Nota Objetiva": "Nota"}
                ),
                width="stretch",
                hide_index=True,
            )
        with tg2:
            n_etn = v_etn[v_etn["Nova_Pos_Lista_Etnico_Definitivo"] > 40]
            st.dataframe(
                n_etn[["Pos_Etnico_Pos_TAF", "Nova_Pos_Lista_Etnico_Definitivo", "Ganho_Etnico_Pos_TAF", "Nome", "Inscrição", "Nota Objetiva"]].rename(
                    columns={"Pos_Etnico_Pos_TAF": "Pos. Cota Pós-TAF", "Nova_Pos_Lista_Etnico_Definitivo": "Pos. Cota Pré-TAF", "Ganho_Etnico_Pos_TAF": "Subiu (TAF)", "Nota Objetiva": "Nota"}
                ),
                width="stretch",
                hide_index=True,
            )
        with tg3:
            n_pcd = v_pcd[v_pcd["Nova_Pos_Lista_PCD_Definitivo"] > 20]
            st.dataframe(
                n_pcd[["Pos_PCD_Pos_TAF", "Nova_Pos_Lista_PCD_Definitivo", "Ganho_PCD_Pos_TAF", "Nome", "Inscrição", "Nota Objetiva"]].rename(
                    columns={"Pos_PCD_Pos_TAF": "Pos. PCD Pós-TAF", "Nova_Pos_Lista_PCD_Definitivo": "Pos. PCD Pré-TAF", "Ganho_PCD_Pos_TAF": "Subiu (TAF)", "Nota Objetiva": "Nota"}
                ),
                width="stretch",
                hide_index=True,
            )
        with tg4:
            df_gest = df_base[df_base["Status_TAF"] == "GESTANTE"].sort_values("Posição_Geral")
            st.dataframe(
                df_gest[["Posição_Geral", "Nome", "Inscrição", "Nota Objetiva", "Modalidade_Convocacao_TAF"]].rename(
                    columns={"Posição_Geral": "Pos. Objetiva", "Nota Objetiva": "Nota", "Modalidade_Convocacao_TAF": "Modalidade"}
                ),
                width="stretch",
                hide_index=True,
            )

    st.write("")

    # 5. Estimativa Rápida de Recursos (30–31/12/2026)
    st.markdown("#### Estimativa de Recursos do TAF (Resultado Definitivo em 08/01/2027)")
    taxa_rec = st.slider(
        "Taxa estimada de deferimento de recursos entre os 115 regulares INAPTOS:",
        min_value=0,
        max_value=30,
        value=10,
        step=5,
        format="%d%%",
        key="taf_analise_taxa_rec",
        help="Aplicado apenas sobre inaptos (ausentes não revertem por vídeo de execução).",
    )
    inapt_ac = int(((df_reg["Modalidade_Convocacao_TAF"] == "Ampla Concorrência (AC)") & (df_reg["Status_TAF"] == "INAPTO")).sum())
    inapt_etn = int(((df_reg["Modalidade_Convocacao_TAF"] == "Cota Étnico-Racial (ÉT-R)") & (df_reg["Status_TAF"] == "INAPTO")).sum())
    inapt_pcd = int(((df_reg["Modalidade_Convocacao_TAF"] == "Cota PCD (PCD)") & (df_reg["Status_TAF"] == "INAPTO")).sum())
    r_ac = round(inapt_ac * taxa_rec / 100)
    r_etn = round(inapt_etn * taxa_rec / 100)
    r_pcd = round(inapt_pcd * taxa_rec / 100)
    r_sj = round(TAF_SJ_INAPTOS * taxa_rec / 100)

    rc1, rc2, rc3, rc4 = st.columns(4)
    rc1.metric("Possível retorno (AC)", f"+{r_ac}", f"de {inapt_ac} inaptos")
    rc2.metric("Possível retorno (ÉT-R)", f"+{r_etn}", f"de {inapt_etn} inaptos")
    rc3.metric("Possível retorno (PCD)", f"+{r_pcd}", f"de {inapt_pcd} inaptos")
    rc4.metric("Sub Judice (separado)", f"+{r_sj}", f"de {TAF_SJ_INAPTOS} inaptos")

    st.write("")

    # 6. Explorador Filtrável do TAF
    st.markdown("#### Explorador Filtrável do Resultado do TAF")
    f1, f2, f3 = st.columns([1.3, 1.0, 1.3])
    with f1:
        grp_sel = st.selectbox(
            "Grupo:",
            [
                "Regulares: Todos (1.883)",
                "Regulares: Ampla AC",
                "Regulares: Reserva ÉT-R",
                "Regulares: Cota PCD",
                "Sub Judice Liminares (188)",
            ],
            key="taf_exp_grp",
        )
    with f2:
        st_sel = st.selectbox("Status TAF:", ["Todos", "APTO", "GESTANTE", "INAPTO", "AUSENTE"], key="taf_exp_status")
    with f3:
        busca_exp = st.text_input("Buscar nome ou inscrição:", placeholder="Digite nome ou inscrição...", key="taf_exp_busca")

    if grp_sel.startswith("Sub Judice"):
        df_exp = df_sj_anx.copy()
        if TAF_SJ_FORA_BASE_OBJETIVA:
            extras_df = pd.DataFrame([
                {
                    "Posição_Geral": pd.NA,
                    "Pos_Geral_Pos_TAF": pd.NA,
                    "Ganho_Geral_Pos_TAF": pd.NA,
                    "Nome": n,
                    "Inscrição": i,
                    "Nome_Busca": normalizar_texto(n),
                    "Inscrição_Str": str(i),
                    "Nota Objetiva": pd.NA,
                    "Modalidade_Convocacao_TAF": "Sub Judice (Fora da objetiva)",
                    "Status_TAF": s,
                }
                for n, i, s in TAF_SJ_FORA_BASE_OBJETIVA
            ])
            df_exp = pd.concat([df_exp, extras_df], ignore_index=True)
    elif grp_sel == "Regulares: Ampla AC":
        df_exp = df_reg[df_reg["Modalidade_Convocacao_TAF"] == "Ampla Concorrência (AC)"].copy()
    elif grp_sel == "Regulares: Reserva ÉT-R":
        df_exp = df_reg[df_reg["Modalidade_Convocacao_TAF"] == "Cota Étnico-Racial (ÉT-R)"].copy()
    elif grp_sel == "Regulares: Cota PCD":
        df_exp = df_reg[df_reg["Modalidade_Convocacao_TAF"] == "Cota PCD (PCD)"].copy()
    else:
        df_exp = df_reg.copy()

    if st_sel != "Todos":
        df_exp = df_exp[df_exp["Status_TAF"] == st_sel]
    if busca_exp.strip():
        nq = normalizar_texto(busca_exp)
        df_exp = df_exp[
            df_exp["Nome_Busca"].fillna("").str.contains(nq, regex=False)
            | df_exp["Inscrição_Str"].fillna("").str.contains(nq, regex=False)
        ]

    df_exp = df_exp.sort_values(by="Posição_Geral", ascending=True, na_position="last")
    df_out = pd.DataFrame({
        "Pos. Objetiva": df_exp["Posição_Geral"].apply(lambda v: f"{int(v)}º" if pd.notna(v) else "—"),
        "Pos. Pós-TAF": df_exp["Pos_Geral_Pos_TAF"].apply(lambda v: f"{int(v)}º" if pd.notna(v) else "—"),
        "Subiu (TAF)": df_exp["Ganho_Geral_Pos_TAF"].apply(lambda v: f"+{int(v)}" if pd.notna(v) and int(v) > 0 else ("0" if pd.notna(v) else "—")),
        "Nome": df_exp["Nome"],
        "Inscrição": df_exp["Inscrição"].astype(str),
        "Nota": df_exp["Nota Objetiva"].apply(lambda v: f"{int(v)} pts" if pd.notna(v) else "—"),
        "Modalidade": df_exp["Modalidade_Convocacao_TAF"],
        "Status TAF": df_exp["Status_TAF"],
    })
    st.dataframe(df_out, width="stretch", hide_index=True, height=380)

    if len(df_out) > 0:
        st.download_button(
            f"Baixar Recorte Filtrado ({len(df_out)} candidatos • .xlsx)",
            data=_gerar_excel_analise_taf(df_out),
            file_name=f"analise_taf_recorte_{st_sel.lower()}.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            width="stretch",
            key=f"dl_analise_taf_{grp_sel[:8]}_{st_sel}",
        )
