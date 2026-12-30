"""
Aba: Vagas Imediatas & Fila de Chamadas (Pós-TAF 29/12/2026).
Calcula deterministicamente as 200 vagas imediatas (140 AC, 40 Cota Étnico-Racial,
20 Cota PcD) com absorção de cotistas na Ampla Concorrência (Subitens 7.4 e 21.3 a)
e a fila intercalada do Cadastro de Reserva (Subitens 6.1.1 e 7.1.3), permitindo
consulta individual instantânea, tabela de cortes por cenário de convocação e
exploração completa das listas com exportação em Excel.
"""

import io
import math
import pandas as pd
import streamlit as st

from src.config import CORTE_TAF_ETNICO, DISCIPLINAS
from src.data_loader import normalizar_texto
from src.utils_ui import safe_fragment


_MODALIDADES_REG = {
    "Ampla Concorrência (AC)",
    "Cota Étnico-Racial (ÉT-R)",
    "Cota PCD (PCD)",
}

_LISTA_LABELS = {
    "AC": "Ampla Concorrência",
    "ETN": "Cota Étnico-Racial",
    "PCD": "Cota PcD",
}


@st.cache_data(show_spinner=False)
def calcular_fila_chamadas(
    _df_base: pd.DataFrame,
    incluir_gestantes: bool = True,
    alternancia_pcd: str = "edital",
):
    """
    Calcula a fila determinística das 200 vagas imediatas + Cadastro de Reserva
    sobre os candidatos regulares ativos pós-TAF (29/12/2026).

    Parâmetros:
        incluir_gestantes: Se True (padrão, Lei Estadual 12.143/2025), mantém as
            candidatas com status GESTANTE na fila ativa.
        alternancia_pcd: "edital" usa posições terminadas em 4 (204, 214, 224... —
            Subitem 6.1.1); "bloco5" usa posições terminadas em 5 (205, 215, 225...).
    """
    is_sj = (
        _df_base["Is_Sub_Judice"].fillna(False).astype(bool)
        if "Is_Sub_Judice" in _df_base.columns
        else pd.Series(False, index=_df_base.index)
    )
    status_validos = ["APTO", "GESTANTE"] if incluir_gestantes else ["APTO"]

    mask_ativos = (
        _df_base["Modalidade_Convocacao_TAF"].isin(_MODALIDADES_REG)
        & (~is_sj)
        & (_df_base["Status_TAF"].isin(status_validos))
    )
    df_ativos = _df_base[mask_ativos].sort_values("Posição_Geral", ascending=True).copy()

    col_etn_apta = (
        "Cota_Etnico_Apta_Definitivo"
        if "Cota_Etnico_Apta_Definitivo" in df_ativos.columns
        else "Cota_Etnico_Apta_Preliminar"
    )
    col_pcd_apta = (
        "Cota_PCD_Apta_Definitivo"
        if "Cota_PCD_Apta_Definitivo" in df_ativos.columns
        else "Cota_PCD_Apta_Preliminar"
    )

    etn_ok = (
        df_ativos[col_etn_apta].fillna(False).astype(bool)
        & (df_ativos["Nota Objetiva"] >= CORTE_TAF_ETNICO)
    )
    pcd_ok = df_ativos[col_pcd_apta].fillna(False).astype(bool)

    df_ativos["_etn_ok"] = etn_ok
    df_ativos["_pcd_ok"] = pcd_ok

    chamados_idx = set()
    registros = []
    cont_lista = {"AC": 0, "ETN": 0, "PCD": 0}
    chamada_global = 0

    def _registrar(row_idx, lista_cod: str, faixa: str):
        nonlocal chamada_global
        chamada_global += 1
        cont_lista[lista_cod] += 1
        chamados_idx.add(row_idx)
        row = df_ativos.loc[row_idx]
        eh_etn = bool(row["_etn_ok"])
        eh_pcd = bool(row["_pcd_ok"])
        absorvido = (lista_cod == "AC") and (eh_etn or eh_pcd)
        registros.append(
            {
                "_orig_idx": row_idx,
                "Chamada_Global": chamada_global,
                "Faixa": faixa,
                "Lista_Cod": lista_cod,
                "Lista_Chamada": _LISTA_LABELS[lista_cod],
                "Pos_Na_Lista": cont_lista[lista_cod],
                "Absorvido_Ampla": absorvido,
                "Cota_Etn_Elegivel": eh_etn,
                "Cota_PCD_Elegivel": eh_pcd,
            }
        )

    # ── BLOCO 1: 200 VAGAS IMEDIATAS (com absorção na Ampla) ──
    # 1.1 Ampla Concorrência (140 vagas)
    for idx in df_ativos.index[:140]:
        _registrar(idx, "AC", "200 Vagas Imediatas")

    # 1.2 Cota Étnico-Racial (40 vagas — excluindo quem já entrou nas 140 AC)
    etn_rest_200 = df_ativos[df_ativos["_etn_ok"] & (~df_ativos.index.isin(chamados_idx))]
    for idx in etn_rest_200.index[:40]:
        _registrar(idx, "ETN", "200 Vagas Imediatas")

    # 1.3 Cota PcD (20 vagas — excluindo quem já entrou nas 140 AC ou 40 ÉT-R)
    pcd_rest_200 = df_ativos[df_ativos["_pcd_ok"] & (~df_ativos.index.isin(chamados_idx))]
    for idx in pcd_rest_200.index[:20]:
        _registrar(idx, "PCD", "200 Vagas Imediatas")

    # ── BLOCO 2: CADASTRO DE RESERVA INTERCALADO (201+) ──
    # Ponteiros rápidos em listas pré-ordenadas por Posição_Geral
    fila_ac = [i for i in df_ativos.index if i not in chamados_idx]
    fila_etn = [i for i in df_ativos.index[df_ativos["_etn_ok"]] if i not in chamados_idx]
    fila_pcd = [i for i in df_ativos.index[df_ativos["_pcd_ok"]] if i not in chamados_idx]

    p_ac = p_etn = p_pcd = 0
    total_ativos = len(df_ativos)
    resto_pcd = 4 if alternancia_pcd == "edital" else 5

    def _proximo(fila, ptr):
        while ptr < len(fila) and fila[ptr] in chamados_idx:
            ptr += 1
        if ptr < len(fila):
            return fila[ptr], ptr + 1
        return None, ptr

    while len(chamados_idx) < total_ativos:
        prox_num = chamada_global + 1
        resto = prox_num % 10
        escolhido = None
        lista_dest = "AC"

        if resto in (3, 8):
            escolhido, p_etn = _proximo(fila_etn, p_etn)
            if escolhido is not None:
                lista_dest = "ETN"
        elif resto == resto_pcd:
            escolhido, p_pcd = _proximo(fila_pcd, p_pcd)
            if escolhido is not None:
                lista_dest = "PCD"

        if escolhido is None:
            escolhido, p_ac = _proximo(fila_ac, p_ac)
            lista_dest = "AC"

        if escolhido is None:
            break

        _registrar(escolhido, lista_dest, "Cadastro de Reserva")

    df_ordem = pd.DataFrame(registros).set_index("_orig_idx")
    df_fila = df_ativos.join(df_ordem, how="inner").sort_values("Chamada_Global", ascending=True)
    df_fila = df_fila.drop(columns=["_etn_ok", "_pcd_ok"], errors="ignore")

    # ── RESUMO DE CORTES POR MARCO DE CONVOCAÇÃO ──
    marcos = [200, 300, 400, 600, 642, 800, 1000]
    cortes_rows = []
    for cod in ("AC", "ETN", "PCD"):
        sub_all = df_fila[df_fila["Lista_Cod"] == cod]
        row_corte = {
            "Lista": _LISTA_LABELS[cod],
            "Vagas Imediatas": 140 if cod == "AC" else (40 if cod == "ETN" else 20),
        }
        for m in marcos:
            sub_m = sub_all[sub_all["Chamada_Global"] <= m]
            if len(sub_m) > 0:
                nota_ult = int(sub_m["Nota Objetiva"].iloc[-1])
                qtd_m = len(sub_m)
                row_corte[f"Até {m}"] = f"{nota_ult} pts ({qtd_m}º)"
            else:
                row_corte[f"Até {m}"] = "—"
        cortes_rows.append(row_corte)
    df_cortes = pd.DataFrame(cortes_rows)

    # ── METADADOS DAS 200 VAGAS IMEDIATAS ──
    df_200 = df_fila[df_fila["Faixa"] == "200 Vagas Imediatas"]
    df_200_ac = df_200[df_200["Lista_Cod"] == "AC"]
    df_200_etn = df_200[df_200["Lista_Cod"] == "ETN"]
    df_200_pcd = df_200[df_200["Lista_Cod"] == "PCD"]

    resumo = {
        "total_ativos": len(df_fila),
        "total_cr": int((df_fila["Faixa"] == "Cadastro de Reserva").sum()),
        "etn_absorvidos_200": int((df_200_ac["Cota_Etn_Elegivel"]).sum()),
        "pcd_absorvidos_200": int((df_200_ac["Cota_PCD_Elegivel"]).sum()),
        "corte_ac_200": int(df_200_ac["Nota Objetiva"].iloc[-1]) if len(df_200_ac) else 0,
        "corte_etn_200": int(df_200_etn["Nota Objetiva"].iloc[-1]) if len(df_200_etn) else 0,
        "corte_pcd_200": int(df_200_pcd["Nota Objetiva"].iloc[-1]) if len(df_200_pcd) else 0,
        "ultimo_ac_200": str(df_200_ac["Nome"].iloc[-1]) if len(df_200_ac) else "—",
        "ultimo_etn_200": str(df_200_etn["Nome"].iloc[-1]) if len(df_200_etn) else "—",
        "ultimo_pcd_200": str(df_200_pcd["Nome"].iloc[-1]) if len(df_200_pcd) else "—",
    }

    return df_fila, df_cortes, resumo


