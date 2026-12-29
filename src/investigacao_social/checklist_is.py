"""
Checklist Interativo e Personalizável de Documentos da Investigação Social (Subitem 17.3.1 do Edital nº 002/2026).
Adapta automaticamente a lista de certidões conforme os Estados de residência nos últimos 5 anos (RN, CE, PB e PE),
sexo do candidato e status de emissão, com links diretos oficiais e exportação CSV/JSON.
"""

import datetime
import json
import os
import pandas as pd
import streamlit as st

from src.investigacao_social.dados_is import (
    DADOS_ESTADOS_IS,
    DOCUMENTOS_GERAIS_E_FEDERAIS,
    DATA_FIM_ENVIO_IS,
    DATA_INICIO_ENVIO_IS,
    LINK_SISCERT_PCRN,
    LINKS_OFICIAIS_AVALIA,
    OFICIO_PCIRN_ITEP_PATH,
)


def _badge_canal(canal: str) -> str:
    c_up = canal.upper()
    if c_up == "ONLINE":
        return '<span class="ws-code" style="background:#dcfce7;color:#14532d;">100% ONLINE</span>'
    if "APP" in c_up:
        return '<span class="ws-code" style="background:#dbeafe;color:#1e3a8a;">APP OFICIAL</span>'
    return f'<span class="ws-code" style="background:#fef3c7;color:#92400e;">{canal}</span>'


def _badge_custo(custo: str) -> str:
    if "gratuito" in custo.lower() and "taxa" not in custo.lower():
        return '<span class="ws-tag" style="background:#f0fdf4 !important;color:#166534 !important;border-color:#bbf7d0;">GRATUITO</span>'
    return f'<span class="ws-tag" style="background:#fffbeb !important;color:#92400e !important;border-color:#fde68a;">{custo.upper()}</span>'


def _montar_lista_documentos(ufs_selecionadas: list[str], sexo: str, outro_estado: bool) -> list[dict]:
    lista = []
    for doc in DOCUMENTOS_GERAIS_E_FEDERAIS:
        if doc["obrigatorio_para"] == "masculino" and sexo != "Masculino":
            continue
        item = dict(doc)
        item["grupo_exibicao"] = "1. Documentos Pessoais, Federais, Nacionais e Declarações"
        lista.append(item)

    for uf in ufs_selecionadas:
        est = DADOS_ESTADOS_IS.get(uf)
        if not est:
            continue
        for doc_est in est["documentos"]:
            item = dict(doc_est)
            item["esfera"] = f"Estadual / Municipal ({uf})"
            item["grupo_exibicao"] = f"2. Certidões Estaduais e Cartórios Locais — {est['nome']} ({uf})"
            lista.append(item)

    if outro_estado:
        lista.append({
            "id": "outro_uf_extra",
            "alinea": "Alíneas d, e, f, g, h, j",
            "titulo": "[Outra UF / DF] Certidões do TJ, TRF respectivo, Polícia Civil/Instituto de Identificação e Protesto (5 anos)",
            "orgao": "Tribunal de Justiça, TRF da Região, Polícia Civil e Cartórios da outra UF onde residiu",
            "esfera": "Estadual / Outra UF",
            "canal": "HÍBRIDO",
            "custo": "Variável por UF",
            "validade_regra": "Expedidas há no máximo 90 dias (respeitada validade menor impressa)",
            "url_primaria": "https://www.pesquisaprotesto.com.br/",
            "label_url_primaria": "CENPROT Nacional (Protesto)",
            "url_secundaria": "https://www.cjf.jus.br/",
            "label_url_secundaria": "Portal CJF (Justiça Federal)",
            "resumo": "Como você indicou residência em outro estado fora de RN/CE/PB/PE entre 2022 e 2027, deve reunir também as certidões estaduais e de protesto dessa localidade.",
            "como_obter": (
                "Emita no Tribunal de Justiça dessa UF as certidões Cível, Criminal, Execução Penal, Interdição/Tutela e Auditoria Militar; "
                "no portal da Polícia Civil / Instituto de Identificação local o Atestado de Antecedentes; no TRF correspondente a Cível e Criminal Federal; "
                "e via CENPROT a Certidão Negativa de Protesto (5 anos) da(s) cidade(s) onde morou."
            ),
            "alerta": "Mescle os PDFs de múltiplos estados por alínea (sem senha) para não faltar nenhuma jurisdição declarada na Alínea 'm'.",
            "grupo_exibicao": "3. Jurisdição Adicional Fora do Eixo RN/CE/PB/PE",
        })

    return lista


