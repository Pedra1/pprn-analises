"""
Gerador Interativo das 3 Declarações Obrigatórias da Investigação Social (Subitem 17.3.1, alíneas 'k', 'l' e 'm')
e Validador Técnico Pré-Upload (PDF sem senha, Foto <= 1 MB fundo branco e Coerência Temporal de 5 anos).
Os dados digitados são processados exclusivamente na sessão do navegador e não são armazenados em servidor.
"""

import datetime
import hashlib
import pandas as pd
import streamlit as st

from src.investigacao_social.dados_is import LINKS_OFICIAIS_AVALIA
from src.investigacao_social.pdf_tools_is import (
    auditar_foto_bytes,
    auditar_pdf_bytes,
    gerar_pdf_documento_is,
    mesclar_pdfs_bytes,
)


def _render_modelo_text_area(label: str, texto: str, height: int, key_prefix: str) -> None:
    """Renderiza prévia editável cujo conteúdo acompanha imediatamente as alterações dos campos."""
    digest = hashlib.sha256(texto.encode("utf-8")).hexdigest()[:10]
    st.text_area(label, value=texto, height=height, key=f"{key_prefix}_{digest}")


def render_secao_declaracoes():
    """Renderiza o gerador das declarações das alíneas k, l e m pronto para assinatura Gov.br ou impressão."""
    st.markdown(
        """
        <div class="ws-panel" style="border-left: 4px solid #0d6efd;">
            <div class="ws-panel-header">
                <span class="ws-panel-title">Gerador das Declarações Obrigatórias (Alíneas 'k', 'l' e 'm' — Subitem 17.3.1)</span>
                <span class="ws-code">PROCESSAMENTO LOCAL • LGPD</span>
            </div>
            <div style="font-size:0.84rem; color:#334155; line-height:1.55;">
                O Edital nº 002/2026 exige três declarações formais assinadas pelo candidato (alíneas <strong>k</strong>, <strong>l</strong> e <strong>m</strong>),
                mas não fornece modelo pré-pronto em anexo. Preencha seus dados abaixo para gerar os textos <strong>fielmente redigidos nos exatos termos do subitem 17.3.1</strong>,
                salve em PDF (imprimindo a página ou colando no Word/Google Docs) e assine gratuitamente com o
                <strong>Assinador Digital Gov.br</strong> (Lei Federal nº 14.063/2020) ou de próprio punho idêntico ao seu documento de identidade.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    c1, c2, c3 = st.columns(3)
    with c1:
        nome = st.text_input("Nome completo (sem abreviações):", placeholder="Ex.: JOÃO DA SILVA SOUZA", key="is_gen_nome")
    with c2:
        cpf = st.text_input("CPF:", placeholder="Ex.: 000.000.000-00", key="is_gen_cpf")
    with c3:
        rg = st.text_input("RG / CIN e Órgão Emissor:", placeholder="Ex.: 0000000 ITEP/RN", key="is_gen_rg")

    c4, c5, c6 = st.columns(3)
    with c4:
        inscricao = st.text_input("Nº de Inscrição no Concurso:", placeholder="Ex.: 0000000", key="is_gen_insc")
    with c5:
        cidade_assinatura = st.text_input("Cidade/UF de assinatura:", value="Natal/RN", key="is_gen_cid")
    with c6:
        data_assinatura = st.text_input(
            "Data da declaração:",
            value=datetime.date.today().strftime("%d/%m/%Y"),
            key="is_gen_data",
        )

    nome_fmt = nome.strip().upper() if nome.strip() else "[SEU NOME COMPLETO]"
    cpf_fmt = cpf.strip() if cpf.strip() else "[000.000.000-00]"
    rg_fmt = rg.strip().upper() if rg.strip() else "[Nº RG / ÓRGÃO EMISSOR]"
    insc_fmt = inscricao.strip() if inscricao.strip() else "[Nº DE INSCRIÇÃO]"
    local_data = f"{cidade_assinatura.strip() or 'Natal/RN'}, {data_assinatura.strip()}."

    qualificacao = (
        f"Eu, {nome_fmt}, inscrito(a) no CPF sob o nº {cpf_fmt}, portador(a) do Documento de Identidade "
        f"nº {rg_fmt}, candidato(a) ao cargo de Policial Penal no Concurso Público regido pelo Edital nº 002/2026 – "
        f"SEAD/SEAP-RN (Inscrição nº {insc_fmt})"
    )

    t_k, t_l, t_m, t_pmrn, t_val = st.tabs([
        "Alínea 'k' • Sanção por Inidoneidade",
        "Alínea 'l' • Inquéritos, Juizado e Ação Penal",
        "Alínea 'm' • Cidades dos Últimos 5 Anos",
        "Requerimento PMRN (Alínea 'g')",
        "Checklist de Validação Pré-Upload",
    ])

    with t_k:
        tipo_k = st.radio(
            "Situação quanto a sanções por inidoneidade:",
            options=[
                "Não estou cumprindo qualquer sanção por inidoneidade (Padrão)",
                "Possuo ocorrência/observação a declarar transparentemente",
            ],
            horizontal=True,
            key="is_radio_k",
        )
        obs_k = ""
        if "Possuo" in tipo_k:
            obs_k = st.text_area(
                "Descreva objetivamente o órgão, número do processo administrativo, data e situação atual:",
                placeholder="Ex.: Processo Administrativo nº ..., perante ..., situação ...",
                key="is_obs_k",
            )

        corpo_k = (
            "DECLARO, para fins de comprovação na etapa de Investigação Social prevista no subitem 17.3.1, alínea \"k\", "
            "do Edital nº 002/2026 – SEAD/SEAP-RN, sob as penas da lei (art. 299 do Código Penal), que NÃO estou cumprindo "
            "qualquer sanção por inidoneidade aplicada por órgão público e/ou entidade das esferas federal, estadual, "
            "municipal e/ou distrital."
            if "Não estou" in tipo_k
            else (
                "DECLARO, para fins de comprovação na etapa de Investigação Social prevista no subitem 17.3.1, alínea \"k\", "
                "do Edital nº 002/2026 – SEAD/SEAP-RN, em estrita observância ao dever de veracidade e boa-fé, a seguinte "
                f"informação relativa a procedimento administrativo/sanção: {obs_k.strip() or '[DESCREVER DETALHES E ANEXAR CERTIDÃO]'}. "
                "Fora o exposto, não cumpro qualquer outra sanção restritiva perante órgãos ou entidades das esferas federal, estadual, municipal ou distrital."
            )
        )

        texto_k = (
            "DECLARAÇÃO DE INEXISTÊNCIA DE SANÇÃO POR INIDONEIDADE\n"
            "(Subitem 17.3.1, alínea \"k\", do Edital nº 002/2026 – SEAD/SEAP-RN)\n\n"
            f"{qualificacao}, {corpo_k}\n\n"
            "Por ser expressão da verdade, firmo a presente declaração para que produza os devidos efeitos legais.\n\n"
            f"{local_data}\n\n"
            "______________________________________________________\n"
            f"{nome_fmt}\n"
            f"CPF: {cpf_fmt}"
        )
        _render_modelo_text_area(
            "Texto pronto — Alínea 'k' (copie para salvar em PDF e assinar):",
            texto_k,
            height=270,
            key_prefix="out_txt_k",
        )
        pdf_k = gerar_pdf_documento_is(
            "DECLARAÇÃO DE INEXISTÊNCIA DE SANÇÃO POR INIDONEIDADE",
            'Subitem 17.3.1, alínea "k", do Edital nº 002/2026 - SEAD/SEAP-RN',
            "\n".join(texto_k.splitlines()[2:]),
        )
        dk1, dk2, dk3 = st.columns(3)
        with dk1:
            st.download_button(
                "Baixar PDF A4 sem senha (.PDF)",
                data=pdf_k,
                file_name="declaracao_alinea_k_inidoneidade.pdf",
                mime="application/pdf",
                type="primary",
                width="stretch",
            )
        with dk2:
            st.download_button(
                "Baixar Rascunho (.TXT)",
                data=texto_k.encode("utf-8"),
                file_name="declaracao_alinea_k_inidoneidade.txt",
                mime="text/plain",
                width="stretch",
            )
        with dk3:
            st.link_button("Emitir Certidão CGU/CEIS ↗", url="https://certidoes.cgu.gov.br/", width="stretch")

    with t_l:
        tipo_l = st.radio(
            "Situação quanto a inquéritos policiais, transação penal ou ações penais:",
            options=[
                "Nunca respondi nem respondo a inquérito, transação penal ou ação penal (Padrão)",
                "Já tive ou tenho BO/TCO/Inquérito arquivado, transação penal ou ação (Modelo com Ressalva Transparente)",
            ],
            horizontal=False,
            key="is_radio_l",
        )
        obs_l = ""
        if "Já tive" in tipo_l:
            st.warning(
                "Orientação fundamental: NUNCA assine declaração negativa caso já tenha figurado em TCO, Inquérito Policial (mesmo arquivado), "
                "Transação Penal ou Ação Penal. Declare com total transparência abaixo e junte no mesmo PDF a **Certidão Narrativa (Objeto e Pé)** "
                "ou decisão de arquivamento/extinção de punibilidade."
            )
            obs_l = st.text_area(
                "Descreva o nº dos autos/procedimento, delegacia/juízo, tipificação, data e desfecho (ex.: arquivado / extinta a punibilidade):",
                placeholder="Ex.: Termo Circunstanciado / Inquérito nº 0000000-00.2021.8.20.0001, perante o Juizado Especial de ..., devidamente arquivado com extinção da punibilidade em ..., conforme Certidão Narrativa anexa.",
                key="is_obs_l",
            )

        corpo_l = (
            "DECLARO, para fins de comprovação na etapa de Investigação Social prevista no subitem 17.3.1, alínea \"l\", "
            "do Edital nº 002/2026 – SEAD/SEAP-RN, sob as penas da lei (art. 299 do Código Penal), que NÃO respondo e "
            "NÃO respondi a inquérito policial (estadual, federal ou militar), NÃO faço transação penal em Juizado Especial "
            "Criminal e NÃO tive nem tenho contra mim, em curso, ação penal por crime de qualquer natureza."
            if "Nunca respondi" in tipo_l
            else (
                "DECLARO, para fins da etapa de Investigação Social prevista no subitem 17.3.1, alínea \"l\", do Edital nº 002/2026 – "
                "SEAD/SEAP-RN, em estrito cumprimento à boa-fé objetiva e à veracidade das informações, que não possuo condenação criminal "
                "com trânsito em julgado sem extinção de punibilidade/reabilitação (item 17.1 do Edital e Tema 22/STF), prestando "
                f"esclarecimento expresso acerca do seguinte registro formal devidamente documentado em certidão anexa:\n\n"
                f"- {obs_l.strip() or '[INFORMAR Nº DO PROCEDIMENTO, ÓRGÃO/JUÍZO E SITUAÇÃO ATUAL/ARQUIVAMENTO]'}\n\n"
                "Declaro, ademais, que fora o registro acima esclarecido e comprovado documentalmente, não respondo a qualquer outro "
                "inquérito policial (estadual, federal ou militar), transação em juizado especial ou ação penal em curso."
            )
        )

        texto_l = (
            "DECLARAÇÃO RELATIVA A INQUÉRITOS POLICIAIS, TRANSAÇÃO PENAL E AÇÕES PENAIS\n"
            "(Subitem 17.3.1, alínea \"l\", do Edital nº 002/2026 – SEAD/SEAP-RN)\n\n"
            f"{qualificacao}, {corpo_l}\n\n"
            "Por ser expressão da verdade, firmo a presente declaração para os fins de direito.\n\n"
            f"{local_data}\n\n"
            "______________________________________________________\n"
            f"{nome_fmt}\n"
            f"CPF: {cpf_fmt}"
        )
        _render_modelo_text_area(
            "Texto pronto — Alínea 'l' (copie para salvar em PDF e assinar):",
            texto_l,
            height=290,
            key_prefix="out_txt_l",
        )
        pdf_l = gerar_pdf_documento_is(
            "DECLARAÇÃO RELATIVA A INQUÉRITOS POLICIAIS, TRANSAÇÃO PENAL E AÇÕES PENAIS",
            'Subitem 17.3.1, alínea "l", do Edital nº 002/2026 - SEAD/SEAP-RN',
            "\n".join(texto_l.splitlines()[2:]),
        )
        dl1, dl2 = st.columns(2)
        with dl1:
            st.download_button(
                "Baixar PDF A4 sem senha (.PDF)",
                data=pdf_l,
                file_name="declaracao_alinea_l_inqueritos_acoes.pdf",
                mime="application/pdf",
                type="primary",
                width="stretch",
            )
        with dl2:
            st.download_button(
                "Baixar Rascunho (.TXT)",
                data=texto_l.encode("utf-8"),
                file_name="declaracao_alinea_l_inqueritos_acoes.txt",
                mime="text/plain",
                width="stretch",
            )

    with t_m:
        st.caption("Informe em ordem cronológica todas as cidades/estados e endereços onde você residiu de janeiro/2022 até janeiro/2027:")
        residencias_raw = st.text_area(
            "Histórico de cidades e endereços nos últimos 5 anos (1 período por linha):",
            value="01/2022 até a presente data — Cidade: Natal/RN | Endereço: Rua [Nome da Rua], nº [00], Bairro [Bairro], CEP [59000-000]",
            height=110,
            key="is_res_5anos",
        )

        texto_m = (
            "DECLARAÇÃO DE LOCAIS DE RESIDÊNCIA NOS ÚLTIMOS 5 (CINCO) ANOS\n"
            "(Subitem 17.3.1, alínea \"m\", do Edital nº 002/2026 – SEAD/SEAP-RN)\n\n"
            f"{qualificacao}, DECLARO, para fins de comprovação na etapa de Investigação Social prevista no subitem 17.3.1, "
            "alínea \"m\", do Edital nº 002/2026 – SEAD/SEAP-RN, sob as penas da lei, que resido e/ou residi nos últimos "
            "5 (cinco) anos exclusivamente no(s) município(s) e endereço(s) discriminado(s) a seguir:\n\n"
            f"{residencias_raw.strip()}\n\n"
            "Por ser expressão da verdade, firmo a presente declaração.\n\n"
            f"{local_data}\n\n"
            "______________________________________________________\n"
            f"{nome_fmt}\n"
            f"CPF: {cpf_fmt}"
        )
        _render_modelo_text_area(
            "Texto pronto — Alínea 'm' (copie para salvar em PDF e assinar):",
            texto_m,
            height=270,
            key_prefix="out_txt_m",
        )
        pdf_m = gerar_pdf_documento_is(
            "DECLARAÇÃO DE LOCAIS DE RESIDÊNCIA NOS ÚLTIMOS 5 (CINCO) ANOS",
            'Subitem 17.3.1, alínea "m", do Edital nº 002/2026 - SEAD/SEAP-RN',
            "\n".join(texto_m.splitlines()[2:]),
        )
        dm1, dm2 = st.columns(2)
        with dm1:
            st.download_button(
                "Baixar PDF A4 sem senha (.PDF)",
                data=pdf_m,
                file_name="declaracao_alinea_m_residencias_5_anos.pdf",
                mime="application/pdf",
                type="primary",
                width="stretch",
            )
        with dm2:
            st.download_button(
                "Baixar Rascunho (.TXT)",
                data=texto_m.encode("utf-8"),
                file_name="declaracao_alinea_m_residencias_5_anos.txt",
                mime="text/plain",
                width="stretch",
            )

    with t_pmrn:
        st.markdown(
            """
            <div class="ws-panel" style="border-left: 4px solid #0f172a;">
                <div class="ws-panel-header">
                    <span class="ws-panel-title">Instruções para Solicitação / Declaração à Polícia Militar do RN (PMRN — Alínea 'g')</span>
                    <span class="ws-code">comandogeral@pm.rn.gov.br</span>
                </div>
                <div style="font-size:0.83rem; color:#1e293b; line-height:1.58;">
                    <strong>1. Como funciona na PMRN:</strong> A PMRN não emite certidão de antecedentes criminais comum para civis, mas expede via SEI uma
                    <strong>Certidão Nominal Oficial</strong> atestando a inexistência de vínculo funcional/antecedentes na Corporação para apresentação à banca.<br>
                    <strong>2. Passo a passo do envio:</strong> Envie um e-mail para <code>comandogeral@pm.rn.gov.br</code> com o texto abaixo
                    <strong>anexando obrigatoriamente cópia legível do RG (frente e verso) e CPF</strong> em PDF ou imagem.<br>
                    <strong>3. Onde usar a resposta:</strong> Ao receber o PDF da certidão emitida pelo Gabinete do Comando-Geral (SEI), junte-o na <strong>Alínea 'g'</strong>
                    junto com a Certidão da Polícia Federal (SINIC), Certidão Criminal/Auditoria Militar do TJRN, Declaração da PCRN e Ofício da Polícia Científica.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        p_col1, p_col2, p_col3 = st.columns(3)
        with p_col1:
            pm_nasc = st.text_input("Data de nascimento:", placeholder="DD/MM/AAAA", key="is_pm_nasc")
            pm_nat = st.text_input("Naturalidade:", placeholder="Ex.: Natal/RN", key="is_pm_nat")
        with p_col2:
            pm_mae = st.text_input("Nome completo da mãe:", placeholder="Ex.: MARIA ...", key="is_pm_mae")
            pm_pai = st.text_input("Nome completo do pai:", placeholder="Ex.: JOSÉ ...", key="is_pm_pai")
        with p_col3:
            pm_cidades = st.text_input("Município(s) no RN (últimos 5 anos):", placeholder="Ex.: Natal/RN e Mossoró/RN", key="is_pm_cid5")
            pm_tel = st.text_input("Telefone / WhatsApp:", placeholder="(84) 9XXXX-XXXX", key="is_pm_tel")

        pm_end = st.text_input(
            "Endereço atual completo:",
            placeholder="Rua ..., nº ..., Bairro ..., Cidade/UF, CEP ...",
            key="is_pm_end",
        )
        pm_perfil = st.radio(
            "Situação perante a PMRN:",
            options=[
                "Candidato Civil (sem vínculo funcional atual ou anterior com a PMRN)",
                "Militar ou Ex-Militar Estadual da PMRN",
            ],
            horizontal=True,
            key="is_pm_perfil",
        )

        assunto_pm = (
            "Solicitação de Certidão de Antecedentes / Nada Consta (Candidato Civil) – "
            "Investigação Social Concurso Polícia Penal RN (Edital nº 002/2026)"
            if "Civil" in pm_perfil
            else "Solicitação de Certidão Negativa Disciplinar / Funcional – Investigação Social Concurso Polícia Penal RN (Edital nº 002/2026)"
        )
        condicao_txt = (
            "na condição de cidadão civil (sem vínculo funcional atual ou anterior com a Polícia Militar do RN), "
            "solicitar a expedição de Certidão Negativa de Antecedentes / Nada Consta (ou declaração formal de inexistência "
            "de registros ou vínculo nos arquivos desta Corporação)"
            if "Civil" in pm_perfil
            else "na condição de militar/ex-militar estadual desta Corporação, solicitar a expedição de Certidão Negativa "
            "Disciplinar / Funcional de Antecedentes"
        )

        texto_pmrn = (
            f"PARA: comandogeral@pm.rn.gov.br\n"
            f"ASSUNTO: {assunto_pm}\n"
            "ANEXO OBRIGATÓRIO: Cópia do RG (frente e verso) e CPF\n"
            "------------------------------------------------------------------------\n\n"
            "Excelentíssimo(a) Senhor(a) Comandante-Geral da Polícia Militar do Estado do Rio Grande do Norte,\n\n"
            f"Cumprimentando-o(a) respeitosamente, venho, {condicao_txt}, em formato PDF, para fins de comprovação na etapa de "
            "Investigação Social do Concurso Público para o cargo de Policial Penal do Estado do Rio Grande do Norte – Edital nº 002/2026 "
            "(SEAD/SEAP-RN), conforme exigência prevista no subitem 17.3.1, alínea \"g\", do referido Edital.\n\n"
            "Seguem meus dados completos para consulta e emissão:\n\n"
            f"- Nome completo: {nome_fmt}\n"
            f"- CPF: {cpf_fmt}\n"
            f"- RG / Órgão Emissor: {rg_fmt}\n"
            f"- Data de nascimento: {pm_nasc.strip() or '[DD/MM/AAAA]'}\n"
            f"- Filiação: {pm_mae.strip().upper() or '[NOME COMPLETO DA MÃE]'} e {pm_pai.strip().upper() or '[NOME COMPLETO DO PAI]'}\n"
            f"- Naturalidade: {pm_nat.strip() or '[CIDADE/UF]'}\n"
            f"- Município(s) de residência no RN nos últimos 5 anos: {pm_cidades.strip() or '[CIDADE(S)/RN]'}\n"
            f"- Endereço atual: {pm_end.strip() or '[SEU ENDEREÇO COMPLETO]'}\n"
            f"- Telefone / WhatsApp: {pm_tel.strip() or '[(84) 9XXXX-XXXX]'}\n\n"
            "Segue em anexo cópia do meu documento de identidade (RG) e CPF.\n\n"
            "Desde já agradeço a atenção e coloco-me à disposição para quaisquer informações complementares.\n\n"
            "Atenciosamente,\n\n"
            f"{nome_fmt}\n"
            "Candidato(a) – Concurso Público Policial Penal RN (Edital nº 002/2026)\n"
            f"Inscrição nº {insc_fmt}"
        )

        _render_modelo_text_area(
            "Modelo completo do e-mail/requerimento para a PMRN:",
            texto_pmrn,
            height=340,
            key_prefix="out_txt_pmrn",
        )
        corpo_pmrn = texto_pmrn.split("------------------------------------------------------------------------", 1)[-1].strip()
        pdf_pmrn = gerar_pdf_documento_is(
            "REQUERIMENTO DE CERTIDÃO DE ANTECEDENTES / NADA CONSTA",
            "Polícia Militar do Estado do Rio Grande do Norte (PMRN) - Alínea 'g'",
            f"PARA: comandogeral@pm.rn.gov.br\nASSUNTO: {assunto_pm}\n\n{corpo_pmrn}",
        )
        dp1, dp2 = st.columns(2)
        with dp1:
            st.download_button(
                "Baixar Requerimento PMRN (.PDF)",
                data=pdf_pmrn,
                file_name="requerimento_pmrn_comandogeral_alinea_g.pdf",
                mime="application/pdf",
                type="primary",
                width="stretch",
            )
        with dp2:
            st.download_button(
                "Baixar Modelo (.TXT)",
                data=texto_pmrn.encode("utf-8"),
                file_name="requerimento_pmrn_comandogeral_alinea_g.txt",
                mime="text/plain",
                width="stretch",
            )

    with t_val:
        st.markdown(
            """
            <div class="ws-panel" style="border-left: 4px solid #dc2626;">
                <div class="ws-panel-header">
                    <span class="ws-panel-title">Conferência Técnica de Arquivos Pré-Upload (Processamento em Memória)</span>
                    <span class="ws-tag ws-tag-alert">SEM SALVAR NO SERVIDOR</span>
                </div>
                <div style="font-size:0.83rem; color:#334155; line-height:1.55;">
                    Envie seus arquivos abaixo apenas para testar se abrem sem senha, se a foto respeita o limite de <strong>1 MB</strong> ou para juntar
                    várias certidões da mesma alínea em um único PDF. Os bytes ficam somente na memória RAM durante a leitura e são descartados ao fechar a aba.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        val_pdfs = st.file_uploader(
            "1. Testar PDFs (verifica senha, páginas, integridade e tamanho):",
            type=["pdf"],
            accept_multiple_files=True,
            key="is_val_pdfs",
        )
        if val_pdfs:
            resultados_pdf = [auditar_pdf_bytes(f.name, f.getvalue()) for f in val_pdfs]
            qtd_bloq = sum(1 for r in resultados_pdf if r["protegido_senha"])
            qtd_erro = sum(1 for r in resultados_pdf if not r["valido"] and not r["protegido_senha"])
            if qtd_bloq > 0:
                st.error(f"Atenção: {qtd_bloq} arquivo(s) estão protegidos por senha e precisam ser reemitidos/impressos em PDF sem senha antes do envio.")
            elif qtd_erro > 0:
                st.warning(f"{qtd_erro} arquivo(s) apresentaram erro de leitura. Confira antes de enviar à banca.")
            else:
                st.success(f"Todos os {len(resultados_pdf)} PDFs abriram normalmente sem senha.")
            df_aud = pd.DataFrame([
                {
                    "Arquivo": r["nome"],
                    "Status": r["status"],
                    "Páginas": r["paginas"],
                    "Tamanho (KB)": r["tamanho_kb"],
                    "Observação": r["mensagem"],
                }
                for r in resultados_pdf
            ])
            st.dataframe(df_aud, width="stretch", hide_index=True)

        val_foto = st.file_uploader(
            "2. Conferir Foto de Rosto (JPG/PNG, máximo 1.024 KB e fundo branco):",
            type=["jpg", "jpeg", "png"],
            key="is_val_foto",
        )
        if val_foto is not None:
            info_foto = auditar_foto_bytes(val_foto.name, val_foto.getvalue())
            f_c1, f_c2, f_c3 = st.columns(3)
            f_c1.metric("Tamanho", f"{info_foto['tamanho_kb']:.1f} KB", "Limite: 1.024 KB")
            f_c2.metric("Resolução", f"{info_foto['largura']}×{info_foto['altura']} px", info_foto["formato"] or "—")
            f_c3.metric("Bordas (luminosidade)", f"{info_foto['luminancia_bordas']:.0f}/255", "Claro" if info_foto["fundo_claro"] else "Conferir fundo")
            if info_foto["alertas"]:
                for al in info_foto["alertas"]:
                    st.warning(al)
            else:
                st.success("Foto dentro do limite de tamanho, formato aceito e com bordas claras.")

        with st.expander("3. Juntar vários PDFs da mesma alínea em um único PDF sem senha", expanded=False):
            pdfs_merge = st.file_uploader(
                "Selecione os PDFs na ordem desejada (ex.: TJRN, depois TJPE, depois TJCE):",
                type=["pdf"],
                accept_multiple_files=True,
                key="is_merge_pdfs",
            )
            nome_merge = st.text_input(
                "Nome do arquivo final:",
                value="alinea_consolidada_sem_senha.pdf",
                key="is_merge_name",
            )
            if pdfs_merge and len(pdfs_merge) >= 2:
                nomes_disponiveis = [f.name for f in pdfs_merge]
                ordem_sel = st.multiselect(
                    "Ordem das páginas (opcional; se vazio, mantém a ordem do upload):",
                    options=nomes_disponiveis,
                    default=nomes_disponiveis,
                    key="is_merge_order",
                )
                mapa_arquivos = {f.name: f.getvalue() for f in pdfs_merge}
                lista_ordenada = [(n, mapa_arquivos[n]) for n in (ordem_sel or nomes_disponiveis) if n in mapa_arquivos]
                if lista_ordenada:
                    pdf_final, erros_merge = mesclar_pdfs_bytes(lista_ordenada)
                    if erros_merge:
                        for er in erros_merge:
                            st.error(er)
                    elif pdf_final:
                        fn_out = nome_merge.strip() or "alinea_consolidada_sem_senha.pdf"
                        if not fn_out.lower().endswith(".pdf"):
                            fn_out += ".pdf"
                        st.download_button(
                            f"Baixar PDF único ({len(lista_ordenada)} arquivos • {len(pdf_final)/1024:.1f} KB)",
                            data=pdf_final,
                            file_name=fn_out,
                            mime="application/pdf",
                            type="primary",
                            width="stretch",
                            key="btn_dl_merged_pdf",
                        )
            elif pdfs_merge:
                st.caption("Envie pelo menos 2 PDFs para juntar.")

        st.markdown("##### Checklist Manual de Conferência Final (08/01 a 28/01/2027)")
        st.checkbox("1. TESTE DE SENHA DO PDF (Art. 2º, 'b'): Todos os PDFs abriram direto sem pedir CPF ou senha.", key="val_up_1")
        st.checkbox("2. TESTE DA FOTO DE ROSTO (Item 17.3.1): Minha foto tem fundo 100% branco, rosto totalmente visível sem óculos/boné e pesa MENOS de 1 MB (1.024 KB).", key="val_up_2")
        st.checkbox("3. TESTE DA VALIDADE IMPRESSA (Item 17.4): Nenhuma certidão tem mais de 90 dias E nenhuma venceu o prazo menor impresso no rodapé (ex.: 30 dias no TJPB).", key="val_up_3")
        st.checkbox("4. TESTE DE COERÊNCIA DE 5 ANOS: Toda cidade listada na minha Declaração da Alínea 'm' possui as respectivas certidões estaduais e de protesto anexadas.", key="val_up_4")
        st.checkbox("5. TESTE DE ASSINATURA DAS DECLARAÇÕES (k, l, m): As 3 declarações estão assinadas digitalmente via Gov.br (assinador.iti.br) ou assinadas à caneta igual ao RG.", key="val_up_5")
        st.checkbox("6. TESTE DE PROTESTO OFICIAL: Anexei Certidão Negativa de Protesto de Títulos oficial dos cartórios (5 anos), e NÃO um print da consulta gratuita da CENPROT.", key="val_up_6")
        st.checkbox("7. CONFERÊNCIA DE PROTOCOLO (Item 17.8): Após o upload na Avalia, abri a tela de protocolos e cliquei em cada anexo enviado para confirmar que não corrompeu.", key="val_up_7")

        st.link_button(
            "Ir para o Assinador Digital Gratuito Gov.br (assinador.iti.br) ↗",
            url=LINKS_OFICIAIS_AVALIA["assinador_govbr"],
            width="stretch",
        )
