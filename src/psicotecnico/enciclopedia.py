"""
Aba 6: Enciclopédia Técnica dos Testes Psicológicos, Desmistificação Científica & Normas SATEPSI/CFP.
Apresenta fichas técnicas informativas (com devida atribuição autoral/editorial, sem reproduzir
qualquer material comercial protegido), estratégias legítimas de resolução e mitos vs. ciência.
"""

import streamlit as st


def render_aba_enciclopedia():
    """Renderiza a Enciclopédia Técnica dos Instrumentos, Mitos vs. Ciência e Quadro Legal."""
    st.subheader("📚 Enciclopédia Técnica dos Instrumentos & Normas SATEPSI/CFP")
    st.caption(
        "📚 REFERÊNCIA CIENTÍFICA & TRANSPARÊNCIA LEGAL: Fichas técnicas estritamente informativas "
        "baseadas na literatura psicométrica pública e nas diretrizes do Conselho Federal de Psicologia (SATEPSI)."
    )

    t_fam, t_mitos, t_legal = st.tabs([
        "🧪 Famílias de Testes em Concursos Policiais",
        "💡 Mitos da Internet vs. Ciência Real",
        "⚖️ Propriedade Intelectual & SATEPSI",
    ])

    with t_fam:
        st.markdown("""
        Em concursos de **Polícia Penal**, a equipe de psicólogos nomeada pela banca seleciona uma **bateria multitécnica**
        com instrumentos que possuam **parecer favorável vigente no SATEPSI/CFP** na data da aplicação (Item 15.2.2 do Edital PPRN).
        Conhecer a **mecânica cognitiva** de cada família elimina o fator surpresa e reduz drasticamente a ansiedade situacional:
        """)

        with st.expander("1️⃣ Testes de Atenção (Concentrada, Dividida e Alternada)", expanded=True):
            st.markdown("""
            - **Principais instrumentos de referência na literatura/SATEPSI:**
              - **BPA / BPA-2** (*Bateria Psicológica para Avaliação da Atenção* — Fabián Javier Marín Rueda, Vetor Editora): Composta por 3 subtestes cronometrados — **AC** (2 min), **AD** (4 min) e **AA** (2 min 30s) — com 400 estímulos cada.
              - **TEACO-2** (*Teste de Atenção Concentrada* — Fabián Rueda, Vetor Editora): Versão atualizada com parecer favorável para foco sustentado.
              - **AC** (*Teste de Atenção Concentrada* — Suzy Vijande Cambraia, Vetor Editora): Grade clássica de 21×21 setas/triângulos em 5 minutos.
              - **D2-R** (*Teste de Atenção Concentrada Revisado* — Brickenkamp, Hogrefe): Cancelamento de letras com traços sob tempo por linha.
            - **Como a psicometria corrige:** Aplica-se `Pontos = Acertos − (Erros + Omissões)`, contando omissões apenas até o último estímulo alcançado.
            - **Técnica legítima de alta performance:** Varredura ocular contínua linha por linha (da esquerda para a direita, ou em zigue-zague quando autorizado nas instruções), mantendo ritmo constante sem voltar linhas já concluídas e priorizando **zero omissões**.
            """)

        with st.expander("2️⃣ Testes de Inteligência Geral e Raciocínio Não-Verbal (Fator G)", expanded=False):
            st.markdown("""
            - **Principais instrumentos de referência na literatura/SATEPSI:**
              - **R-1** (*Teste Não-Verbal de Inteligência* — Rynaldo de Oliveira / Alves, Vetor Editora): 40 itens figurais/geométricos em ~30 minutos, muito frequente em carreiras policiais.
              - **G-36 / G-38** (*Teste Não-Verbal de Inteligência* — Efraim Rojas Boccalandro, Vetor Editora): 36/38 matrizes lógicas de complexidade crescente para ensino médio/superior.
              - **APM / Matrizes Progressivas de Raven** (*J. C. Raven*, Pearson): Matrizes abstratas organizadas em séries progressivas.
              - **BPR-5** (*Bateria de Provas de Raciocínio* — Primi & Almeida, Pearson): Subtestes abstrato, verbal, espacial, numérico e mecânico.
            - **Padrões lógicos universais para dominar:** (1) Progressão aritmética de elementos, (2) Rotação horária/anti-horária de 45° ou 90°, (3) Permutação em Quadrado Latino (cada forma/cor aparece 1 vez por linha e coluna), e (4) Superposição booleana visual (soma de traços, interseção ou anulação de traços iguais — XOR).
            """)

        with st.expander("3️⃣ Testes de Memória Visual e de Reconhecimento", expanded=False):
            st.markdown("""
            - **Principais instrumentos de referência na literatura/SATEPSI:**
              - **TEPIC-M-2** (*Teste Pictórico de Memória* — Fabián Rueda, Vetor Editora): Exposição de prancha com dezenas de figuras agrupáveis em ambientes (Céu/Ar, Terra e Água) por **1 minuto**, seguida de **2 minutos** para evocação escrita.
              - **TEM-R / MEMORE** (*Testes de Memória de Reconhecimento* — Rueda / Rabelo et al.): Memorização de figuras/formas geométricas seguida de folha de reconhecimento misturando alvos verdadeiros e distratores semelhantes (`P = Acertos − Falsos Positivos`).
            - **Técnica legítima de memorização:** Divida mentalmente o quadro em quadrantes ou categorias semânticas (ex: objetos no alto, veículos/ferramentas no centro, animais/água na base) e conte quantos itens conseguiu ancorar em cada setor. Na folha de reconhecimento, **nunca chute** itens duvidosos, pois falsos positivos descontam acertos!
            """)

        with st.expander("4️⃣ Testes Expressivos de Personalidade e Ritmo (Uso do Lápis nº 2)", expanded=False):
            st.markdown("""
            - **Instrumento clássico de referência:** **O Teste Palográfico** (*Agostinho Minicucci / Iraí Cristina Boccato Alves*, Vetor Editora — parecer Favorável no SATEPSI).
            - **Mecânica de sala:** Folha sem pauta + Lápis preto nº 2. Faz-se um treino prévio (5 tempos de 30s) e, em seguida, o exame principal de **5 tempos de 1 minuto contínuos**, fazendo um pequeno traço horizontal a cada comando `"SINAL!"` do aplicador.
            - **Variáveis técnicas avaliadas:**
              1. **Produtividade Total:** Soma dos traços nos 5 minutos (energia vital, iniciativa e capacidade produtiva).
              2. **NOR (Nível de Oscilação Rítmica):** Regularidade entre os 5 minutos (`Σ|Ti+1 − Ti| × 100 / Total`). Oscilações baixas/moderadas (~3 a 10) refletem estabilidade emocional e resistência à fadiga.
              3. **Qualidade Gráfica:** Verticalidade/inclinação estável, pressão média firme (sem rasgar o papel nem fazer traço fantasma apagado), paralelismo, organização das margens e linhas horizontais que não despencam no final.
            """)

        with st.expander("5️⃣ Inventários Fatoriais de Personalidade, Habilidades Sociais e Controle da Raiva", expanded=False):
            st.markdown("""
            - **Principais instrumentos de referência na literatura/SATEPSI:**
              - **BFP** (*Bateria Fatorial de Personalidade* — Nunes, Hutz & Nunes, Pearson — Favorável SATEPSI): 126 itens em escala Likert de 1 a 7 baseados nos *Big Five* (**Neuroticismo, Extroversão, Socialização, Realização e Abertura**).
              - **IFP-II** (*Inventário Fatorial de Personalidade* — Pasquali, Azevedo & Ghesti / Leme et al., Pearson — Favorável SATEPSI): 100 itens avaliando necessidades psicológicas de Murray (Desempenho, Ordem, Persistência, Deferência, Afiliação, Assistência, Autonomia, Dominância, Agressão, etc.).
              - **CPS** (*Escalas de Personalidade de Comrey* — Vetor Editora), **IHS-2-Del-Prette** (*Inventário de Habilidades Sociais* — Del Prette, Pearson) e **STAXI-2** (*Inventário de Expressão de Raiva como Estado e Traço* — Spielberger, Vetor Editora).
            - **Princípio fundamental:** Inventários cruzam itens diretos, itens invertidos e **escalas de validade / desejabilidade social**. O perfil policial penal exige **equilíbrio funcional** (alta estabilidade emocional, responsabilidade, ordem, persistência e autocontrole, com assertividade/agressividade controlada na faixa média — nem explosiva, nem passiva).
            """)

        with st.expander("6️⃣ Técnicas Projetivas (Manchas de Zulliger / Rorschach e Técnicas Gráficas)", expanded=False):
            st.markdown("""
            - **Zulliger (Z-Teste Coletivo/Individual — 3 pranchas) e Rorschach (10 pranchas):** Avaliam estrutura perceptiva, contato com a realidade (qualidade formal `F+`), integração intelectual (`G` global vs `D` detalhe prático), controle afetivo (integração forma-cor `FC` vs cor pura impulsiva `C`) e empatia/criatividade (movimento humano `M`).
            - **Cuidado essencial:** Nunca tente decorar "respostas prontas de apostilas antigas da internet"! Psicólogos peritos identificam imediatamente respostas decoradas artificiais, falta de naturalidade no tempo de reação ou incapacidade de apontar a localização coerente no inquérito. Observe a prancha inteira com calma (10s a 20s), descreva formas claras e plausíveis integradas à realidade objetiva e evite conteúdos mórbidos/violentos gratuitos (mutilações, explosões caóticas, sangue puro sem forma).
            """)

    with t_mitos:
        st.markdown("#### 💡 Os 5 Maiores Erros que Reprovam Candidatos Bem-Intencionados")
        mitos = [
            (
                "Mito 1: 'Vou marcar nota máxima (1 ou 7) em tudo para parecer o policial perfeito'",
                "Nos inventários de personalidade, negar falhas humanas universais (ex: dizer que jamais sentiu cansaço, nunca esqueceu nada na vida ou nunca ficou levemente chateado) estoura a **Escala de Desejabilidade Social / Tendenciosidade**, invalidando seu protocolo por simulação utópica! Prefira respostas firmes, porém humanas e consistentes (ex: 2 e 6 na escala de 7 pontos, ou 2 e 4/5 coerentes na escala de 5 pontos).",
            ),
            (
                "Mito 2: 'No teste de atenção o importante é chegar até a última linha da folha a qualquer custo'",
                "Falso! Como a fórmula desconta `Erros + Omissões` dos seus acertos (`P = A − E − O`), correr desesperadamente pulando 15 símbolos pelo caminho destrói sua pontuação líquida e ainda reprova no critério **Qualidade / Controle de Impulsos**! Velocidade só vale quando acompanhada de varredura limpa sem omissões.",
            ),
            (
                "Mito 3: 'Para Polícia Penal preciso mostrar zero agressividade e 100% submissão'",
                "Olhe o **Item 15.10.1, inciso III do Edital PPRN**: reprova tanto a agressividade *muito exacerbada* QUANTO a *muito diminuída*! Um Policial Penal excessivamente passivo/submisso não consegue conter crises nem impor normas legais. O edital exige **Agressividade Controlada (Assertividade e Firmeza Proporcional)**.",
            ),
            (
                "Mito 4: 'No Palográfico vou contar 120 traços na cabeça em cada minuto para dar NOR zero'",
                "Contar traços mentalmente trava a fluidez psicomotora, gera micro-pausas artificiais no fim do minuto e derruba o NOR abaixo de 1,5 (sinal clássico de rigidez/artificialidade mecânica). Treine a **cadência natural do punho** com o nosso Fiscal Virtual até seu ritmo estabilizar organicamente!",
            ),
            (
                "Mito 5: 'Psicotécnico é loteria subjetiva e não adianta treinar'",
                "A avaliação psicológica segue tabelas estatísticas normativas padronizadas (percentis) aprovadas pelo CFP. Treinar atenção, memória de curto prazo, raciocínio matricial, resistência muscular do punho com lápis nº 2 e qualidade de sono melhora comprovadamente sua performance real e elimina o nervosismo do desconhecido!",
            ),
        ]
        for tit, exp in mitos:
            st.markdown(f"""
            <div class="card p-3 mb-2 border-start border-4 border-warning bg-white">
                <div class="fw-bold text-dark">{tit}</div>
                <div class="text-secondary mt-1" style="font-size:0.89rem; line-height:1.55;">{exp}</div>
            </div>
            """, unsafe_allow_html=True)

    with t_legal:
        st.markdown("""
        #### ⚖️ Conformidade Jurídica, Direitos Autorais e Normas do CFP (SATEPSI)
        Esta plataforma foi construída seguindo as melhores práticas jurídicas e éticas aplicáveis no Brasil:

        1. **Respeito Integral à Propriedade Intelectual (Lei nº 9.610/1998):**
           Todos os testes psicológicos comerciais (cadernos, pranchas visuais, crivos, itens literais e tabelas normativas proprietárias) pertencem aos seus respectivos autores científicos e editoras (*Vetor Editora Psico-Pedagógica, Pearson Clinical / Casa do Psicólogo, Hogrefe CETEPP*, entre outras). **Este portal não hospeda, não exibe e não distribui PDFs, planilhas ou cópias de instrumentos protegidos.**
        2. **Observância às Resoluções do Conselho Federal de Psicologia (Lei nº 4.119/1962, Res. CFP nº 09/2018 e Res. CFP nº 08/2025):**
           A comercialização, posse de material privativo e aplicação clínica/seletiva de testes psicológicos homologados no SATEPSI são atos privativos de psicólogos regularmente inscritos no CRP.
        3. **Tecnologia Autoral de Treinamento Cognitivo:**
           Assim como um candidato treina corrida e barra fixa para o TAF ou resolve questões inéditas para a Prova Objetiva, todos os simuladores interativos deste módulo utilizam **algoritmos geradores próprios** (matrizes matemáticas em SVG, grades vetoriais dinâmicas e cenários situacionais originais) voltados ao desenvolvimento legítimo de foco atencional, memória operacional, raciocínio lógico e autoconhecimento frente ao Perfil Profissiográfico público da **Tabela 15.1 do Edital nº 002/2026**.
        """)
