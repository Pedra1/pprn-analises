"""
Configurações Oficiais, Parâmetros Técnicos, Perfil Profissiográfico (Tabela 15.1)
e Presets de Baterias de Simulado para a Avaliação Psicológica PPRN (Edital nº 002/2026).
"""

import datetime

# ==============================================================================
# 1. DATAS OFICIAIS DA AVALIAÇÃO PSICOLÓGICA & EXAME TOXICOLÓGICO (RETIFICADAS)
# ==============================================================================
DATA_CONVOCACAO_PSICO = datetime.date(2027, 1, 8)
DATA_APLICACAO_PSICO = datetime.date(2027, 1, 17)
DATA_RESULTADO_PRELIMINAR_PSICO = datetime.date(2027, 2, 3)
DATA_ENTREVISTA_DEVOLUTIVA = datetime.date(2027, 2, 14)
DATA_RECURSO_INI_PSICO = datetime.date(2027, 2, 15)
DATA_RECURSO_FIM_PSICO = datetime.date(2027, 2, 16)
DATA_RESULTADO_DEFINITIVO_PSICO = datetime.date(2027, 2, 23)

CRONOGRAMA_PSICO = [
    {
        "Evento": "Edital de Convocação (Avaliação Psicológica + Toxicológico + Inv. Social)",
        "Data": "08/01/2027",
        "DataObj": DATA_CONVOCACAO_PSICO,
        "RefEdital": "Anexo III Retificado / Item 15.5",
        "Critico": False,
    },
    {
        "Evento": "APLICAÇÃO DA AVALIAÇÃO PSICOLÓGICA + ENTREGA DO EXAME TOXICOLÓGICO",
        "Data": "17/01/2027",
        "DataObj": DATA_APLICACAO_PSICO,
        "RefEdital": "Itens 15.1, 15.5.1 e 16.2",
        "Critico": True,
    },
    {
        "Evento": "Resultado Preliminar da Avaliação Psicológica (Lista de APTOS)",
        "Data": "03/02/2027",
        "DataObj": DATA_RESULTADO_PRELIMINAR_PSICO,
        "RefEdital": "Item 15.11",
        "Critico": False,
    },
    {
        "Evento": "Entrevista Devolutiva (Obrigatória antes do link de recurso)",
        "Data": "14/02/2027",
        "DataObj": DATA_ENTREVISTA_DEVOLUTIVA,
        "RefEdital": "Itens 15.12 a 15.14 (Res. CFP nº 08/2025)",
        "Critico": False,
    },
    {
        "Evento": "Período para Recurso Administrativo contra o Resultado Preliminar",
        "Data": "15/02 a 16/02/2027",
        "DataObj": DATA_RECURSO_INI_PSICO,
        "RefEdital": "Itens 15.14 e 20.1.8",
        "Critico": False,
    },
    {
        "Evento": "Resultado Definitivo da Avaliação Psicológica Pós-Recursos",
        "Data": "23/02/2027",
        "DataObj": DATA_RESULTADO_DEFINITIVO_PSICO,
        "RefEdital": "Anexo III Retificado",
        "Critico": True,
    },
]

CIDADES_APLICACAO_PSICO = ["Natal/RN", "Mossoró/RN", "Pau dos Ferros/RN", "Caicó/RN"]

