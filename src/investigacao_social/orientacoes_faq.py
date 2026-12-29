"""
Subaba de Orientações Gerais sobre a Investigação Social, Armadilhas de Eliminação,
Jurisprudência Aplicável (STF Tema 22 e STJ) e Central de Dúvidas Comuns (FAQ) com busca rápida.
"""

import pandas as pd
import streamlit as st

from src.investigacao_social.dados_is import CRONOGRAMA_IS, LINKS_OFICIAIS_AVALIA
from src.data_loader import normalizar_texto


ARMADILHAS_CRITICAS_IS = [
    (
        "01 • Enviar PDF protegido por senha",
        "ELIMINAÇÃO EXPRESSA (Art. 2º, 'b' do Edital de Convocação)",
        "Alguns documentos exportados de aplicativos (ou comprovantes oficiais) pedem os primeiros dígitos do CPF para abrir. "
        "O Edital de Convocação da Investigação Social do Concurso 002/2026 adverte expressamente que PDF protegido por senha é passível de eliminação. "
        "Solução simples: abra o arquivo no Chrome/Edge, clique em 'Imprimir' → 'Salvar como PDF' e teste abrir o novo arquivo em aba anônima.",
    ),
    (
        "02 • Omitir BO, TCO, Inquérito Arquivado ou Processo Antigo no Formulário",
        "CAUSA Nº 1 DE INAPTIDÃO EM CARREIRAS POLICIAIS",
        "Ter figurado em Boletim de Ocorrência, TCO, inquérito arquivado ou ação sem trânsito em julgado NÃO pode eliminar automaticamente o candidato "
        "(Tema 22 de Repercussão Geral do STF — RE 560.900 e próprio item 17.1 do Edital). Porém, MENTIR ou OMITIR o fato no formulário configura "
        "quebra de confiança/idoneidade moral e declaração falsa. Sempre declare com transparência e anexe Certidão de Objeto e Pé (Narrativa).",
    ),
    (
        "03 • Ignorar validade menor de 30 ou 60 dias impressa na certidão",
        "ITEM 17.4 DO EDITAL DE ABERTURA",
        "O item 17.4 exige duas condições cumulativas: expedida há no máximo 90 dias E 'dentro do prazo de validade específico constante da mesma'. "
        "Exemplo real: as certidões do TJPB (Paraíba) estampam validade de 30 dias. Se emitidas em 10/12 e enviadas em 20/01, estarão VENCIDAS!",
    ),
    (
        "04 • Anexar print da 'Consulta Gratuita' de Protesto (CENPROT)",
        "ALÍNEA 'd' DO SUBITEM 17.3.1",
        "A pesquisa gratuita do site 'pesquisaprotesto.com.br' informa na própria tela que não substitui certidão. "
        "É obrigatório solicitar a Certidão Negativa de Protesto oficial (abrangência de 5 anos) dos tabelionatos de cada cidade onde morou.",
    ),
    (
        "05 • Esquecer cidades onde morou temporariamente entre 2022 e 2027",
        "ALÍNEAS 'd', 'e', 'g', 'j' e 'm'",
        "Se você morou em outra cidade ou estado para fazer faculdade, trabalhar ou servir às Forças Armadas em qualquer período dos últimos 5 anos "
        "(especialmente se teve comprovante de endereço, contrato, vínculo público ou transferência eleitoral), inclua a localidade e suas certidões.",
    ),
    (
        "06 • Deixar certidões estaduais para a última semana (Homônimos e RG de outra UF)",
        "RISCO OPERACIONAL DE PRAZO",
        "Nomes comuns frequentemente travam a emissão automática nos portais dos TJs (exigindo 3 a 7 dias úteis de análise manual), e candidatos com RG "
        "de outro estado que moraram em CE, PB ou PE não conseguem emitir antecedentes policiais online (precisam de atendimento presencial).",
    ),
]


