"""
Nota Técnica sobre Metodologia Psicométrica, Direitos Autorais (Lei nº 9.610/1998)
e Diretrizes do Conselho Federal de Psicologia (SATEPSI/CFP).
"""

import streamlit as st


@st.dialog("Nota Técnica • Paradigmas Psicométricos e Direitos Autorais", width="large")
def modal_aviso_psicotecnico():
    """Exibe nota técnica clara e objetiva sobre a natureza jurídica e metodológica da plataforma."""
    st.markdown(
        """
        #### 1. Base Legal da Execução de Paradigmas Cognitivos (Lei nº 9.610/1998)
        Esta plataforma é **100% gratuita, aberta e sem qualquer finalidade comercial**. Sua construção
        observa a distinção jurídica estabelecida pelo **Art. 8º, incisos I e II, da Lei Federal nº 9.610/1998
        (Lei de Direitos Autorais)**:

        - **Métodos, regras lógicas e protocolos não são objeto de monopólio autoral:** Procedimentos de avaliação
          cognitiva (como aritmética de dominós em base 7, progressão angular de ponteiros de relógio, dobradura
          isométrica de cubos planificados, cancelamento em rota serpenteada, matrizes booleanas `2×2` e `3×3`,
          associação fisionômica rosto-nome, cadência rítmica de traços em 5 intervalos de 1 minuto e escalas
          psicométricas Likert) constituem **métodos, conceitos matemáticos e sistemas de aferição** de domínio
          científico público.
        - **Ausência de reprodução reprográfica de cadernos comerciais:** Nenhum PDF digitalizado, prancha impressa
          comercial ou gabarito fechado pertencente a editoras restritas (Vetor, Pearson, Hogrefe, Edites, NilaPress)
          é distribuído ou hospedado neste repositório. Todos os estímulos visuais são **renderizados dinamicamente em
          SVG/HTML5 por algoritmos próprios**, preservando a fidelidade estrutural ao formato proposto na literatura
          sem infringir direitos editoriais.
        - **Atividades externas públicas (Wordwall):** Os links externos listados na seção *Prática Wordwall* apontam
          exclusivamente para recursos públicos hospedados na própria plataforma de origem (`wordwall.net`).

        ---

        #### 2. Finalidade Pedagógica e Normas CFP / SATEPSI
        - Os escores líquidos, percentis estimados, índice `NOR` e faixas comportamentais apresentados ao final de
          cada exercício destinam-se exclusivamente ao **treino de familiarização, gestão de tempo e autoconhecimento**
          para a etapa de **17/01/2027** do concurso da Polícia Penal do RN.
        - Os resultados simulados **não configuram laudo, parecer ou diagnóstico psicológico** (ato privativo de
          psicólogo habilitado no CRP nos termos da Lei nº 4.119/1962 e Resoluções CFP nº 09/2018 e nº 08/2025).
        """
    )

    if st.button("Fechar", type="primary", width="stretch"):
        st.rerun()