# ==============================================================================
# 2. TABELA 15.1 DO EDITAL Nº 002/2026 — PERFIL PROFISSIOGRÁFICO OFICIAL (11 EIXOS)
# ==============================================================================
PERFIL_PROFISSIOGRAFICO_EDITAL = [
    {
        "id": "inteligencia_geral",
        "ordem": 1,
        "caracteristica": "INTELIGÊNCIA GERAL",
        "eixo": "Cognitivo",
        "descricao_edital": (
            "Capacidade de raciocínio lógico, compreensão, análise de situações, "
            "tomada de decisão e resolução de problemas compatíveis com a média populacional."
        ),
        "como_e_medida": "Testes não-verbais de matrizes progressivas, analogias visuais e séries lógicas.",
        "simulador_portal": "Matrizes Lógicas Não-Verbais (Séries A, B e C)",
        "nivel_esperado": "Médio a Médio-Superior (Percentil ≥ 30)",
    },
    {
        "id": "capacidade_atencional",
        "ordem": 2,
        "caracteristica": "CAPACIDADE ATENCIONAL",
        "eixo": "Cognitivo",
        "descricao_edital": (
            "Capacidade de manter foco sustentado em tarefas, selecionar estímulos relevantes, "
            "alternar e dividir a atenção entre diferentes demandas, mantendo precisão e rapidez "
            "de resposta mesmo em contextos de pressão, monotonia ou múltiplos estímulos ambientais."
        ),
        "como_e_medida": "Baterias cronometradas de cancelamento de símbolos (Atenção Concentrada, Alternada e Dividida).",
        "simulador_portal": "Simuladores Cronometrados AC, AA, AD e Diferenciação Rápida",
        "nivel_esperado": "Médio ou superior com baixa taxa de erros/omissões (Percentil ≥ 30)",
    },
    {
        "id": "memoria",
        "ordem": 9,
        "caracteristica": "MEMÓRIA",
        "eixo": "Cognitivo",
        "descricao_edital": (
            "Capacidade de retenção, evocação e utilização de informações relevantes "
            "para a atividade profissional."
        ),
        "como_e_medida": "Testes de memorização visual de curto prazo e reconhecimento após exposição cronometrada.",
        "simulador_portal": "Memória Visual Pictórica (1m+2m) & Memória Operacional Policial",
        "nivel_esperado": "Médio a Médio-Superior sem falsos reconhecimentos (Percentil ≥ 30)",
    },
    {
        "id": "controle_emocional",
        "ordem": 5,
        "caracteristica": "CONTROLE EMOCIONAL",
        "eixo": "Personalidade / Emocional",
        "descricao_edital": (
            "Capacidade de reconhecer, manejar e regular emoções diante de situações "
            "de tensão, risco e conflito."
        ),
        "como_e_medida": "Inventários fatoriais de personalidade (baixa instabilidade/neuroticismo) e regularidade no Palográfico.",
        "simulador_portal": "Inventário Situacional PPRN + Fiscal Palográfico (Índice NOR)",
        "nivel_esperado": "Elevado equilíbrio (Percentil 45 a 85 em estabilidade)",
    },
    {
        "id": "ansiedade_sob_controle",
        "ordem": 7,
        "caracteristica": "ANSIEDADE SOB CONTROLE",
        "eixo": "Personalidade / Emocional",
        "descricao_edital": (
            "Capacidade de manter desempenho adequado sob pressão, urgência e "
            "exposição a situações estressoras."
        ),
        "como_e_medida": "Escalas de ansiedade/vulnerabilidade em inventários e ausência de precipitação/tremor em testes expressivos.",
        "simulador_portal": "Inventário Situacional PPRN + Testes de Velocidade Sob Pressão",
        "nivel_esperado": "Ansiedade funcional controlada (sem bloqueio nem precipitação)",
    },
    {
        "id": "controle_impulsos",
        "ordem": 8,
        "caracteristica": "CONTROLE DE IMPULSOS",
        "eixo": "Personalidade / Emocional",
        "descricao_edital": (
            "Capacidade de inibir respostas precipitadas e agir com prudência, "
            "reflexão e responsabilidade."
        ),
        "como_e_medida": "Ponderação/prudência nos inventários, baixa taxa de erros (E) na atenção e controle rítmico no Palográfico.",
        "simulador_portal": "Inventário Situacional PPRN + Índice de Qualidade (Erros) na Atenção",
        "nivel_esperado": "Alto autocontrole e prudência operacional",
    },
    {
        "id": "agressividade_controlada",
        "ordem": 6,
        "caracteristica": "AGRESSIVIDADE CONTROLADA",
        "eixo": "Personalidade / Operacional",
        "descricao_edital": (
            "Capacidade de agir com energia, firmeza e assertividade, mantendo domínio "
            "da situação e utilizando a força de forma proporcional e quando necessário."
        ),
        "como_e_medida": "Inventários de personalidade/raiva e pressão/tamanho dos traços expressivos (nem explosivo, nem passivo/submisso).",
        "simulador_portal": "Inventário Situacional PPRN (Faixa Áurea: nem passivo, nem hostil)",
        "nivel_esperado": "Faixa intermediária equilibrada (evitar extremos alto e muito baixo!)",
    },
    {
        "id": "relacionamento_interpessoal",
        "ordem": 3,
        "caracteristica": "RELACIONAMENTO INTERPESSOAL",
        "eixo": "Personalidade / Social",
        "descricao_edital": (
            "Estabelecer interação social adequada, comunicação assertiva, "
            "cooperação e atuação em equipe."
        ),
        "como_e_medida": "Fatores de socialização, afiliação, empatia, comunicação e habilidades sociais.",
        "simulador_portal": "Inventário Situacional PPRN (Eixo Cooperação & Comunicação)",
        "nivel_esperado": "Adequado a Bom (cooperação sem dependência emocional excessiva)",
    },
    {
        "id": "adaptabilidade",
        "ordem": 4,
        "caracteristica": "ADAPTABILIDADE",
        "eixo": "Personalidade / Operacional",
        "descricao_edital": (
            "Capacidade de lidar com situações novas, mudanças de rotina, pressão "
            "situacional e variabilidade de contextos operacionais."
        ),
        "como_e_medida": "Flexibilidade cognitiva (Atenção Alternada) e escalas de abertura/mudança e acatamento institucional.",
        "simulador_portal": "Atenção Alternada + Inventário Situacional PPRN",
        "nivel_esperado": "Boa flexibilidade aliada a respeito a normas e hierarquia",
    },
    {
        "id": "iniciativa",
        "ordem": 10,
        "caracteristica": "INICIATIVA",
        "eixo": "Personalidade / Operacional",
        "descricao_edital": (
            "Capacidade de agir proativamente, antecipar demandas e adotar "
            "condutas resolutivas."
        ),
        "como_e_medida": "Escalas de realização, atividade, dinamismo, desempenho e produtividade expressiva.",
        "simulador_portal": "Inventário Situacional PPRN + Produtividade Palográfica",
        "nivel_esperado": "Médio-Superior (energia vital e proatividade disciplinada)",
    },
    {
        "id": "lideranca",
        "ordem": 11,
        "caracteristica": "LIDERANÇA",
        "eixo": "Personalidade / Social",
        "descricao_edital": (
            "Capacidade de coordenação de ações, influência positiva e condução "
            "de grupos quando necessário."
        ),
        "como_e_medida": "Escalas de assertividade, autoconfiança e ascendência funcional (sem autoritarismo abusivo).",
        "simulador_portal": "Inventário Situacional PPRN (Eixo Comando & Influência Positiva)",
        "nivel_esperado": "Moderado a Bom (liderança democrática/tática sem tirania)",
    },
]

