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
            "3. Bateria BPR-5 Completa (RV, RA, RE, RM, RN), V-47, TRI e TSP (Blocos / Julgamento / Fluência)",
            """
            - **TSP-Julgamento (54 itens em 5 minutos) e TSP-Blocos (24 pilhas em 5 minutos):** Provas de fluidez decisória sob alta pressão temporal. No **TSP-Blocos**, lembre-se de contabilizar sempre os cubos ocultos nas camadas inferiores que sustentam as colunas visíveis no topo.
            - **BPR-5 RN (Séries Numéricas Duplas):** Exige descobrir os **dois próximos números** (`1º = 2º`). Se a diferença simples oscilar (`+4, -2, +4, -2` ou `2, 5, 4, 6, 8, 7`), separe imediatamente os termos de posição ímpar dos termos de posição par (séries intercaladas).
            - **BPR-5 RM (Raciocínio Mecânico):** Revise 4 princípios rápidos: (1) engrenagens em contato direto ou correia cruzada (`X`) invertem o sentido de rotação, e a menor gira mais rápido; (2) cada polia móvel divide a força por 2; (3) equilíbrio de alavanca obedece `F₁·d₁ = F₂·d₂`; (4) pressão hidrostática depende apenas da profundidade `h`, não da largura do vaso.
            - **BPR-5 RE (Cubos Planificados):** Em qualquer planificação em cruz, faces separadas por uma casa intermediária são **opostas** no cubo montado e **jamais podem aparecer juntas** na vista isométrica.
            """,
        ),
        (
            "4. Memória de Faces (MVR), Fisionômica (TSP Rostos e Nomes), TEM-R-2, Memória F e TEPIC-M",
            """
            - **MVR / Memória de Faces e TEM-R-2:** Jamais chute figuras incertas! No **MVR**, a cada 2 erros perde-se 1 acerto; no **TEM-R-2**, figuras complexas valem `+2 pts`, simples valem `+1 pt`, mas **cada falso positivo desconta `-3 pts`**.
            - **Memória F / TMV:** Foque nos detalhes assimétricos que costumam ser espelhados nos distratores (hora marcada nos ponteiros, lado da alça ou do cabo, quantidade de fechos e direção de listras).
            - **TSP Rostos e Nomes:** Atenção redobrada a sobrenomes repetidos entre pessoas diferentes e à 5ª alternativa (`Não foi mostrado`), que responde por parcela relevante dos itens da folha.
            """,
        ),
        (
            "5. Palográfico e Planilhas de Personalidade (BFP, IPHEXA, NEO-PI-R, IFP-II, EFN-R, CPS, IHS-2, BDEFS, ESAVI-B, EATA e BAI)",
            """
            - **Modo Planilha Automática na Estação:** Todos os 13 inventários funcionam como pastas de trabalho do Excel: digite o valor direto na coluna `C` (o cursor desce automaticamente), cole colunas inteiras com *Colar Coluna*, alterne o *Modo Estudo* para visualizar a escala de cada item e pressione `F9` (ou clique na aba *RESULTADO*) para ver a tabela completa de crivo com `APTO` / `INAPTO`.
            - **BFP (102 itens, 17 Facetas, 1–7) & NEO-PI-R (60 itens, DF..CF):** O perfil policial exige **Neuroticismo reduzido** (`<= P50/P55`), **Realização/Conscienciosidade elevada** (`>= P40/P50`) e **Extroversão, Socialização/Amabilidade e Abertura equilibradas**, mantendo coerência entre itens diretos e invertidos.
            - **IPHEXA (HEXACO — 85 itens, 1–5):** Avalia 6 grandes fatores incluindo **Honestidade-Humildade** (Modéstia e Sinceridade `>= P50`), **Emotividade controlada** (`<= P40`), **Amabilidade** (`>= P50`) e **Conscienciosidade/Extroversão** (`P50 a P90`).
            - **BDEFS, EFN-R, ESAVI-B, EATA e BAI:** Medem autorregulação executiva, estabilidade emocional, controle de impulsos e agressividade controlada. Evite tanto picos descontrolados quanto a marcação `0` absoluta artificial (defensividade extrema — Item 15.10.1-III).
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