FAQ_INVESTIGACAO_SOCIAL = [
    {
        "categoria": "Finanças, SPC/Serasa e Protestos",
        "pergunta": "1. Estar com o 'nome sujo' (SPC, Serasa ou dívida bancária/cartão) ou ter título protestado reprova na Investigação Social?",
        "resposta": (
            "**Não reprova por si só.** A jurisprudência consolidada do STJ e dos Tribunais de Justiça (incluindo o TJRN) estabelece que o mero "
            "inadimplemento civil ou dificuldade financeira temporária **não** configura inidoneidade moral nem desvio de conduta incompatível com o cargo policial, "
            "salvo se decorrente de fraude penal comprovada (como estelionato contumaz ou emissão fraudulenta de títulos).\n\n"
            "**Como proceder se você tiver um título protestado no cartório:** Se não puder quitar/cancelar o protesto a tempo, solicite normalmente no cartório a "
            "**Certidão Positiva de Protesto** (nunca deixe de enviar o documento da alínea `d` e nunca omita no formulário caso perguntado) e, se houver campo de esclarecimento, "
            "informe tratar-se de dívida civil ordinária em negociação."
        ),
    },
    {
        "categoria": "Ocorrências Policiais, Processos e STF",
        "pergunta": "2. Já respondi a TCO, Boletim de Ocorrência, Inquérito Policial arquivado, Transação Penal ou Ação Penal em andamento. Serei eliminado?",
        "resposta": (
            "Pelo **Tema 22 de Repercussão Geral do STF (RE 560.900)**: *'Sem previsão constitucionalmente adequada e instituída por lei, não é legítima a cláusula de edital "
            "de concurso público que restrinja a participação de candidato pelo simples fato de responder a inquérito ou ação penal'*.\n\n"
            "Além disso, o próprio **subitem 17.1 do Edital PPRN nº 002/2026** delimita a verificação a *'delitos cuja punibilidade não esteja extinta e não tenha ocorrido a reabilitação'*.\n\n"
            "**Regra de Ouro:** O que mais elimina candidatos nessa situação é **omitir o fato** ou assinar declaração falsa dizendo que nunca respondeu a inquérito. "
            "Declare o fato com exatidão no Formulário da Avalia, utilize o **Modelo com Ressalva Transparente** na Declaração da Alínea `l` e anexe no PDF a **Certidão de Objeto e Pé (Narrativa)** "
            "do juízo/delegacia comprovando o arquivamento, a transação cumprida (que não gera reincidência nem maus antecedentes) ou a fase processual atual."
        ),
    },
    {
        "categoria": "Candidatos de Fora (CE, PB, PE) e Múltiplas Cidades",
        "pergunta": "3. Moro em Pernambuco, Ceará ou Paraíba e nunca morei no RN. Preciso tirar certidões do RN também ou só do meu estado?",
        "resposta": (
            "Pela redação literal das alíneas `d`, `e`, `g` e `j` do subitem 17.3.1, as certidões estaduais e municipais exigidas são as **das cidades/lugares onde o candidato reside e/ou residiu nos últimos 5 anos** "
            "(e domicílio eleitoral dos últimos 2 anos na alínea `i`). Portanto, juridicamente, quem sempre morou em Recife/PE deve apresentar as certidões de Pernambuco/Recife.\n\n"
            "**Recomendação Estratégica de Cautela:** Como a emissão das certidões judiciais do **TJRN (pelo app Justiç@RN)** é **100% gratuita e feita pelo celular**, recomendamos fortemente que candidatos residentes fora do RN "
            "emitam as do seu estado de residência **e também anexem junto a certidão gratuita do TJRN** nas alíneas `e/f`. Já certidão paga de Cartório de Protesto (alínea `d`) você só tira das cidades onde efetivamente residiu nos últimos 5 anos!"
        ),
    },
    {
        "categoria": "Candidatos de Fora (CE, PB, PE) e Múltiplas Cidades",
        "pergunta": "4. Morei em mais de uma cidade ou em mais de um estado nos últimos 5 anos. Como anexo vários arquivos se o site só tiver 1 campo por alínea?",
        "resposta": (
            "Esta é uma dúvida clássica no sistema do Instituto Avalia: quando há um único botão de upload PDF para cada alínea (`a` até `m`), você deve **juntar (mesclar) todas as certidões referentes àquela alínea em um único arquivo PDF multipágina**.\n\n"
            "Exemplo prático (candidato que morou em Campina Grande/PB de 2022 a 2024 e em Natal/RN de 2024 a 2027):\n"
            "- Na **Alínea `d`**, una em 1 único PDF: Distribuição Cível/Criminal/Interdição TJPB + Protesto 5 anos Campina Grande + Distribuição TJRN + Protesto 5 anos Natal.\n"
            "- Na **Alínea `g`**, una em 1 único PDF: Antecedentes Polícia Federal + Antecedentes IPC/Polícia Civil PB + Certidão Criminal TJRN/Auditoria Militar.\n"
            "Sempre verifique se todas as páginas ficaram nítidas, na orientação correta e **sem senha**."
        ),
    },
    {
        "categoria": "Peculiaridades Estaduais (RN, CE, PB e PE)",
        "pergunta": "5. No Rio Grande do Norte o antigo ITEP-RN (Polícia Científica) e a Polícia Civil não emitem mais Atestado de Antecedentes. O que anexo nas alíneas 'g' e 'j'?",
        "resposta": (
            "Exatamente: no Estado do RN, tanto a Polícia Científica (`pci.rn.gov.br`, antigo ITEP — Portaria nº 013/2018-GDG-ITEP) quanto a Polícia Civil (Portaria nº 011/2014-GDG/PCRN) "
            "encerraram a expedição de Atestado de Antecedentes Criminais para fins civis, centralizando a certidão estadual no **Tribunal de Justiça do RN (TJRN — Portaria Conjunta nº 25/2024)**.\n\n"
            "- **Se você residiu apenas no RN nos últimos 5 anos:**\n"
            "  - **Alínea `g`:** Emite na hora a **Declaração Nominal oficial da PCRN** no sistema **SISCERT** (`https://sinf2.policiacivil.rn.gov.br/siscert/Home/index`) e mescle no PDF com a Certidão da **Polícia Federal (SINIC)** e a Certidão Criminal/Auditoria Militar do **TJRN**.\n"
            "  - **Alínea `j`:** Baixe aqui no painel o PDF oficial do **Ofício Circular nº 23/2026 da Polícia Científica/ITEP-RN** (que transcreve a **Portaria nº 013/2018-GDG-ITEP**) e mescle com a Certidão Negativa de Antecedentes Criminais do **TJRN**.\n"
            "- **Se você residiu em CE, PB ou PE:** Nesses três estados os Institutos de Identificação (**PEFOCE-CE**, **IPC-PB** e **IITB/SDS-PE**) continuam emitindo normalmente o atestado próprio — então você **deve obrigatoriamente** anexá-los!"
        ),
    },
    {
        "categoria": "Peculiaridades Estaduais (RN, CE, PB e PE)",
        "pergunta": "6. Sou civil (nunca servi à Polícia Militar). Como cumpro a exigência de 'antecedentes da Polícia Militar' da Alínea 'g'?",
        "resposta": (
            "As Polícias Militares estaduais (PMRN, PMCE, PMPB, PMPE) **não possuem banco de dados de antecedentes criminais de cidadãos civis**, pois sua competência disciplinar restringe-se aos militares estaduais.\n\n"
            "Para candidatos **civis**, a inexistência de crimes militares estaduais é comprovada oficialmente pela **Certidão Negativa da Justiça Militar Estadual (Vara da Auditoria Militar)** expedida gratuitamente pelo Tribunal de Justiça de cada estado "
            "(TJRN via `certidoes.tjrn.jus.br` / `Justiç@RN`, TJCE via `SIRECE`, TJPB via `CERTO` e TJPE via `Certidões Unificadas`), somada à **Declaração da Alínea `l`** (onde você declara não responder a inquérito policial militar).\n\n"
            "**Blindagem extra opcional no RN:** Caso deseje também um documento nominal da própria **PMRN**, envie e-mail para `comandogeral@pm.rn.gov.br` anexando RG (frente e verso) e CPF utilizando o modelo pronto na aba **Gerador de Declarações → Requerimento PMRN (Alínea 'g')** — o Comando-Geral costuma responder com uma Certidão oficial via SEI.\n\n"
            "Já se você **é ou foi policial/bombeiro militar** (ou servidor da segurança no Ceará/Pernambuco), deve obrigatoriamente anexar também a certidão negativa disciplinar da respectiva Corregedoria (**DP/Corregedoria PMRN**, **CGD-CE**, **Corregedoria PMPB** ou **Corregedoria Geral SDS-PE**)."
        ),
    },
    {
        "categoria": "Peculiaridades Estaduais (RN, CE, PB e PE)",
        "pergunta": "7. Morei no Ceará ou em Pernambuco, mas meu RG é de outro estado e o site da SSPDS-CE / SDS-PE recusa emitir online. Como resolver?",
        "resposta": (
            "Essa é uma das principais travas práticas do Nordeste:\n"
            "- **No Ceará (SSPDS / PEFOCE):** O portal online só valida números de RG emitidos pela SSPDS-CE. Quem tem RG de outra UF deve solicitar presencialmente em posto da **PEFOCE / Vapt Vupt** (Fortaleza, Juazeiro do Norte ou Sobral) portando documento oficial com foto e CPF.\n"
            "- **Em Pernambuco (SDS-PE / IITB):** O portal web valida o RG emitido pela SDS/SSP-PE. Quem possui RG de outro estado deve comparecer a uma unidade do **Expresso Cidadão** ou à sede do **Instituto de Identificação Tavares Buril (IITB — Rua da Aurora, Recife)**, ou contatar formalmente a Unidade Técnica de Identificação Criminal (`utic.criminal@iitb.pe.gov.br`).\n"
            "- **Na Paraíba (IPC / PCPB):** Caso não libere online, dirija-se ao posto do **IPC em qualquer Casa da Cidadania** (João Pessoa, Campina Grande, Patos, Sousa, Cajazeiras, Guarabira)."
        ),
    },
    {
        "categoria": "Formato PDF, Assinatura, Cartórios e Prazos",
        "pergunta": "8. As declarações das alíneas 'k', 'l' e 'm' precisam de firma reconhecida em cartório ou posso assinar pelo Gov.br?",
        "resposta": (
            "**Não precisa gastar com reconhecimento de firma em cartório.** O subitem 17.3.1 não exige reconhecimento de firma. Você tem duas opções totalmente válidas:\n"
            "1. **Assinatura Digital Gov.br (Recomendada e Gratuita):** Gere o PDF da declaração e assine gratuitamente em `assinador.iti.br` com conta Gov.br Prata ou Ouro (validade jurídica plena conforme Lei Federal nº 14.063/2020). Confirme apenas que o PDF assinado abre sem senha.\n"
            "2. **Assinatura Manuscrita:** Imprima a declaração, assine à caneta exatamente igual à assinatura constante no seu RG/CNH que será enviado na Alínea `a`, e digitalize em PDF nítido."
        ),
    },
    {
        "categoria": "Formato PDF, Assinatura, Cartórios e Prazos",
        "pergunta": "9. Qual a diferença entre a certidão de Interdição e Tutela do Tribunal de Justiça e a do Cartório de Registro Civil?",
        "resposta": (
            "As ações de interdição, tutela e curatela tramitam no **Poder Judiciário Estadual** (Varas de Família/Cíveis) e, quando julgadas procedentes, são registradas no **Livro 'E' do 1º Ofício de Registro Civil das Pessoas Naturais** da comarca do interditado.\n\n"
            "- Todos os 4 Tribunais (**TJRN, TJCE, TJPB e TJPE**) emitem **gratuitamente** certidão judicial negativa abrangendo ações cíveis / interdição, tutela e curatela.\n"
            "- Já o **Protesto de Títulos** (também citado na Alínea `d`) **não existe no Tribunal de Justiça** — ele é 100% extrajudicial e **precisa obrigatoriamente** ser emitido nos Cartórios/Tabelionatos de Protesto (ou via CENPROT com certidão digital oficial de 5 anos)."
        ),
    },
    {
        "categoria": "Formato PDF, Assinatura, Cartórios e Prazos",
        "pergunta": "10. Sou candidata do sexo feminino. O sistema vai exigir anexo no campo de quitação militar (Alínea 'c')?",
        "resposta": (
            "A Alínea `c` do subitem 17.3.1 traz expressamente entre parênteses: **`(sexo masculino)`**. No sistema do Instituto Avalia, o campo costuma ser opcional/desabilitado para candidatas do sexo feminino. "
            "Caso, por eventual trava técnica de formulário web, o sistema marque o upload como campo obrigatório, basta anexar um PDF simples de 1 página declarando ser candidata do sexo feminino, isenta do serviço militar obrigatório em tempo de paz nos termos do art. 143, § 2º, da Constituição Federal."
        ),
    },
    {
        "categoria": "Ocorrências Policiais, Processos e STF",
        "pergunta": "11. Processos cíveis comuns (divórcio, pensão alimentícia, inventário, ação trabalhista, cobrança ou Juizado Cível) reprovam?",
        "resposta": (
            "**Não.** Ações cíveis de família, consumidor, trânsito sem crime, cobrança ou reclamações trabalhistas fazem parte do exercício regular do direito constitucional de ação e **não afetam** a idoneidade moral. "
            "Apenas tenha atenção: se você figura como autor ou réu em ação cível, a sua certidão cível (Alínea `e`) poderá sair **Positiva** (ou *Consta*). Nesse caso, baixe também a **Certidão Narrativa / Objeto e Pé** do processo cível (pelo próprio PJe ou secretaria da vara) e junte no mesmo PDF para demonstrar de imediato à comissão da SEAP que se trata de demanda cível comum."
        ),
    },
    {
        "categoria": "Ocorrências Policiais, Processos e STF",
        "pergunta": "12. Multas de trânsito, carteira vencida ou processo de suspensão da CNH eliminam na Investigação Social?",
        "resposta": (
            "Infrações administrativas de trânsito (multas comuns) **não** são antecedentes criminais e não reprovam na Investigação Social (note que o cargo exige CNH categoria B válida na posse/investidura conforme Anexo I do Edital, então regularize eventual CNH vencida ou suspensa antes da nomeação!). "
            "Cuidado apenas se houve **crime de trânsito** (ex.: art. 306 do CTB — embriaguez ao volante com inquérito ou TCO/ação penal), hipótese em que deve ser declarado com certidão narrativa na Alínea `l`."
        ),
    },
    {
        "categoria": "Funcionamento da Fase e Recursos",
        "pergunta": "13. Quem julga a Investigação Social: a banca Instituto Avalia ou a Polícia Penal (SEAP/RN)?",
        "resposta": (
            "Conforme o **subitem 17.2 do Edital**: *'A investigação social é de competência da Secretaria de Estado da Administração Penitenciária (SEAP/RN), e será realizada mediante análise de certidões e documentos'*. "
            "O **Instituto Avalia** atua como plataforma oficial de coleta eletrônica dos PDFs, divulgação das listas e processamento do protocolo recursal."
        ),
    },
    {
        "categoria": "Funcionamento da Fase e Recursos",
        "pergunta": "14. Posso emitir todas as minhas certidões agora em dezembro ou é melhor esperar janeiro de 2027?",
        "resposta": (
            "**Estratégia ideal em 2 etapas:**\n"
            "1. **AGORA (Dezembro/2026):** Faça um **teste de emissão gratuita** em todos os sites dos Tribunais e Polícias para descobrir hoje se o seu CPF/nome sai automático ('Nada Consta') ou se cai em bloqueio de **homônimo** ou trava de **RG de outro estado**. Se travar, você já ganha semanas preciosas para pedir presencialmente!\n"
            "2. **A PARTIR DE 02 A 08 DE JANEIRO DE 2027:** Emita as vias definitivas para o upload (que ocorre de **08/01 a 28/01/2027**). Assim, **100% das suas certidões** estarão com menos de 30 dias na data do envio, blindando você até mesmo contra certidões de validade curta (como os 30 dias do TJPB!)."
        ),
    },
    {
        "categoria": "Funcionamento da Fase e Recursos",
        "pergunta": "15. A comissão olha redes sociais ou pode pedir documentos extras depois de 28/01/2027?",
        "resposta": (
            "Sim para ambos:\n"
            "- **Diligências complementares (Item 17.5):** A Comissão Examinadora pode solicitar, a qualquer tempo durante a investigação, documentos adicionais para esclarecimento de fatos.\n"
            "- **Caráter continuado até a posse (Item 17.13):** A Investigação Social não termina em 10/03/2027; ela permanece aberta durante todo o Curso de Formação até o ato de posse. Evite postagens públicas incompatíveis com o decoro policial, brigas de trânsito/vizinhança ou qualquer exposição indevida até a efetiva investidura."
        ),
    },
]