# ==============================================================================
# 3. ITEM 15.10.1 DO EDITAL — OS 9 INDICADORES INCOMPATÍVEIS / ELIMINATÓRIOS
# ==============================================================================
INDICADORES_RESTRITIVOS_EDITAL = [
    ("I", "Dificuldade acentuada de controle emocional diante de situações de tensão, risco ou conflito."),
    ("II", "Impulsividade elevada e dificuldade de inibição comportamental."),
    ("III", "Agressividade muito exacerbada OU muito diminuída, indicando inadequação do controle."),
    ("IV", "Ansiedade elevada que comprometa o desempenho sob pressão."),
    ("V", "Dificuldade relevante de relacionamento interpessoal e trabalho em equipe."),
    ("VI", "Baixa tolerância à frustração."),
    ("VII", "Dificuldade de adaptação a normas e hierarquia."),
    ("VIII", "Prejuízos significativos de atenção, memória ou raciocínio compatíveis com as exigências do cargo."),
    ("IX", "Comportamentos que indiquem risco à segurança própria, de terceiros ou do patrimônio público."),
]

# ==============================================================================
# 4. BATERIAS DE SIMULADO (PADRÃO MAIS PROVÁVEL, EXPRESSA E INTENSIVA)
# ==============================================================================
BATERIAS_PRESETS = {
    "padrao_avalia": {
        "id": "padrao_avalia",
        "nome": "🏆 Bateria Oficial Provável PPRN (Padrão Instituto Avalia)",
        "badge": "RECOMENDADA • SIMULAÇÃO REAL DO DIA 17/01",
        "cor": "primary",
        "tempo_estimado": "~48 minutos cronometrados",
        "corte_percentil": 30,
        "descricao": (
            "Reproduz na ordem exata de fadiga a bateria coletiva mais provável para Polícia Penal "
            "de Nível Superior: começa pelos testes de Atenção sob tensão inicial (Concentrada e "
            "Alternada/Dividida), avança para Memória Visual de Curto Prazo, Matrizes de Raciocínio "
            "Não-Verbal, Ritmo Psicomotor (Palográfico 5×1 min) e fecha com o Inventário Completo "
            "de Perfil Profissiográfico e Escalas de Controle."
        ),
        "etapas": [
            {
                "ordem": 1,
                "tipo": "atencao",
                "subtipo": "concentrada",
                "titulo": "Exame 1 • Atenção Concentrada (Foco Sustentado)",
                "tempo_seg": 120,
                "qtd_itens": 400,
                "permitir_anulacao": True,
                "competencia_edital": "CAPACIDADE ATENCIONAL",
            },
            {
                "ordem": 2,
                "tipo": "atencao",
                "subtipo": "alternada",
                "titulo": "Exame 2 • Atenção Alternada (Mudança de Alvo por Linha)",
                "tempo_seg": 150,
                "qtd_itens": 400,
                "permitir_anulacao": True,
                "competencia_edital": "CAPACIDADE ATENCIONAL / ADAPTABILIDADE",
            },
            {
                "ordem": 3,
                "tipo": "atencao",
                "subtipo": "dividida",
                "titulo": "Exame 3 • Atenção Dividida (Busca Simultânea Multi-Alvo)",
                "tempo_seg": 240,
                "qtd_itens": 400,
                "permitir_anulacao": True,
                "competencia_edital": "CAPACIDADE ATENCIONAL",
            },
            {
                "ordem": 4,
                "tipo": "memoria",
                "subtipo": "pictorica",
                "titulo": "Exame 4 • Memória Visual Categorizada (1 min Exposição + 2 min Evocação)",
                "tempo_seg": 180,
                "tempo_memo_seg": 60,
                "tempo_evoc_seg": 120,
                "qtd_itens": 36,
                "competencia_edital": "MEMÓRIA",
            },
            {
                "ordem": 5,
                "tipo": "raciocinio",
                "subtipo": "matrizes",
                "titulo": "Exame 5 • Raciocínio Não-Verbal (Matrizes Progressivas — 18 Questões)",
                "tempo_seg": 900,
                "qtd_itens": 18,
                "competencia_edital": "INTELIGÊNCIA GERAL",
            },
            {
                "ordem": 6,
                "tipo": "palografico",
                "subtipo": "padrao_5min",
                "titulo": "Exame 6 • Expressivo / Ritmo Psicomotor (5 Tempos de 1 Minuto)",
                "tempo_seg": 300,
                "qtd_itens": 5,
                "competencia_edital": "CONTROLE EMOCIONAL / INICIATIVA / IMPULSOS",
            },
            {
                "ordem": 7,
                "tipo": "personalidade",
                "subtipo": "completo_66",
                "titulo": "Exame 7 • Inventário de Perfil Profissiográfico PPRN (66 Itens + Escalas V/DS)",
                "tempo_seg": 1200,
                "qtd_itens": 66,
                "competencia_edital": "TODOS OS 8 CONSTRUTOS DE PERSONALIDADE (TABELA 15.1)",
            },
        ],
    },
    "expressa_bolso": {
        "id": "expressa_bolso",
        "nome": "⚡ Bateria Expressa Diária (Treino Rápido de Bolso)",
        "badge": "TREINO DIÁRIO • ~18 MINUTOS",
        "cor": "success",
        "tempo_estimado": "~18 minutos cronometrados",
        "corte_percentil": 30,
        "descricao": (
            "Ideal para treinar todos os dias no computador ou celular sem perder o ritmo: "
            "cobre os 4 pilares eliminatórios do Edital (Atenção, Memória, Raciocínio Lógico "
            "e Perfil Comportamental Compacto)."
        ),
        "etapas": [
            {
                "ordem": 1,
                "tipo": "atencao",
                "subtipo": "concentrada",
                "titulo": "Exame 1 • Atenção Concentrada (2 min)",
                "tempo_seg": 120,
                "qtd_itens": 300,
                "permitir_anulacao": True,
                "competencia_edital": "CAPACIDADE ATENCIONAL",
            },
            {
                "ordem": 2,
                "tipo": "memoria",
                "subtipo": "operacional",
                "titulo": "Exame 2 • Memória Operacional de Plantão Penal (45s + 90s)",
                "tempo_seg": 135,
                "tempo_memo_seg": 45,
                "tempo_evoc_seg": 90,
                "qtd_itens": 10,
                "competencia_edital": "MEMÓRIA",
            },
            {
                "ordem": 3,
                "tipo": "raciocinio",
                "subtipo": "matrizes",
                "titulo": "Exame 3 • Matrizes Lógicas Não-Verbais (12 Questões • 8 min)",
                "tempo_seg": 480,
                "qtd_itens": 12,
                "competencia_edital": "INTELIGÊNCIA GERAL",
            },
            {
                "ordem": 4,
                "tipo": "personalidade",
                "subtipo": "compacto_36",
                "titulo": "Exame 4 • Inventário Compacto de Perfil PPRN (36 Itens • 8 min)",
                "tempo_seg": 480,
                "qtd_itens": 36,
                "competencia_edital": "PERFIL COMPORTAMENTAL (TABELA 15.1)",
            },
        ],
    },
    "hardcore_pressao": {
        "id": "hardcore_pressao",
        "nome": "🔥 Bateria Sob Pressão Extrema (Corte Alto & Tempo Reduzido)",
        "badge": "MODO ELITE • CORTE PERCENTIL 45",
        "cor": "danger",
        "tempo_estimado": "~45 minutos de alta intensidade",
        "corte_percentil": 45,
        "descricao": (
            "Treino de blindagem emocional: tempos 15% a 20% mais curtos que o padrão, "
            "marcação a caneta sem anulação de erros na atenção, 24 matrizes complexas e "
            "régua de aprovação elevada para o Percentil 45."
        ),
        "etapas": [
            {
                "ordem": 1,
                "tipo": "atencao",
                "subtipo": "concentrada",
                "titulo": "Exame 1 • Atenção Concentrada Hardcore (1m45s • Sem Anulação)",
                "tempo_seg": 105,
                "qtd_itens": 400,
                "permitir_anulacao": False,
                "competencia_edital": "CAPACIDADE ATENCIONAL / CONTROLE DE IMPULSOS",
            },
            {
                "ordem": 2,
                "tipo": "atencao",
                "subtipo": "dividida",
                "titulo": "Exame 2 • Atenção Dividida Sob Pressão (3m15s • Sem Anulação)",
                "tempo_seg": 195,
                "qtd_itens": 400,
                "permitir_anulacao": False,
                "competencia_edital": "CAPACIDADE ATENCIONAL / ANSIEDADE SOB CONTROLE",
            },
            {
                "ordem": 3,
                "tipo": "atencao",
                "subtipo": "diferenciacao",
                "titulo": "Exame 3 • Diferenciação Perceptual de Pares (= ou ≠ • 90s)",
                "tempo_seg": 90,
                "qtd_itens": 80,
                "permitir_anulacao": False,
                "competencia_edital": "CAPACIDADE ATENCIONAL",
            },
            {
                "ordem": 4,
                "tipo": "memoria",
                "subtipo": "pictorica",
                "titulo": "Exame 4 • Memória Visual Densa (48 Estímulos • 50s + 100s)",
                "tempo_seg": 150,
                "tempo_memo_seg": 50,
                "tempo_evoc_seg": 100,
                "qtd_itens": 48,
                "competencia_edital": "MEMÓRIA",
            },
            {
                "ordem": 5,
                "tipo": "raciocinio",
                "subtipo": "matrizes",
                "titulo": "Exame 5 • Matrizes Lógicas Completas (24 Questões • 16 min)",
                "tempo_seg": 960,
                "qtd_itens": 24,
                "competencia_edital": "INTELIGÊNCIA GERAL",
            },
            {
                "ordem": 6,
                "tipo": "personalidade",
                "subtipo": "completo_66",
                "titulo": "Exame 6 • Inventário Completo de Perfil PPRN (66 Itens • 15 min)",
                "tempo_seg": 900,
                "qtd_itens": 66,
                "competencia_edital": "PERFIL COMPORTAMENTAL COMPLETO",
            },
        ],
    },
}
