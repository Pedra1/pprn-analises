"""
Configurações Oficiais, Cronograma Retificado, Perfil Profissiográfico (Tabela 15.1),
Indicadores Incompatíveis (Item 15.10.1) e Baterias de Simulado para a Avaliação
Psicológica do Concurso Policial Penal RN (Edital nº 002/2026 — Instituto Avalia).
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
        "como_e_medida": "Matrizes não-verbais (G-36/G-38, Raven, WMT-2, R-1, BETA-III, MIG, TIG-NV), Dominós (D-70), Relógios e BPR-5.",
        "simulador_portal": "G-38, OG-36, Raven, WMT-2, R-1, TIG-NV, D-70, Relógios C, BPR-5 (RV/RA/RE), TRI e TSP-Julgamento",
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
        "como_e_medida": "Cancelamento cronometrado (BPA-2 AC/AD/AA, Rotas de Atenção C/D/A, AC Vetor e TAC/TDO).",
        "simulador_portal": "AC Vetor 21×21, BPA-2 (AC/AD/AA), Rotas Serpenteadas (C/D/A) e TAC/TDO",
        "nivel_esperado": "Médio ou superior com baixa taxa de erros e omissões (Percentil ≥ 30)",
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
        "como_e_medida": "Memória fisionômica de rostos/nomes e memória pictórica de curto prazo.",
        "simulador_portal": "MVR Memória de Faces, TSP Rostos e Nomes, TEPIC-M Pictórica e Plantão Penal",
        "nivel_esperado": "Médio a Médio-Superior controlando falsos reconhecimentos (Percentil ≥ 30)",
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
        "como_e_medida": "Estabilidade em inventários fatoriais e constância rítmica no Palográfico (NOR).",
        "simulador_portal": "Palográfico (NOR 0,9–8,5) + ICSPP-RN",
        "nivel_esperado": "Equilíbrio elevado",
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
        "como_e_medida": "Escalas de tensão/vulnerabilidade e manutenção de acurácia sob tempo curto.",
        "simulador_portal": "TSP-Julgamento (54 itens/5 min), BETA-III (5 min) e ICSPP-RN",
        "nivel_esperado": "Ansiedade funcional sem precipitação",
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
        "como_e_medida": "Escala ESAVI-B (Controle Cognitivo, Persistência, Planejamento e Audácia) e controle de erros.",
        "simulador_portal": "ESAVI-B (31 itens, 4 fatores) + TAC/TDO (máx. 4 erros)",
        "nivel_esperado": "Alto controle cognitivo e baixa temeridade",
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
        "como_e_medida": "Escalas de agressividade/raiva (EATA, STAXI-2, IFP-II) e pressão expressiva.",
        "simulador_portal": "EATA (40 itens, meta < P60 sem negação zero) + ICSPP-RN",
        "nivel_esperado": "Faixa intermediária equilibrada (evitar passividade e hostilidade)",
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
        "como_e_medida": "Fatores de socialização, cooperação e habilidades sociais.",
        "simulador_portal": "ICSPP-RN (Eixo Relacionamento Interpessoal)",
        "nivel_esperado": "Adequado a Bom",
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
        "como_e_medida": "Flexibilidade cognitiva (Rota A / BPA-AA) e respeito a normas e hierarquia.",
        "simulador_portal": "Rota A (Alternada por Gatilho) + EATA + ICSPP-RN",
        "nivel_esperado": "Boa flexibilidade aliada a disciplina institucional",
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
        "como_e_medida": "Produtividade no Palográfico e fatores de realização/dinamismo.",
        "simulador_portal": "Palográfico (Produtividade 450–780) + ICSPP-RN",
        "nivel_esperado": "Médio-Superior",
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
        "como_e_medida": "Assertividade, coordenação sob crise e influência positiva.",
        "simulador_portal": "ICSPP-RN (Eixo Liderança)",
        "nivel_esperado": "Moderado a Bom",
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
# 4. BATERIAS DE SIMULADO SEQUENCIAL
# ==============================================================================
BATERIAS_PRESETS = {
    "padrao_avalia": {
        "id": "padrao_avalia",
        "codigo": "BAT-01",
        "nome": "Bateria Padrão Mais Provável PPRN (Simulação Oficial 17/01)",
        "tag": "RECOMENDADA • PADRÃO DE SALA",
        "tempo_estimado": "~52 minutos",
        "corte_percentil": 30,
        "descricao": (
            "Reproduz a sequência clássica de aplicação coletiva para Polícia Penal: "
            "três provas cronometradas de Atenção (Concentrada, Alternada em Rota e Dividida), "
            "Memória de Faces (MVR), Inteligência Não-Verbal (G-38), Ritmo Palográfico (5×1 min) "
            "e Inventário Multiparamétrico da Tabela 15.1."
        ),
        "etapas": [
            {
                "ordem": 1,
                "tipo": "atencao",
                "subtipo": "concentrada",
                "titulo": "01 • BPA-2 Atenção Concentrada (2m00s)",
                "tempo_seg": 120,
                "qtd_itens": 400,
                "permitir_anulacao": True,
                "competencia_edital": "CAPACIDADE ATENCIONAL",
            },
            {
                "ordem": 2,
                "tipo": "atencao",
                "subtipo": "rota_a",
                "titulo": "02 • Rotas de Atenção — Rota A Alternada (2m30s)",
                "tempo_seg": 150,
                "qtd_itens": 240,
                "permitir_anulacao": True,
                "competencia_edital": "CAPACIDADE ATENCIONAL / ADAPTABILIDADE",
            },
            {
                "ordem": 3,
                "tipo": "atencao",
                "subtipo": "dividida",
                "titulo": "03 • BPA-2 Atenção Dividida (4m00s)",
                "tempo_seg": 240,
                "qtd_itens": 400,
                "permitir_anulacao": True,
                "competencia_edital": "CAPACIDADE ATENCIONAL",
            },
            {
                "ordem": 4,
                "tipo": "memoria",
                "subtipo": "mvr_faces",
                "titulo": "04 • MVR Memória de Faces (2m Estudo + 3m Reconhecimento)",
                "tempo_seg": 300,
                "tempo_memo_seg": 120,
                "tempo_evoc_seg": 180,
                "qtd_itens": 24,
                "competencia_edital": "MEMÓRIA",
            },
            {
                "ordem": 5,
                "tipo": "raciocinio",
                "subtipo": "g38",
                "titulo": "05 • G-38 Matrizes Não-Verbais (20 itens • 15 min)",
                "tempo_seg": 900,
                "qtd_itens": 20,
                "competencia_edital": "INTELIGÊNCIA GERAL",
            },
            {
                "ordem": 6,
                "tipo": "palografico",
                "subtipo": "padrao_5min",
                "titulo": "06 • Palográfico (5 Tempos de 1 Minuto)",
                "tempo_seg": 300,
                "qtd_itens": 5,
                "competencia_edital": "CONTROLE EMOCIONAL / INICIATIVA",
            },
            {
                "ordem": 7,
                "tipo": "personalidade",
                "subtipo": "completo_66",
                "titulo": "07 • Inventário Multiparamétrico PPRN (66 itens • 18 min)",
                "tempo_seg": 1080,
                "qtd_itens": 66,
                "competencia_edital": "PERFIL COMPORTAMENTAL (TABELA 15.1)",
            },
        ],
    },
    "classica_policial": {
        "id": "classica_policial",
        "codigo": "BAT-02",
        "nome": "Bateria Clássica Policial (Dominós, Cubos 3D, Rostos/Nomes e ESAVI)",
        "tag": "PARADIGMAS ESPECÍFICOS • 6 PROVAS",
        "tempo_estimado": "~52 minutos",
        "corte_percentil": 30,
        "descricao": (
            "Focada nos testes específicos de alta recorrência em carreiras policiais e periciais: "
            "Rota Concentrada, TSP-Julgamento (54 itens/5 min), TSP Rostos e Nomes, "
            "D-70 Dominós, BPR-5 Espacial (Cubos 3D) e Escala de Impulsividade ESAVI-B."
        ),
        "etapas": [
            {
                "ordem": 1,
                "tipo": "atencao",
                "subtipo": "rota_c",
                "titulo": "01 • Rotas de Atenção — Rota C (2m00s)",
                "tempo_seg": 120,
                "qtd_itens": 240,
                "permitir_anulacao": True,
                "competencia_edital": "CAPACIDADE ATENCIONAL",
            },
            {
                "ordem": 2,
                "tipo": "bpr_tsp",
                "subtipo": "tsp_julgamento",
                "titulo": "02 • TSP — Julgamento Rápido (54 questões • 5m00s)",
                "tempo_seg": 300,
                "qtd_itens": 54,
                "competencia_edital": "INTELIGÊNCIA GERAL / VELOCIDADE DECISÓRIA",
            },
            {
                "ordem": 3,
                "tipo": "memoria",
                "subtipo": "tsp_rostos",
                "titulo": "03 • TSP — Memória Fisionômica Rostos e Nomes (2m + 4m)",
                "tempo_seg": 360,
                "tempo_memo_seg": 120,
                "tempo_evoc_seg": 240,
                "qtd_itens": 24,
                "competencia_edital": "MEMÓRIA",
            },
            {
                "ordem": 4,
                "tipo": "raciocinio",
                "subtipo": "d70",
                "titulo": "04 • D-70 Teste dos Dominós (22 itens • 13 min)",
                "tempo_seg": 780,
                "qtd_itens": 22,
                "competencia_edital": "INTELIGÊNCIA GERAL",
            },
            {
                "ordem": 5,
                "tipo": "bpr_tsp",
                "subtipo": "bpr5_re",
                "titulo": "05 • BPR-5 RE — Cubos Espaciais 3D (15 itens • 13 min)",
                "tempo_seg": 780,
                "qtd_itens": 15,
                "competencia_edital": "INTELIGÊNCIA GERAL / RACIOCÍNIO ESPACIAL",
            },
            {
                "ordem": 6,
                "tipo": "personalidade",
                "subtipo": "esavi",
                "titulo": "06 • ESAVI-B — Avaliação de Impulsividade (31 itens • 12 min)",
                "tempo_seg": 720,
                "qtd_itens": 31,
                "competencia_edital": "CONTROLE DE IMPULSOS",
            },
        ],
    },
    "expressa_bolso": {
        "id": "expressa_bolso",
        "codigo": "BAT-03",
        "nome": "Bateria Expressa Diária (Manutenção de Ritmo — 4 Provas)",
        "tag": "TREINO CURTO • ~18 MINUTOS",
        "tempo_estimado": "~18 minutos",
        "corte_percentil": 30,
        "descricao": (
            "Sessão compacta cobrindo Atenção, Memória Pictórica, Matrizes Rápidas BETA-III "
            "(25 itens em 5 min) e Inventário Compacto de 36 itens."
        ),
        "etapas": [
            {
                "ordem": 1,
                "tipo": "atencao",
                "subtipo": "concentrada",
                "titulo": "01 • BPA-2 Atenção Concentrada (2m00s)",
                "tempo_seg": 120,
                "qtd_itens": 400,
                "permitir_anulacao": True,
                "competencia_edital": "CAPACIDADE ATENCIONAL",
            },
            {
                "ordem": 2,
                "tipo": "memoria",
                "subtipo": "pictorica",
                "titulo": "02 • TEPIC-M Memória Pictórica (1m + 2m)",
                "tempo_seg": 180,
                "tempo_memo_seg": 60,
                "tempo_evoc_seg": 120,
                "qtd_itens": 36,
                "competencia_edital": "MEMÓRIA",
            },
            {
                "ordem": 3,
                "tipo": "raciocinio",
                "subtipo": "beta3",
                "titulo": "03 • BETA-III Raciocínio Matricial Rápido (25 itens • 5m)",
                "tempo_seg": 300,
                "qtd_itens": 25,
                "competencia_edital": "INTELIGÊNCIA GERAL",
            },
            {
                "ordem": 4,
                "tipo": "personalidade",
                "subtipo": "compacto_36",
                "titulo": "04 • ICSPP-36 Inventário Compacto (36 itens • 8m)",
                "tempo_seg": 480,
                "qtd_itens": 36,
                "competencia_edital": "PERFIL COMPORTAMENTAL",
            },
        ],
    },
    "hardcore_pressao": {
        "id": "hardcore_pressao",
        "codigo": "BAT-04",
        "nome": "Bateria Sob Pressão (Corte P45, Caneta Estrita e Alta Abstração)",
        "tag": "MODO RIGOROSO • CORTE P45",
        "tempo_estimado": "~48 minutos",
        "corte_percentil": 45,
        "descricao": (
            "Marcação definitiva sem anulação nos testes de atenção, controle estrito de erros "
            "no TAC/TDO (máx. 4 erros), Relógios Forma C, Matrizes de Viena WMT-2 e escala EATA."
        ),
        "etapas": [
            {
                "ordem": 1,
                "tipo": "atencao",
                "subtipo": "ac_vetor",
                "titulo": "01 • AC Clássico Setas 21×21 (4m00s • Sem Anulação)",
                "tempo_seg": 240,
                "qtd_itens": 441,
                "permitir_anulacao": False,
                "competencia_edital": "CAPACIDADE ATENCIONAL",
            },
            {
                "ordem": 2,
                "tipo": "atencao",
                "subtipo": "rota_d",
                "titulo": "02 • Rotas de Atenção — Rota D Dividida (3m00s • Sem Anulação)",
                "tempo_seg": 180,
                "qtd_itens": 240,
                "permitir_anulacao": False,
                "competencia_edital": "CAPACIDADE ATENCIONAL",
            },
            {
                "ordem": 3,
                "tipo": "atencao",
                "subtipo": "diferenciacao",
                "titulo": "03 • TAC / TDO Diferenciação (90s • Máx. 4 Erros)",
                "tempo_seg": 90,
                "qtd_itens": 80,
                "permitir_anulacao": False,
                "competencia_edital": "CAPACIDADE ATENCIONAL / CONTROLE DE IMPULSOS",
            },
            {
                "ordem": 4,
                "tipo": "raciocinio",
                "subtipo": "relogios_c",
                "titulo": "04 • Relógios Forma C (20 itens • 11 min)",
                "tempo_seg": 660,
                "qtd_itens": 20,
                "competencia_edital": "INTELIGÊNCIA GERAL",
            },
            {
                "ordem": 5,
                "tipo": "raciocinio",
                "subtipo": "wmt2",
                "titulo": "05 • WMT-2 Matrizes de Viena (18 itens • 18 min)",
                "tempo_seg": 1080,
                "qtd_itens": 18,
                "competencia_edital": "INTELIGÊNCIA GERAL",
            },
            {
                "ordem": 6,
                "tipo": "personalidade",
                "subtipo": "eata",
                "titulo": "06 • EATA — Escala de Tendência à Agressividade (40 itens • 10m)",
                "tempo_seg": 600,
                "qtd_itens": 40,
                "competencia_edital": "AGRESSIVIDADE CONTROLADA",
            },
        ],
    },
}