def render_secao_orientacoes():
    """Renderiza orientações completas da Investigação Social, armadilhas de eliminação, cronograma e FAQ."""
    st.markdown(
        """
        <div class="ws-panel" style="border-left: 4px solid #0f172a;">
            <div class="ws-panel-header">
                <span class="ws-panel-title">Como Funciona a Investigação Social da Polícia Penal RN (Item 17 • LC Estadual nº 566/2016)</span>
                <span class="ws-code">SEAP/RN + INSTITUTO AVALIA</span>
            </div>
            <div style="font-size:0.84rem; color:#1e293b; line-height:1.6;">
                A Investigação Social tem caráter <strong>eliminatório e continuado até a posse</strong> (itens 17.1 e 17.13).
                A análise de mérito cabe diretamente à <strong>Secretaria de Estado da Administração Penitenciária (SEAP/RN)</strong>,
                enquanto o <strong>Instituto Avalia</strong> recebe eletronicamente o Formulário de Informações, a foto frontal e os documentos em PDF
                entre <strong>08/01/2027 e 28/01/2027</strong>.<br>
                O objetivo jurídico da etapa é duplo: <strong>(1)</strong> comprovar documentalmente a ausência de antecedentes criminais com punibilidade ativa; e
                <strong>(2)</strong> aferir a idoneidade moral, a boa-fé e a veracidade das declarações prestadas pelo futuro Policial Penal.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Cronograma específico da Investigação Social
    st.markdown("##### Cronograma Oficial da Etapa de Investigação Social (Policial Penal)")
    st.dataframe(
        pd.DataFrame([
            {
                "Evento Oficial": c["evento"],
                "Data / Prazo": c["periodo"],
                "Base no Edital": c["referencia"],
                "Observação Prática": c["destaque"],
            }
            for c in CRONOGRAMA_IS
        ]),
        width="stretch",
        hide_index=True,
    )

    l1, l2, l3 = st.columns(3)
    with l1:
        st.link_button("Edital de Abertura nº 002/2026 (PDF Oficial) ↗", url=LINKS_OFICIAIS_AVALIA["edital_abertura_pdf"], width="stretch")
    with l2:
        st.link_button("1º Termo de Retificação — Cronograma (PDF) ↗", url=LINKS_OFICIAIS_AVALIA["retificacao_cronograma_pdf"], width="stretch")
    with l3:
        st.link_button("Referência: Convocação IS 17/12/2026 (Regras PDF) ↗", url=LINKS_OFICIAIS_AVALIA["edital_convocacao_is_referencia_pdf"], width="stretch")

    # As 6 Armadilhas que mais eliminam
    st.markdown("##### As 6 Armadilhas que Mais Eliminam Candidatos na Investigação Social")
    cols_arm = st.columns(2)
    for idx, (titulo, tag, texto) in enumerate(ARMADILHAS_CRITICAS_IS):
        with cols_arm[idx % 2]:
            st.markdown(
                f"""
                <div class="ws-panel" style="border-left: 4px solid #dc2626; min-height: 188px; padding: 0.85rem 1rem;">
                    <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:6px; flex-wrap:wrap; margin-bottom:6px;">
                        <strong style="font-size:0.9rem; color:#0f172a;">{titulo}</strong>
                        <span class="ws-tag ws-tag-alert">{tag}</span>
                    </div>
                    <div style="font-size:0.81rem; color:#334155; line-height:1.52;">{texto}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # Central de Dúvidas Comuns (FAQ Interativo)
    st.markdown("##### Dúvidas Comuns dos Candidatos (FAQ Completo)")
    f1, f2 = st.columns([1.6, 1.4])
    categorias = ["Todas as categorias"] + sorted(list({q["categoria"] for q in FAQ_INVESTIGACAO_SOCIAL}))
    with f1:
        busca_faq = st.text_input(
            "Pesquisar dúvida por palavra-chave:",
            placeholder="Ex.: Serasa, TCO, homônimo, senha, ITEP, RG de outro estado, mulher, CNH...",
            key="is_faq_search",
        )
    with f2:
        cat_sel = st.selectbox("Filtrar por tema:", options=categorias, key="is_faq_cat")

    termo = normalizar_texto(busca_faq) if busca_faq.strip() else ""
    filtradas = []
    for item in FAQ_INVESTIGACAO_SOCIAL:
        if cat_sel != "Todas as categorias" and item["categoria"] != cat_sel:
            continue
        if termo and termo not in normalizar_texto(item["pergunta"] + " " + item["resposta"]):
            continue
        filtradas.append(item)

    if not filtradas:
        st.info("Nenhuma pergunta encontrada para o termo pesquisado. Limpe o campo de busca para ver todas as 15 dúvidas respondidas.")
    else:
        for idx, item in enumerate(filtradas):
            with st.expander(f"{item['pergunta']}  •  [{item['categoria']}]", expanded=(idx < 2 or bool(termo))):
                st.markdown(item["resposta"])