def render_secao_checklist():
    """Renderiza o painel interativo de checklist com filtro por estado, progresso e links diretos."""
    hoje = datetime.date.today()
    dias_inicio = (DATA_INICIO_ENVIO_IS - hoje).days
    dias_fim = (DATA_FIM_ENVIO_IS - hoje).days

    st.session_state.setdefault("is_check_done", {})
    if not st.session_state.get("is_check_hydrated"):
        st.session_state["is_check_hydrated"] = True
        qp_done = str(st.query_params.get("is_done", "")).strip()
        if qp_done:
            for raw_id in qp_done.split(","):
                doc_id_qp = raw_id.strip()
                if doc_id_qp:
                    st.session_state["is_check_done"][doc_id_qp] = True
                    st.session_state[f"ck_is_doc_{doc_id_qp}"] = True

    # Acesso rápido ao sistema oficial da banca Avalia e regras vitais de formato
    st.markdown(
        """
        <div class="ws-panel" style="border-left: 4px solid #0d6efd;">
            <div class="ws-panel-header">
                <span class="ws-panel-title">Acesso Oficial de Envio e Regras Eliminatórias de Formato (Item 17.3.1 e Art. 2º da Convocação)</span>
                <span class="ws-tag ws-tag-dark">PRAZO: 08/01 A 28/01/2027</span>
            </div>
            <div style="font-size:0.84rem; color:#1e293b; line-height:1.55;">
                <strong>1. Formato obrigatório:</strong> Todos os documentos (exceto a foto de rosto, que deve ter fundo branco e até <strong>1 MB</strong>) devem ser enviados <strong>exclusivamente em PDF legível e SEM SENHA</strong>. O envio de PDF protegido por senha é motivo expresso passível de eliminação.<br>
                <strong>2. Regra dupla de validade (Item 17.4):</strong> Certidões emitidas há no máximo <strong>90 dias</strong> da data de envio <strong>E dentro da validade própria impressa na certidão</strong> (ex.: certidões do TJPB valem apenas <strong>30 dias</strong> — prevalece sempre o menor prazo!).<br>
                <strong>3. Abrangência territorial de 5 anos:</strong> As certidões locais e estaduais devem cobrir <strong>todas as cidades e estados</strong> onde você reside ou residiu entre <strong>janeiro/2022 e janeiro/2027</strong> (domicílio eleitoral: últimos 2 anos).
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    b1, b2, b3 = st.columns(3)
    with b1:
        st.link_button(
            "Página do Concurso PPRN (Avalia — Envio em 08/01) ↗",
            url=LINKS_OFICIAIS_AVALIA["pagina_concurso"],
            width="stretch",
        )
    with b2:
        st.link_button(
            "Declaração PCRN — Sistema SISCERT (Alínea g) ↗",
            url=LINK_SISCERT_PCRN,
            width="stretch",
        )
    with b3:
        st.link_button(
            "Assinador Digital Gratuito Gov.br (Alíneas k, l, m) ↗",
            url=LINKS_OFICIAIS_AVALIA["assinador_govbr"],
            width="stretch",
        )

    if os.path.exists(OFICIO_PCIRN_ITEP_PATH):
        with open(OFICIO_PCIRN_ITEP_PATH, "rb") as f_itep:
            st.download_button(
                "Baixar Ofício Circular nº 23/2026 — Polícia Científica/ITEP-RN (Portaria nº 013/2018 • Alínea j) [.PDF]",
                data=f_itep.read(),
                file_name="Oficio_Circular_23_2026_PCIRN_ITEP_Portaria_013_2018.pdf",
                mime="application/pdf",
                width="stretch",
            )

    # Configurador de Perfil do Candidato
    st.markdown(
        """
        <div class="ws-panel" style="margin-top:0.5rem; margin-bottom:0.65rem; padding:0.8rem 1rem; background:#f8fafc;">
            <div style="font-size:0.86rem; font-weight:700; color:#0f172a; margin-bottom:2px;">
                Personalize seu Checklist conforme seu Histórico de Residência (Últimos 5 Anos)
            </div>
            <div style="font-size:0.79rem; color:#475569;">
                Selecione todos os estados onde você morou desde janeiro/2022. Se morou em mais de um estado (ex.: PB e RN), marque ambos para listar todos os documentos necessários.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    p1, p2, p3, p4 = st.columns([1.8, 1.0, 1.1, 1.2])
    with p1:
        ufs_sel = st.multiselect(
            "Estados onde residiu nos últimos 5 anos:",
            options=["RN", "CE", "PB", "PE"],
            default=["RN"],
            format_func=lambda u: f"{u} — {DADOS_ESTADOS_IS[u]['nome']}",
            key="is_ufs_sel",
        )
    with p2:
        sexo_sel = st.selectbox(
            "Sexo (Alínea 'c'):",
            options=["Masculino", "Feminino"],
            index=0,
            key="is_sexo_sel",
        )
    with p3:
        filtro_status = st.selectbox(
            "Filtrar exibição:",
            options=[
                "Todos os documentos",
                "Somente pendentes",
                "Somente 100% Online / App",
                "Exige Cartório ou Presencial",
                "Já concluídos",
            ],
            index=0,
            key="is_filtro_lista",
        )
    with p4:
        st.write("")
        outro_uf = st.checkbox("Também morei em outra UF/DF", value=False, key="is_outro_uf")

    if not ufs_sel and not outro_uf:
        st.warning("Selecione pelo menos um Estado acima (RN, CE, PB, PE ou Outra UF) para montar seu checklist personalizado.")
        return

    if "RN" not in ufs_sel:
        st.info(
            "💡 **Dica Estratégica para Candidatos de Fora do RN:** O subitem 17.3.1 exige certidões dos locais de residência dos últimos 5 anos. "
            "Ainda assim, como as certidões judiciais do **TJRN (via app Justiç@RN)** são **100% gratuitas e digitais**, muitos candidatos de CE, PB e PE optam por emiti-las também por cautela adicional. Se desejar incluí-las no seu controle, basta adicionar **RN** no seletor acima."
        )

    docs_ativos = _montar_lista_documentos(ufs_sel, sexo_sel, outro_uf)
    done_map: dict = st.session_state["is_check_done"]

    total_docs = len(docs_ativos)
    concluidos = sum(1 for d in docs_ativos if done_map.get(d["id"], False))
    pct = int(round((concluidos / total_docs) * 100)) if total_docs else 0
    qtd_cartorio_pres = sum(1 for d in docs_ativos if d["canal"] not in ("ONLINE", "APP OFICIAL"))

    # KPIs de Progresso
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Progresso do Dossiê", f"{concluidos} / {total_docs}", f"{pct}% concluído")
    k2.metric("Gratuitos / Digitais", f"{total_docs - qtd_cartorio_pres} itens", "Emissão imediata Web/App")
    k3.metric("Cartório ou Híbridos", f"{qtd_cartorio_pres} itens", "Priorizar antecedência")
    if dias_inicio > 0:
        k4.metric("Abertura do Envio", "08/01/2027", f"Faltam {dias_inicio} dias")
    elif dias_fim >= 0:
        k4.metric("Prazo Final de Envio", "28/01/2027", f"Restam {dias_fim} dias (23h59)")
    else:
        k4.metric("Resultado Definitivo IS", "10/03/2027", "Preliminar: 02/03/2027")

    st.progress(pct / 100.0, text=f"Andamento da sua pasta de Investigação Social: {concluidos} de {total_docs} itens conferidos ({pct}%)")

    # Barra de exportação CSV + Backup/Restauração JSON
    df_export = pd.DataFrame([
        {
            "Status": "CONCLUÍDO" if done_map.get(d["id"], False) else "PENDENTE",
            "Referência Edital": d["alinea"],
            "Documento": d["titulo"],
            "Órgão Emissor": d["orgao"],
            "Canal": d["canal"],
            "Custo": d["custo"],
            "Regra de Validade": d["validade_regra"],
            "Link Oficial Direto": d["url_primaria"] or "",
            "Orientação": d["como_obter"].replace("\n", " "),
        }
        for d in docs_ativos
    ])

    ex1, ex2, ex3 = st.columns([1.4, 1.4, 1.2])
    with ex1:
        st.download_button(
            "Baixar Meu Checklist Completo (.CSV / Excel)",
            data=df_export.to_csv(index=False, sep=";").encode("utf-8-sig"),
            file_name=f"checklist_investigacao_social_pprn_{'_'.join(ufs_sel)}.csv",
            mime="text/csv",
            width="stretch",
        )
    with ex2:
        payload_json = json.dumps(
            {"ufs": ufs_sel, "sexo": sexo_sel, "outro_uf": outro_uf, "concluidos": done_map},
            ensure_ascii=False,
            indent=2,
        )
        st.download_button(
            "Salvar Progresso do Checklist (.JSON)",
            data=payload_json.encode("utf-8"),
            file_name="progresso_checklist_is_pprn.json",
            mime="application/json",
            width="stretch",
        )
    with ex3:
        if st.button("Marcar / Limpar Todos", key="btn_toggle_all_is", width="stretch"):
            marcar = concluidos < total_docs
            for d in docs_ativos:
                done_map[d["id"]] = marcar
                st.session_state[f"ck_is_doc_{d['id']}"] = marcar
            st.rerun()

    with st.expander("Restaurar progresso salvo anteriormente (.JSON)", expanded=False):
        up_json = st.text_area(
            "Cole aqui o conteúdo do seu arquivo 'progresso_checklist_is_pprn.json' para restaurar marcações:",
            height=90,
            key="is_restore_json_txt",
        )
        if st.button("Restaurar Marcações", key="btn_restore_is_json"):
            try:
                parsed = json.loads(up_json)
                if isinstance(parsed, dict) and isinstance(parsed.get("concluidos"), dict):
                    for k_id, val in parsed["concluidos"].items():
                        done_map[k_id] = bool(val)
                        st.session_state[f"ck_is_doc_{k_id}"] = bool(val)
                    st.success("Progresso restaurado com sucesso!")
                    st.rerun()
                else:
                    st.error("Formato JSON inválido.")
            except Exception as exc:
                st.error(f"Não foi possível ler o JSON informado: {exc}")

    # Filtragem para exibição
    docs_filtrados = []
    for d in docs_ativos:
        is_ok = done_map.get(d["id"], False)
        if filtro_status == "Somente pendentes" and is_ok:
            continue
        if filtro_status == "Já concluídos" and not is_ok:
            continue
        if filtro_status == "Somente 100% Online / App" and d["canal"] not in ("ONLINE", "APP OFICIAL"):
            continue
        if filtro_status == "Exige Cartório ou Presencial" and d["canal"] in ("ONLINE", "APP OFICIAL"):
            continue
        docs_filtrados.append(d)

    if not docs_filtrados:
        st.success("Nenhum item encontrado para o filtro atual (todos os itens deste filtro já foram concluídos!).")
        return

    # Renderização agrupada dos cartões de documentos
    grupos_ordem = []
    for d in docs_filtrados:
        if d["grupo_exibicao"] not in grupos_ordem:
            grupos_ordem.append(d["grupo_exibicao"])

    for grp in grupos_ordem:
        st.markdown(f"##### {grp}")
        itens_grp = [d for d in docs_filtrados if d["grupo_exibicao"] == grp]

        for doc in itens_grp:
            doc_id = doc["id"]
            ck_key = f"ck_is_doc_{doc_id}"
            if ck_key not in st.session_state:
                st.session_state[ck_key] = bool(done_map.get(doc_id, False))

            marcado = st.session_state[ck_key]
            borda_cor = "#16a34a" if marcado else ("#d97706" if doc["canal"] not in ("ONLINE", "APP OFICIAL") else "#0d6efd")
            bg_card = "#f0fdf4" if marcado else "#ffffff"

            st.markdown(
                f"""
                <div class="ws-panel" style="border-left: 4px solid {borda_cor}; background:{bg_card}; padding:0.85rem 1.05rem; margin-bottom:0.35rem;">
                    <div style="display:flex; justify-content:space-between; align-items:flex-start; flex-wrap:wrap; gap:8px; margin-bottom:6px;">
                        <div>
                            <span class="ws-tag ws-tag-dark">{doc['alinea']}</span>
                            <strong style="font-size:0.94rem; color:#0f172a; margin-left:6px;">{doc['titulo']}</strong>
                        </div>
                        <div style="display:flex; align-items:center; gap:6px; flex-wrap:wrap;">
                            {_badge_canal(doc['canal'])}
                            {_badge_custo(doc['custo'])}
                            <span class="ws-tag">{doc['validade_regra']}</span>
                        </div>
                    </div>
                    <div style="font-size:0.81rem; color:#475569; margin-bottom:6px;">
                        <strong>Órgão competente:</strong> {doc['orgao']} — {doc['resumo']}
                    </div>
                    <div style="font-size:0.82rem; color:#1e293b; background:#f8fafc; border:1px solid #e2e8f0; border-radius:4px; padding:7px 10px; line-height:1.5; white-space:pre-line;">
                        <strong>Como obter:</strong> {doc['como_obter']}
                    </div>
                    <div style="font-size:0.79rem; color:#991b1b; margin-top:6px; line-height:1.4;">
                        <strong>Ponto de atenção:</strong> {doc['alerta']}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            ac1, ac2, ac3 = st.columns([1.3, 1.35, 1.35])
            with ac1:
                novo_val = st.checkbox(
                    "Documento emitido e salvo em PDF (sem senha)",
                    key=ck_key,
                )
                done_map[doc_id] = novo_val
            with ac2:
                if doc.get("url_primaria"):
                    st.link_button(
                        f"{doc['label_url_primaria']} ↗",
                        url=doc["url_primaria"],
                        width="stretch",
                    )
            with ac3:
                if doc.get("url_secundaria"):
                    st.link_button(
                        f"{doc['label_url_secundaria']} ↗",
                        url=doc["url_secundaria"],
                        width="stretch",
                    )
            st.markdown('<div style="height:6px;"></div>', unsafe_allow_html=True)

    # Sincroniza marcações com a URL (?is_done=...) para sobreviver a recarregamento/favoritos
    marcados_ids = sorted(k for k, v in done_map.items() if v)
    novo_qp_done = ",".join(marcados_ids)
    atual_qp_done = str(st.query_params.get("is_done", ""))
    if len(novo_qp_done) <= 1800 and novo_qp_done != atual_qp_done:
        if novo_qp_done:
            st.query_params["is_done"] = novo_qp_done
        elif "is_done" in st.query_params:
            del st.query_params["is_done"]