@st.cache_data(show_spinner=False)
def _gerar_excel_chamadas(df_fila: pd.DataFrame, df_cortes: pd.DataFrame) -> bytes:
    """Exporta as 200 Vagas Imediatas, o Cadastro de Reserva e os Cortes em um Excel multi-aba."""
    cols_export = [
        "Chamada_Global",
        "Faixa",
        "Lista_Chamada",
        "Pos_Na_Lista",
        "Nome",
        "Inscrição_Str",
        "Nota Objetiva",
        "Posição_Geral",
        "Status_TAF",
        "Absorvido_Ampla",
    ]
    cols_ok = [c for c in cols_export if c in df_fila.columns]
    df_out = df_fila[cols_ok].copy()
    df_out = df_out.rename(
        columns={
            "Chamada_Global": "Chamada_Global",
            "Faixa": "Faixa",
            "Lista_Chamada": "Lista_de_Chamada",
            "Pos_Na_Lista": "Posicao_na_Lista",
            "Inscrição_Str": "Inscricao",
            "Nota Objetiva": "Nota_Objetiva",
            "Posição_Geral": "Pos_Geral_Original",
            "Status_TAF": "Status_TAF_29_12",
            "Absorvido_Ampla": "Cotista_Absorvido_Ampla",
        }
    )

    df_200 = df_out[df_out["Faixa"] == "200 Vagas Imediatas"]
    df_cr = df_out[df_out["Faixa"] == "Cadastro de Reserva"]

    buf = io.BytesIO()
    with pd.ExcelWriter(buf, engine="openpyxl") as writer:
        df_200.to_excel(writer, index=False, sheet_name="Vagas_Imediatas_200")
        df_cr.to_excel(writer, index=False, sheet_name="Cadastro_Reserva_201+")
        df_cortes.to_excel(writer, index=False, sheet_name="Cortes_por_Cenario")
    return buf.getvalue()


