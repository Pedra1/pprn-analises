"""
Modal Oficial de Autenticidade, Direitos Autorais e Conformidade Ética (CFP / SATEPSI)
do Módulo Psicotécnico PPRN.
"""

import streamlit as st


@st.dialog("⚖️ Termo de Autenticidade, Propriedade Intelectual & Normas CFP/SATEPSI", width="large")
def modal_aviso_psicotecnico():
    """Exibe o termo jurídico e ético de transparência na entrada do Portal Psicotécnico."""
    st.session_state["psico_disclaimer_visto"] = True

    st.markdown("""
    ### 🛡️ 1. Compromisso com a Legalidade, Direitos Autorais e Ética Profissional
    Em estrita observância à **Lei Federal nº 4.119/1962**, à **Lei de Direitos Autorais (Lei nº 9.610/1998)** e às Resoluções do **Conselho Federal de Psicologia (CFP nº 09/2018 e nº 08/2025 — SATEPSI)**:

    - **Não Reprodução de Testes Restritos:** Instrumentos psicológicos comerciais homologados no SATEPSI (como *BPA-2, TEACO-2, AC, TEPIC-M-2, TEM-R, R-1, G-36, Matrizes de Raven, BFP, IFP-II, CPS, IHS, STAXI-2, Palográfico, Zulliger e Rorschach*) são protegidos por **direitos autorais/patentes de suas respectivas editoras** (Vetor Editora, Pearson/Casa do Psicólogo, Hogrefe, etc.) e têm comercialização e aplicação restritas a psicólogos inscritos no CRP. **Nenhum caderno, prancha oficial, folha comercial ou gabarito protegido é reproduzido ou distribuído neste site.**
    - **Simuladores Cognitivos e Situacionais 100% Autorais (Algorítmicos):** Todos os exercícios práticos desta central utilizam **geração algorítmica dinâmica própria** (vetores geométricos originais, matrizes inéditas em SVG, cenas operacionais próprias e itens situacionais autorais), fundamentados na literatura científica pública da psicometria cognitiva para treinar legitimamente suas capacidades de **atenção, memória, raciocínio lógico, constância rítmica e autoconhecimento**.

    ---

    ### 📋 2. Separação Transparente de Fontes (Selo de Autenticidade)
    Para sua total segurança durante a preparação, todo o conteúdo do portal é identificado por selos claros:
    - 🏛️ **FONTE OFICIAL DO EDITAL:** Regras, datas (aplicação em **17/01/2027** + entrega conjunta do Exame Toxicológico), materiais exigidos (**caneta transparente + lápis preto nº 2**), as **11 características da Tabela 15.1** e os **9 indicadores restritivos do Item 15.10.1** extraídos fielmente do **Edital nº 002/2026 e 1º Termo de Retificação (SEAD/SEAP-RN • Instituto Avalia)**.
    - 📚 **REFERÊNCIA CIENTÍFICA / SATEPSI:** Fichas técnicas meramente informativas sobre o que cada família de testes avalia na literatura psicológica, citando devidamente seus autores e editoras originais.
    - 🧠 **SIMULADO PREPARATÓRIO AUTORAL:** Baterias cronometradas inéditas desenvolvidas exclusivamente para treino de desempenho sob pressão de tempo.

    ---

    ### ⚠️ 3. Caráter Estritamente Pedagógico
    - Os indicadores de desempenho (*Apto Simulado*, *Percentil Estimado*, *NOR* e *Gráfico Radar*) possuem **caráter exclusivamente educativo e de treino**, **não constituindo diagnóstico, laudo ou avaliação psicológica clínica/pericial**, nem garantindo resultado oficial perante a banca examinadora.
    - Este módulo é independente e não possui vínculo institucional com o Instituto Avalia, com o CFP/CRP ou com o Governo do RN.
    """)

    st.write("")
    if st.button("✅ Li, Compreendi e Desejo Iniciar Meu Treinamento", type="primary", width="stretch"):
        st.session_state["psico_disclaimer_visto"] = True
        st.rerun()
