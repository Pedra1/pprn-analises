"""
Fichas Técnicas de Referência Psicométrica, Estratégias de Execução e Nota Legal.
"""

import streamlit as st


def render_aba_enciclopedia():
    """Renderiza fichas sintéticas das famílias de testes aplicadas em concursos policiais."""
    st.markdown(
        """
        <div class="ws-panel">
            <div class="ws-panel-header">
                <span class="ws-panel-title">Referência Técnica por Família de Instrumentos (Literatura / SATEPSI)</span>
                <span class="ws-code">GUIA DE RESOLUÇÃO</span>
            </div>
            <div style="font-size:0.84rem; color:#334155; line-height:1.5;">
                Resumo objetivo das mecânicas de correção, armadilhas de pontuação e técnicas legítimas de varredura
                e gestão de tempo para cada grupo de testes da estação.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    fichas = [
        (
            "1. Atenção Concentrada, Dividida, Alternada e Rotas Serpenteadas (BPA-2, AC, Rotas C/D/A, TAC/TDO)",
            """
            - **Fórmula clássica de apuração:** `Pontos Líquidos = Acertos − (Erros + Omissões)`, contabilizando omissões apenas até o último estímulo efetivamente alcançado.
            - **Particularidade das Rotas de Atenção (C, D e A):** A varredura não volta para a margem esquerda a cada linha; ela segue o fluxo contínuo em zigue-zague (`Linha 1 →`, curva à direita, `← Linha 2`, curva à esquerda, `Linha 3 →`...). Na **Rota A**, símbolos envolvidos por **anel azul** funcionam como gatilhos que trocam imediatamente o alvo que deve ser cancelado nos passos seguintes até o próximo gatilho.
            - **Critério de qualidade (TAC/TDO):** Mais importante que velocidade bruta é manter erros próximos de zero (acima de 4 erros há penalização severa em controle de impulsos).
            """,
        ),
        (
            "2. Matrizes Não-Verbais, Tríades, Dominós e Relógios (G-36/G-38, Raven, WMT-2, R-1, TIG-NV, D-70, Relógios C)",
            """
            - **G-36 / G-38 e Raven:** Organizados em complexidade progressiva — começam com continuidade de texturas e analogias `2×2`, avançam para permutações em quadrado latino `3×3` (onde cada forma, rotação e preenchimento aparece uma vez por linha/coluna) e culminam em álgebra booleana de segmentos (soma de linhas, subtração ou cancelamento `XOR` de traços repetidos).
            - **D-70 (Dominós):** Toda contagem é cíclica em **base 7** (`0, 1, 2, 3, 4, 5, 6, 0, 1...`). Analise sempre a metade superior separadamente da metade inferior antes de testar simetrias cruzadas ou somas por linha.
            - **Relógios (Forma C):** Isole primeiro a regra do **ponteiro curto (horas)** e depois a do **ponteiro longo (minutos)**. As progressões mais frequentes são passos constantes (`+2h / -10min`) ou passos acelerados (`+1, +2, +3, +4`).
            """,
        ),
        (
            "3. Bateria BPR-5 (RV, RA, RE), TRI e TSP-Julgamento",
            """
            - **TSP-Julgamento (54 itens em 5 minutos):** Prova pura de fluidez decisória sob pressão temporal (~5,5 segundos por item). Não trave em uma série numérica difícil: pule e garanta os grupos de 4 letras e séries alfabéticas seguintes.
            - **BPR-5 RE (Cubos Planificados):** Em qualquer planificação em cruz, faces separadas por uma casa intermediária são **opostas** no cubo montado e **jamais podem aparecer juntas** na vista isométrica. Eliminar alternativas com faces opostas resolve a maioria dos itens em segundos; entre as restantes, confira o sentido horário (quiralidade) das três faces adjacentes.
            """,
        ),
        (
            "4. Memória de Faces (MVR), Fisionômica (TSP Rostos e Nomes) e Pictórica (TEPIC-M)",
            """
            - **MVR / Memória de Faces:** Na fase de estudo, codifique mentalmente marcadores estruturais invariantes à mudança de ângulo (linha do cabelo/calvície, formato de sobrancelha, armação de óculos, bigode/barba e tipo de gola). Na folha de reconhecimento, **evite chutar rostos incertos**, pois a regra desconta 1 acerto a cada 2 falsos positivos.
            - **TSP Rostos e Nomes:** Atenção redobrada a sobrenomes repetidos entre pessoas diferentes (ex.: dois candidatos *Santos* ou *Alves*) e à 5ª alternativa (`Não foi mostrado`), que responde por parcela relevante dos itens da folha.
            """,
        ),
        (
            "5. Palográfico e Escalas Comportamentais (BFP, IFP-II, ESAVI-B e EATA)",
            """
            - **Palográfico:** Busque cadência orgânica e confortável do punho (sem contar traços mentalmente), mantendo altura uniforme (~7 mm), pressão média constante, margens alinhadas e `NOR` estável entre `0,9` e `8,5`.
            - **BFP (Big Five — Escala 1 a 7):** O perfil policial combina **Neuroticismo reduzido** (baixa vulnerabilidade, baixa instabilidade emocional e baixa passividade), **Realização elevada** (competência, ponderação e comprometimento) e **Extroversão, Socialização e Abertura equilibradas**.
            - **IFP-II (13 Fatores — Escala 1 a 7):** Favoráveis altos (`B`): *Assistência, Deferência (respeito a normas/hierarquia), Afiliação, Desempenho, Persistência e Ordem*; moderados (`M`): *Intracepção, Mudança, Dominância e Autonomia*; reduzidos/controlados (`R/M` e `R`): *Agressividade controlada, baixo Afago (dependência) e baixa Exibição*.
            - **ESAVI-B e EATA:** Evite a negação zero artificial (que sinaliza defensividade ou passividade excessiva — Item 15.10.1-III). O foco é autocontrole cognitivo, persistência, planejamento de futuro e assertividade proporcional.
            """,
        ),
        (
            "6. Testes Projetivos de Manchas (Zulliger — 3 Cartões & Rorschach)",
            """
            - **Estrutura do Zulliger (Z-Teste Coletivo/Individual):** Composto por **3 cartões** (Cartão I acromático escuro; Cartão II policromático com vermelho/verde/branco; Cartão III preto e vermelho propício a figuras humanas/movimento).
            - **Indicadores técnicos observados pelo psicólogo:**
              - **Qualidade Formal (`F+` / `Fo`):** A resposta precisa corresponder objetivamente ao contorno real da mancha (evite respostas arbitrárias sem suporte visual).
              - **Localização (`G` global e `D` detalhe usual):** Alterne percepções globais integradas com detalhes claros e bem delimitados.
              - **Integração Forma-Cor (`FC`) e Movimento Humano (`M`):** Priorize respostas bem estruturadas pela forma antes da cor, e figuras humanas/animais íntegras em ações construtivas ou neutras.
              - **O que evitar:** Nunca decore respostas prontas artificiais da internet e evite conteúdos mórbidos, sangue puro sem forma, anatomia visceral ou destruição caótica.
            """,
        ),
    ]

    for titulo, corpo in fichas:
        with st.expander(titulo, expanded=False):
            st.markdown(corpo)