def _limpar_busca_vagas():
    st.session_state["vagas_busca_input"] = ""


@safe_fragment
def render_tab_vagas_chamadas(df_base: pd.DataFrame, mapa_inscricoes: dict):
    """Renderiza a aba de cálculo determinístico de Vagas Imediatas e Fila de Chamadas."""
    if "Status_TAF" not in df_base.columns:
        st.info("Os dados do Resultado Preliminar do TAF ainda não estão disponíveis na base.")
        return

    # ── CABEÇALHO E CONTROLES METODOLÓGICOS COMPACTOS ──
    st.markdown(
        """<div class="ws-panel" style="border-left: 4px solid #047857;">
        <div class="ws-panel-header">
            <span class="ws-panel-title">Cálculo de Vagas Imediatas & Fila de Chamadas (Pós-TAF)</span>
            <span class="ws-tag ws-tag-green">200 IMEDIATAS + CR INTERCALADO</span>
        </div>
        <div style="font-size:0.86rem; color:#334155; line-height:1.55;">
            Simulação determinística sobre o <strong>Resultado Preliminar do TAF (29/12/2026)</strong>,
            aplicando a absorção de cotistas na Ampla Concorrência (<strong>Subitens 7.4 e 21.3 a</strong>)
            para as <strong>200 vagas imediatas</strong> (140 Ampla, 40 Étnico-Racial e 20 PcD) e a
            intercalação legal no Cadastro de Reserva.
        </div>
        </div>""",
        unsafe_allow_html=True,
    )

    c_opt1, c_opt2 = st.columns([1.4, 1.6])
    with c_opt1:
        incluir_gestantes = st.toggle(
            "Manter gestantes na fila ativa (5 candidatas — Lei Estadual 12.143/2025)",
            value=True,
            key="vagas_incluir_gestantes",
        )
    with c_opt2:
        modo_pcd_cr = st.radio(
            "Intercalação PcD no Cadastro de Reserva (201+):",
            options=["edital", "bloco5"],
            format_func=lambda v: (
                "Edital Subitem 6.1.1 (posições 4, 14, 24...)"
                if v == "edital"
                else "Bloco alternativo (posições 5, 15, 25...)"
            ),
            help=(
                "Define em qual posição de cada bloco de 10 chamadas do Cadastro de Reserva (a partir da 201ª) "
                "entra a vaga reservada de 10% para PcD. Não altera as 200 vagas imediatas."
            ),
            horizontal=True,
            key="vagas_alternancia_pcd",
        )
        st.caption(
            "Define apenas a posição da vaga PcD (10%) a cada 10 chamados do Cadastro de Reserva (201+): "
            "pelo **Edital (Subitem 6.1.1)** é a 4ª vaga do bloco (`204, 214, 224...`); o modo alternativo usa a 5ª (`205, 215, 225...`, adotado em outras simulações). "
            "**Não altera as 200 vagas imediatas.**"
        )

    df_fila, df_cortes, resumo = calcular_fila_chamadas(
        df_base,
        incluir_gestantes=incluir_gestantes,
        alternancia_pcd=modo_pcd_cr,
    )

    # ── 1. BUSCA INDIVIDUAL: "QUAL É A MINHA CHAMADA?" ──
    st.markdown(
        """<div class="boletim-search-header" style="margin-top:0.4rem;">
        <h3 class="search-title"><i class="bi bi-bullseye"></i> Consulte sua Posição nas Vagas Imediatas ou no CR</h3>
        <p class="search-subtitle">Digite seu <strong>nome</strong> ou número de <strong>inscrição</strong> para ver em qual lista você entra, quantas vagas de folga tem e quem está logo acima e abaixo.</p>
        </div>""",
        unsafe_allow_html=True,
    )

    col_s, col_btn = st.columns([3.5, 1])
    with col_s:
        termo = st.text_input(
            "Buscar candidato na fila de chamadas",
            placeholder="Ex.: Maria Silva ou 2320001234...",
            label_visibility="collapsed",
            key="vagas_busca_input",
        )
    with col_btn:
        if termo.strip():
            st.button("Limpar", width="stretch", on_click=_limpar_busca_vagas, key="btn_limpar_vagas")
        else:
            st.markdown(
                '<div class="search-hint"><i class="bi bi-info-circle"></i> Pós-TAF (regulares)</div>',
                unsafe_allow_html=True,
            )

    cand_base = None
    if termo.strip():
        termo_norm = normalizar_texto(termo)
        if termo_norm in mapa_inscricoes:
            cand_base = df_base.iloc[mapa_inscricoes[termo_norm]]
        else:
            if termo_norm.isdigit():
                mask_b = df_base["Inscrição_Str"].str.startswith(termo_norm)
            else:
                mask_b = df_base["Nome_Busca"].str.contains(termo_norm, regex=False, na=False)
            res_b = df_base[mask_b]
            if len(res_b) == 0:
                st.warning("Nenhum candidato encontrado com o termo informado.")
            elif len(res_b) == 1:
                cand_base = res_b.iloc[0]
            else:
                match_ex = res_b[res_b["Nome_Busca"] == termo_norm]
                if len(match_ex) == 1:
                    cand_base = match_ex.iloc[0]
                else:
                    opcoes = res_b.head(50).apply(
                        lambda r: f"{r['Nome']} — Inscr. {r['Inscrição_Str']} ({int(r['Nota Objetiva'])} pts)",
                        axis=1,
                    ).tolist()
                    sel = st.selectbox(
                        f"Encontrados {len(res_b)} candidatos (selecione abaixo):",
                        options=opcoes,
                        key="vagas_select_cand",
                    )
                    insc_sel = sel.split("Inscr. ")[1].split(" (")[0].strip()
                    cand_base = df_base.iloc[mapa_inscricoes[insc_sel]]

    if cand_base is not None:
        insc_cand = str(cand_base["Inscrição_Str"])
        hit = df_fila[df_fila["Inscrição_Str"] == insc_cand]

        if not hit.empty:
            r = hit.iloc[0]
            faixa = r["Faixa"]
            lista_cod = r["Lista_Cod"]
            lista_nome = r["Lista_Chamada"]
            pos_lista = int(r["Pos_Na_Lista"])
            cham_global = int(r["Chamada_Global"])
            nota_obj = int(r["Nota Objetiva"])
            status_taf = str(r["Status_TAF"])
            pos_orig = int(r["Posição_Geral"])
            pos_pos_taf = int(r["Pos_Geral_Pos_TAF"]) if pd.notnull(r.get("Pos_Geral_Pos_TAF")) else pos_orig
            absorvido = bool(r["Absorvido_Ampla"])

            if faixa == "200 Vagas Imediatas":
                teto_lista = 140 if lista_cod == "AC" else (40 if lista_cod == "ETN" else 20)
                folga = teto_lista - pos_lista
                cor_borda = "#047857"
                bg_badge = "#dcfce7"
                cor_badge = "#166534"
                titulo_status = "DENTRO DAS 200 VAGAS IMEDIATAS"
                if folga > 0:
                    frase_destaque = (
                        f"<strong>{folga}</strong> candidato(s) da lista <strong>{lista_nome}</strong> "
                        f"ainda vêm depois de você dentro das 200 vagas imediatas."
                    )
                else:
                    frase_destaque = (
                        f"Você ocupa exatamente a <strong>última vaga imediata ({teto_lista}ª)</strong> "
                        f"da lista <strong>{lista_nome}</strong>."
                    )
                destaque_principal = f"{pos_lista}º {lista_nome} (de {teto_lista})"
            else:
                acima_200 = cham_global - 200
                cor_borda = "#1d4ed8"
                bg_badge = "#dbeafe"
                cor_badge = "#1e40af"
                titulo_status = f"CADASTRO DE RESERVA — CHAMADA #{cham_global}"
                frase_destaque = (
                    f"Na fila intercalada do CR, sua convocação corresponde à <strong>{cham_global}ª chamada geral</strong> "
                    f"(<strong>+{acima_200}</strong> além das 200 imediatas), ocupando a posição <strong>{pos_lista}º em {lista_nome}</strong>."
                )
                destaque_principal = f"Chamada #{cham_global} ({pos_lista}º {lista_nome})"

            nota_abs = ""
            if absorvido:
                orig_cota = "Cota Étnico-Racial" if r["Cota_Etn_Elegivel"] else "Cota PcD"
                nota_abs = (
                    f'<div style="margin-top:0.45rem; font-size:0.83rem; color:#0f766e; font-weight:600;">'
                    f'<i class="bi bi-arrow-up-right-circle-fill"></i> Cotista ({orig_cota}) absorvido na Ampla Concorrência pelo Subitem 7.4 — libera +1 vaga na cota.'
                    f"</div>"
                )
            elif lista_cod == "ETN":
                pos_etn_orig = (
                    int(r["Nova_Pos_Lista_Etnico_Definitivo"])
                    if pd.notnull(r.get("Nova_Pos_Lista_Etnico_Definitivo"))
                    else None
                )
                pos_etn_pos = (
                    int(r["Pos_Etnico_Pos_TAF"])
                    if pd.notnull(r.get("Pos_Etnico_Pos_TAF"))
                    else None
                )
                if pos_etn_pos is not None:
                    nota_abs = (
                        f'<div style="margin-top:0.45rem; font-size:0.83rem; color:#334155;">'
                        f'Cota Étnico-Racial bruta: <strong>{pos_etn_orig}º → {pos_etn_pos}º pós-TAF</strong> '
                        f'• <strong>{resumo["etn_absorvidos_200"]}</strong> cotistas absorvidos nas 140 vagas da Ampla.'
                        f"</div>"
                    )
            elif lista_cod == "PCD":
                pos_pcd_orig = (
                    int(r["Nova_Pos_Lista_PCD_Definitivo"])
                    if pd.notnull(r.get("Nova_Pos_Lista_PCD_Definitivo"))
                    else None
                )
                pos_pcd_pos = (
                    int(r["Pos_PCD_Pos_TAF"])
                    if pd.notnull(r.get("Pos_PCD_Pos_TAF"))
                    else None
                )
                if pos_pcd_pos is not None:
                    nota_abs = (
                        f'<div style="margin-top:0.45rem; font-size:0.83rem; color:#334155;">'
                        f'Cota PcD bruta: <strong>{pos_pcd_orig}º → {pos_pcd_pos}º pós-TAF</strong> '
                        f'• <strong>{resumo["pcd_absorvidos_200"]}</strong> candidato(s) PcD absorvido(s) nas 140 vagas da Ampla.'
                        f"</div>"
                    )

            st.markdown(
                f"""<div class="ws-panel" style="border-left: 5px solid {cor_borda}; background:#ffffff;">
                <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:0.5rem; margin-bottom:0.55rem;">
                    <div>
                        <div style="font-size:1.08rem; font-weight:700; color:#0f172a;">{r['Nome']}</div>
                        <div style="font-size:0.82rem; color:#64748b;">
                            Inscrição <code>{insc_cand}</code> • Nota Objetiva <strong>{nota_obj} pts</strong> •
                            TAF: <strong>{status_taf}</strong> • Geral original <strong>{pos_orig}º → {pos_pos_taf}º</strong> pós-TAF
                        </div>
                    </div>
                    <span style="background:{bg_badge}; color:{cor_badge}; font-weight:700; font-size:0.78rem; padding:0.32rem 0.72rem; border-radius:999px; letter-spacing:0.02em;">
                        {titulo_status}
                    </span>
                </div>
                <div style="font-size:1.35rem; font-weight:800; color:{cor_borda}; margin:0.25rem 0 0.35rem 0;">
                    {destaque_principal}
                </div>
                <div style="font-size:0.88rem; color:#334155; line-height:1.5;">
                    {frase_destaque}
                </div>
                {nota_abs}
                </div>""",
                unsafe_allow_html=True,
            )

            # Vizinhança imediata na mesma lista
            with st.expander(f"Ver candidatos logo acima e abaixo na lista ({lista_nome})", expanded=False):
                sub_lista = df_fila[df_fila["Lista_Cod"] == lista_cod].reset_index(drop=True)
                pos_idx = int(sub_lista[sub_lista["Inscrição_Str"] == insc_cand].index[0])
                ini = max(0, pos_idx - 4)
                fim = min(len(sub_lista), pos_idx + 5)
                viz = sub_lista.iloc[ini:fim][
                    ["Pos_Na_Lista", "Chamada_Global", "Faixa", "Nome", "Inscrição_Str", "Nota Objetiva", "Posição_Geral", "Status_TAF"]
                ].copy()
                viz = viz.rename(
                    columns={
                        "Pos_Na_Lista": f"Pos. {lista_nome}",
                        "Chamada_Global": "Chamada",
                        "Inscrição_Str": "Inscrição",
                        "Nota Objetiva": "Nota",
                        "Posição_Geral": "Geral Orig.",
                        "Status_TAF": "TAF",
                    }
                )
                st.dataframe(viz, width="stretch", hide_index=True)

            # Notas por disciplina (compacto)
            cols_disc_ok = [d for d in DISCIPLINAS if d in r.index]
            if cols_disc_ok:
                with st.expander("Ver notas por disciplina (Prova Objetiva)", expanded=False):
                    df_d = pd.DataFrame(
                        {"Disciplina": cols_disc_ok, "Nota": [int(r[d]) for d in cols_disc_ok]}
                    )
                    st.dataframe(df_d, width="stretch", hide_index=True)
        else:
            eh_sj = bool(cand_base.get("Is_Sub_Judice", False))
            st_taf_c = str(cand_base.get("Status_TAF", "Não convocado"))
            if eh_sj:
                st.info(
                    f"**{cand_base['Nome']}** (`{insc_cand}`) concorre sob condição **Sub Judice (Liminar)** "
                    f"(Status TAF: **{st_taf_c}**). Consulte a aba **Painel Sub Judice** para acompanhar a fila específica."
                )
            elif st_taf_c in ("INAPTO", "AUSENTE"):
                st.error(
                    f"**{cand_base['Nome']}** (`{insc_cand}`) consta como **{st_taf_c}** no Resultado Preliminar do TAF "
                    f"e está fora da fila ativa atual (recursos abertos em 30 e 31/12/2026)."
                )
            elif st_taf_c == "GESTANTE" and not incluir_gestantes:
                st.warning(
                    f"**{cand_base['Nome']}** (`{insc_cand}`) consta como **GESTANTE** (TAF remarcado). "
                    f"Ative a opção **Manter gestantes na fila ativa** acima para incluí-la na simulação."
                )
            else:
                st.warning(
                    f"**{cand_base['Nome']}** (`{insc_cand}`) não integra a lista regular ativa pós-TAF "
                    f"(Modalidade TAF: `{cand_base.get('Modalidade_Convocacao_TAF', 'Não convocado')}` | Status TAF: `{st_taf_c}`)."
                )

    # ── 2. RESUMO DAS 200 VAGAS IMEDIATAS (KPIs EXECUTIVOS) ──
    st.markdown('<div class="section-label">Resumo das 200 Vagas Imediatas (Pós-TAF)</div>', unsafe_allow_html=True)
    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.markdown(
            f"""<div class="kpi-card">
            <div class="kpi-label">Ampla Concorrência (140 vagas)</div>
            <div class="kpi-value">{resumo['corte_ac_200']} pts</div>
            <div class="kpi-sub">140º: {resumo['ultimo_ac_200'][:26]}</div>
            </div>""",
            unsafe_allow_html=True,
        )
    with k2:
        st.markdown(
            f"""<div class="kpi-card" style="border-top-color:#047857;">
            <div class="kpi-label">Cota Étnico-Racial (40 vagas)</div>
            <div class="kpi-value">{resumo['corte_etn_200']} pts</div>
            <div class="kpi-sub">+{resumo['etn_absorvidos_200']} absorvidos na AC • 40º: {resumo['ultimo_etn_200'][:20]}</div>
            </div>""",
            unsafe_allow_html=True,
        )
    with k3:
        st.markdown(
            f"""<div class="kpi-card" style="border-top-color:#7c3aed;">
            <div class="kpi-label">Cota PcD (20 vagas)</div>
            <div class="kpi-value">{resumo['corte_pcd_200']} pts</div>
            <div class="kpi-sub">+{resumo['pcd_absorvidos_200']} absorvido(s) na AC • 20º: {resumo['ultimo_pcd_200'][:18]}</div>
            </div>""",
            unsafe_allow_html=True,
        )
    with k4:
        st.markdown(
            f"""<div class="kpi-card" style="border-top-color:#0369a1;">
            <div class="kpi-label">Total Ativos na Fila Regular</div>
            <div class="kpi-value">{resumo['total_ativos']:,}</div>
            <div class="kpi-sub">200 imediatas + {resumo['total_cr']:,} no CR</div>
            </div>""".replace(",", "."),
            unsafe_allow_html=True,
        )

    # ── 3. TABELA DE CORTES POR CENÁRIO DE CHAMADAS ──
    st.markdown('<div class="section-label">Cortes por Cenário de Convocação</div>', unsafe_allow_html=True)
    st.caption(
        "Nota do último chamado e quantidade acumulada em cada lista conforme o total de convocados "
        "(incluindo o marco de 642 cargos vagos da SEAP segundo a LC RN nº 793/2025)."
    )
    st.dataframe(df_cortes, width="stretch", hide_index=True)

    # ── 4. EXPLORADOR COMPLETO DAS LISTAS + EXPORTAÇÃO EXCEL ──
    st.markdown('<div class="section-label">Listas da Simulação (200 Imediatas e Cadastro de Reserva)</div>', unsafe_allow_html=True)

    c_f1, c_f2, c_f3 = st.columns([1.8, 1.4, 1.1])
    with c_f1:
        visao = st.selectbox(
            "Visualizar lista:",
            options=[
                "200 Vagas Imediatas — Ampla Concorrência (140)",
                "200 Vagas Imediatas — Cota Étnico-Racial (40)",
                "200 Vagas Imediatas — Cota PcD (20)",
                "200 Vagas Imediatas — Todas juntas (200)",
                "Cadastro de Reserva — Fila Intercalada (201+)",
                "Fila Completa (Imediatas + CR)",
            ],
            key="vagas_visao_lista",
        )
    with c_f2:
        filtro_nome = st.text_input(
            "Filtrar na tabela:",
            placeholder="Nome ou inscrição...",
            key="vagas_filtro_tabela",
        )
    with c_f3:
        st.markdown("<div style='height:1.7rem;'></div>", unsafe_allow_html=True)
        xlsx_bytes = _gerar_excel_chamadas(df_fila, df_cortes)
        st.download_button(
            "Baixar Excel (.xlsx)",
            data=xlsx_bytes,
            file_name="pprn_vagas_imediatas_e_cr_pos_taf.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            width="stretch",
            key="btn_dl_vagas_xlsx",
        )

    if visao == "200 Vagas Imediatas — Ampla Concorrência (140)":
        df_show = df_fila[(df_fila["Faixa"] == "200 Vagas Imediatas") & (df_fila["Lista_Cod"] == "AC")]
    elif visao == "200 Vagas Imediatas — Cota Étnico-Racial (40)":
        df_show = df_fila[(df_fila["Faixa"] == "200 Vagas Imediatas") & (df_fila["Lista_Cod"] == "ETN")]
    elif visao == "200 Vagas Imediatas — Cota PcD (20)":
        df_show = df_fila[(df_fila["Faixa"] == "200 Vagas Imediatas") & (df_fila["Lista_Cod"] == "PCD")]
    elif visao == "200 Vagas Imediatas — Todas juntas (200)":
        df_show = df_fila[df_fila["Faixa"] == "200 Vagas Imediatas"]
    elif visao == "Cadastro de Reserva — Fila Intercalada (201+)":
        df_show = df_fila[df_fila["Faixa"] == "Cadastro de Reserva"]
    else:
        df_show = df_fila

    if filtro_nome.strip():
        fn = normalizar_texto(filtro_nome)
        df_show = df_show[
            df_show["Nome_Busca"].str.contains(fn, regex=False, na=False)
            | df_show["Inscrição_Str"].str.startswith(fn)
        ]

    df_tbl = df_show[
        [
            "Chamada_Global",
            "Lista_Chamada",
            "Pos_Na_Lista",
            "Nome",
            "Inscrição_Str",
            "Nota Objetiva",
            "Posição_Geral",
            "Status_TAF",
            "Absorvido_Ampla",
        ]
    ].copy()
    df_tbl["Absorvido_Ampla"] = df_tbl["Absorvido_Ampla"].map({True: "Sim (Cotista na AC)", False: "—"})
    df_tbl = df_tbl.rename(
        columns={
            "Chamada_Global": "Chamada",
            "Lista_Chamada": "Lista",
            "Pos_Na_Lista": "Pos. na Lista",
            "Inscrição_Str": "Inscrição",
            "Nota Objetiva": "Nota",
            "Posição_Geral": "Geral Orig.",
            "Status_TAF": "TAF",
            "Absorvido_Ampla": "Absorção AC",
        }
    )

    st.dataframe(df_tbl, width="stretch", hide_index=True, height=460)

    # ── 5. NOTA METODOLÓGICA TRANSPARENTE ──
    with st.expander("Como a conta é feita (Metodologia e Regras do Edital nº 002/2026)", expanded=False):
        st.markdown(
            f"""
            - **Base utilizada:** Resultado Preliminar do TAF (Edital de **29/12/2026**), considerando apenas candidatos regulares com status **APTO** {"e **GESTANTE** (Lei Estadual nº 12.143/2025)" if incluir_gestantes else "(gestantes excluídas pelo filtro acima)"}. Ausentes, inaptos e liminares Sub Judice não entram na fila regular.
            - **200 Vagas Imediatas (absorção integral):**
              1. **140 vagas de Ampla Concorrência:** preenchidas pelos 140 ativos de maior nota/classificação geral, incluindo cotistas étnico-raciais e PcD com nota suficiente (`>= {resumo['corte_ac_200']} pts`), conforme **Subitens 7.4 e 21.3 a**.
              2. **40 vagas de Cota Étnico-Racial:** preenchidas pelos 40 primeiros cotistas étnico-raciais deferidos (`>= 114 pts`) que **não** entraram nas 140 da Ampla (`{resumo['etn_absorvidos_200']}` cotistas foram absorvidos na AC).
              3. **20 vagas de Cota PcD:** preenchidas pelos 20 primeiros candidatos PcD deferidos que **não** entraram nas listas anteriores (`{resumo['pcd_absorvidos_200']}` absorvido(s) na AC).
            - **Cadastro de Reserva (a partir da chamada 201):** fila única intercalada em blocos de 10:
              - **Cota Étnico-Racial (20%):** posições terminadas em **3 e 8** (`203, 208, 213, 218...` — Subitem **7.1.3**).
              - **Cota PcD (10%):** posições terminadas em **{"4** (`204, 214, 224...` — Subitem **6.1.1**)" if modo_pcd_cr == "edital" else "5** (`205, 215, 225...` — modo alternativo)"}.
              - **Ampla Concorrência (70%):** demais posições, sempre puxando o próximo ativo melhor colocado (mantendo a absorção contínua). Caso alguma cota se esgote, a vaga reverte para a Ampla.
            - **Ressalva:** simulação não oficial; a classificação definitiva ainda depende dos recursos do TAF (08/01/2027), Avaliação Psicológica, Exame Toxicológico, Investigação Social e da nota do Curso de Formação (**Subitem 21.1.2**).
            """
        )
