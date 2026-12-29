"""
Estação HTML5 / JS em Formato Planilha de Correção Automática (Excel-Style Workbook)
para Inventários de Personalidade, Autorregulação, Habilidades Sociais e Impulsividade (13 modalidades):

1.  BFP-17F   — Bateria Fatorial de Personalidade (102 itens, Escala 1..7, 5 Fatores e 17 Facetas, Critérios 1 e 2)
2.  IPHEXA    — Inventário de Personalidade HEXACO (85 itens, Escala 1..5, 6 Fatores e 17 Facetas)
3.  NEO-FFI-R — Inventário NEO Revisado Reduzido (60 itens, Escala 0..4 [DF..CF], 5 Domínios, 30 Facetas e Escore T)
4.  IFP-II    — Inventário Fatorial de Personalidade (52 itens, Escala 1..7, 13 Necessidades, Tabelas Masc./Fem.)
5.  EFN-R     — Escala Fatorial de Neuroticismo Revisada (50 itens, Escala 1..5, 6 Subescalas)
6.  CPS       — Escala de Personalidade de Comrey (50 itens, Escala 1..7, 8 Escalas + Validação V e Resposta R)
7.  IHS-2     — Inventário de Habilidades Sociais (38 itens, Escala 0..4 / A..E, 5 Fatores c/ itens invertidos)
8.  BDEFS     — Escala de Funções Executivas e Autorregulação (40 itens, Escala 1..4, 5 Fatores Executivos)
9.  ESAVI-B   — Escala de Avaliação de Impulsividade (31 itens, Escala 1..5, 4 Fatores c/ Notas 1..5)
10. EATA      — Escala de Tendência à Agressividade (40 itens, Escala 0..2, 3 Subescalas + Tabela Percentil 0..80)
11. BAI-AC    — Inventário de Controle Autonômico e Ansiedade (21 itens, Escala 0..3, corte policial <= 15 pts)
12. ICSPP-66  — Inventário Multiparamétrico Policial Penal Completo (66 itens, Tabela 15.1 PPRN + Validade/DS)
13. ICSPP-36  — Inventário Multiparamétrico Policial Penal Compacto (36 itens, Tabela 15.1 PPRN)

Nota Legal: Todos os itens textuais são formulações originais / base científica aberta (IPIP / HEXACO open constructs),
reproduzindo fielmente a mecânica psicométrica, digitação rápida em coluna estilo Excel e tabelas de crivo automático.
"""

import json
from src.utils_ui import render_html_embed

from src.psicotecnico.testes.atencao_html import render_barra_sincronizacao


SUBTIPOS_PERSONALIDADE = {
    "bfp": {
        "nome": "BFP — Bateria Fatorial de Personalidade (102 Itens • 17 Facetas • Planilha Critérios 1 e 2)",
        "sigla": "BFP-17F",
        "qtd_padrao": 102,
        "tempo_padrao": 2100,
        "descricao": (
            "Planilha completa estilo Excel (Abas PERGUNTAS + RESULTADO 1 e RESULTADO 2): 102 afirmações (escala 1 a 7) "
            "cobrindo os 5 Grandes Fatores e 17 Facetas (N1–N4, E1–E4, S1–S3, R1–R3, A1–A3), com regra composta de aprovação "
            "(ao menos 2 subescalas aptas por fator em ao menos 3 dos 5 fatores gerais)."
        ),
    },
    "iphexa": {
        "nome": "IPHEXA — Inventário de Personalidade HEXACO (85 Itens • 6 Fatores e 17 Facetas)",
        "sigla": "IPHEXA",
        "qtd_padrao": 85,
        "tempo_padrao": 1800,
        "descricao": (
            "Planilha automática HEXACO (escala 1 a 5): avalia Abertura, Amabilidade, Conscienciosidade, Emotividade, "
            "Extroversão e Honestidade-Humildade + 17 subfacetas (5 itens cada, diretos e invertidos 6-x), com conversão "
            "automática em Escore, Percentil, Classificação e parecer APTO/INAPTO."
        ),
    },
    "neopir": {
        "nome": "NEO-PI-R / NEO-FFI-R — Inventário Cinco Fatores (60 Itens • Escala DF a CF / 0 a 4)",
        "sigla": "NEO-FFIR",
        "qtd_padrao": 60,
        "tempo_padrao": 1500,
        "descricao": (
            "Planilha NEO Reduzido com controle de Aquiescência (C+CF), Negação (D+DF), Neutras (N) e Branco, "
            "calculando Escore Bruto, Escore T (20–80), Percentil e Perfil Policial nos 5 Domínios (N, E, O, A, C) e 30 Facetas."
        ),
    },
    "ifp2": {
        "nome": "IFP-II — Inventário Fatorial de Personalidade (52 Itens • 13 Necessidades • Masc./Fem.)",
        "sigla": "IFP-II",
        "qtd_padrao": 52,
        "tempo_padrao": 1500,
        "descricao": (
            "Planilha IFP-II em escala 1 a 7 cobrindo as 13 escalas de necessidades (Assistência, Intracepção, Afago, "
            "Deferência, Afiliação, Dominância, Desempenho, Exibição, Agressividade, Ordem, Persistência, Mudança e Autonomia) "
            "com alternância de tabela Masculina/Feminina e corte policial."
        ),
    },
    "efnr": {
        "nome": "EFN-R — Escala Fatorial de Neuroticismo Revisada (50 Itens • 6 Subescalas • 1 a 5)",
        "sigla": "EFN-R",
        "qtd_padrao": 50,
        "tempo_padrao": 1200,
        "descricao": (
            "Planilha EFN-R (escala 1 a 5) aferindo Depressão, Raiva, Vulnerabilidade, Embaraço/Constrangimento, "
            "Impulsividade e Ansiedade/Preocupação, exigindo equilíbrio normativo (entre P20 e P60 em ao menos 5 escalas)."
        ),
    },
    "cps": {
        "nome": "CPS — Escala de Personalidade de Comrey (50 Itens • 8 Escalas + Validação V/R • 1 a 7)",
        "sigla": "CPS",
        "qtd_padrao": 50,
        "tempo_padrao": 1500,
        "descricao": (
            "Planilha CPS em escala de frequência/concordância 1 a 7: avalia Confiança, Ordem, Conformidade Social, "
            "Atividade, Estabilidade/Enfrentamento, Expansão, Autoconfiança e Altruísmo, além da Escala de Validação (V)."
        ),
    },
    "ihs": {
        "nome": "IHS-2 — Inventário de Habilidades Sociais (38 Itens • Escala A–E / 0–4 • 5 Fatores)",
        "sigla": "IHS-2",
        "qtd_padrao": 38,
        "tempo_padrao": 1200,
        "descricao": (
            "Planilha IHS com entrada por letras (A a E) ou dígitos (0 a 4) e inversão automática nos itens negativos: "
            "F1 Enfrentamento c/ Risco, F2 Afeto Positivo, F3 Conversação/Desenvoltura, F4 Autoexposição e F5 Autocontrole."
        ),
    },
    "bdefs": {
        "nome": "BDEFS — Escala de Funções Executivas e Autorregulação (40 Itens • Escala 1 a 4)",
        "sigla": "BDEFS",
        "qtd_padrao": 40,
        "tempo_padrao": 1080,
        "descricao": (
            "Aplicado em concursos como PMERJ: avalia 5 domínios de autorregulação executiva (Gestão de Tempo, "
            "Organização/Solução de Problemas, Autocontrole/Inibição, Automotivação e Regulação da Emoção)."
        ),
    },
    "esavi": {
        "nome": "ESAVI-B — Escala de Avaliação de Impulsividade (31 Itens • Notas 1 a 5 por Fator)",
        "sigla": "ESAVI-B",
        "qtd_padrao": 31,
        "tempo_padrao": 900,
        "descricao": (
            "Planilha ESAVI-B nos moldes PF/CEBRASPE e VUNESP: converte a soma de F1, F2, F3 e F4 em Notas Normativas (1 a 5) "
            "e verifica aprovação nas faixas exatas (F1: 15–30, F2: 29–39, F3: 14–22, F4: 11–19; mínimo 3/4 aptos)."
        ),
    },
    "eata": {
        "nome": "EATA — Escala de Tendência à Agressividade (40 Itens • Escala 0 a 2 • Tabela Percentil)",
        "sigla": "EATA",
        "qtd_padrao": 40,
        "tempo_padrao": 900,
        "descricao": (
            "Planilha EATA com conversão direta na tabela normativa de 0 a 80 pontos (corte APTO <= 13 pts / < P62, "
            "com zona estratégica calibrada entre 6 e 11 pontos para evitar alerta de negação defensiva zero)."
        ),
    },
    "beck_bai": {
        "nome": "BAI-AC — Inventário de Controle Autonômico e Ansiedade (21 Indicadores • Escala 0 a 3)",
        "sigla": "BAI-21",
        "qtd_padrao": 21,
        "tempo_padrao": 600,
        "descricao": (
            "Planilha de 21 indicadores autonômicos e cognitivos de tensão/ansiedade pontuados de 0 (Absolutamente não) "
            "a 3 (Gravemente), cobrado em baterias policiais (meta policial <= 15 pontos / nível mínimo-leve)."
        ),
    },
    "completo_66": {
        "nome": "ICSPP-RN — Inventário Multiparamétrico Policial Penal (66 Itens • Tabela 15.1 PPRN)",
        "sigla": "ICSPP-66",
        "qtd_padrao": 66,
        "tempo_padrao": 1200,
        "descricao": (
            "66 afirmações cobrindo integralmente os 8 eixos de personalidade da Tabela 15.1 do Edital PPRN, "
            "acrescido de Escalas de Validade de Leitura (V) e Desejabilidade Social (DS)."
        ),
    },
    "compacto_36": {
        "nome": "ICSPP-RN — Inventário Policial Penal Compacto (36 Itens • Tabela 15.1 PPRN)",
        "sigla": "ICSPP-36",
        "qtd_padrao": 36,
        "tempo_padrao": 720,
        "descricao": (
            "Versão expressa de 36 itens essenciais mapeados na Tabela 15.1 do Edital PPRN com checagem de "
            "Desejabilidade Social e Validade."
        ),
    },
}


# ---------------------------------------------------------------------------
# MATRIZES DE ITENS ORIGINAIS (DOMÍNIO PÚBLICO / IPIP / HEXACO)
# ---------------------------------------------------------------------------

# 1. ESAVI-B (31 itens: [id, texto, fator, inv=0])
# F1 (12 itens), F2 (8 itens), F3 (5 itens), F4 (6 itens) = 31 itens
ITENS_ESAVI = [
    [1, "Tenho dificuldade de manter a atenção até o fim em leituras longas e técnicas.", "F1", 0],
    [2, "Analiso cuidadosamente os prós e contras antes de tomar uma decisão importante.", "F2", 0],
    [3, "Costumo organizar minhas metas financeiras e profissionais com anos de antecedência.", "F3", 0],
    [4, "Sinto atração por atividades de alto risco físico mesmo sem treinamento específico.", "F4", 0],
    [5, "Deixo tarefas repetitivas pela metade quando perco o entusiasmo inicial.", "F1", 0],
    [6, "Penso nas consequências futuras antes de emitir uma opinião em momento tenso.", "F2", 0],
    [7, "Distraio-me com facilidade quando há conversas paralelas ao meu redor.", "F1", 0],
    [8, "Prefiro planejar cada etapa de uma viagem ou projeto a decidir tudo na hora.", "F3", 0],
    [9, "Aceito desafios perigosos no calor do momento apenas pela adrenalina.", "F4", 0],
    [10, "Mesmo sob pressão, reviso detalhes técnicos antes de concluir um procedimento.", "F2", 0],
    [11, "Mudo de atividade várias vezes ao dia sem concluir o que havia começado.", "F1", 0],
    [12, "Avalio se minhas escolhas de hoje sustentam minha estabilidade daqui a cinco anos.", "F3", 0],
    [13, "Esqueço compromissos rotineiros quando não anoto imediatamente.", "F1", 0],
    [14, "Consigo frear uma resposta ríspida e escolher palavras técnicas adequadas.", "F2", 0],
    [15, "Gosto de testar meus limites assumindo riscos que a maioria das pessoas evita.", "F4", 0],
    [16, "Canso-me rapidamente de procedimentos que exigem conferência minuciosa.", "F1", 0],
    [17, "Verifico todas as informações disponíveis antes de formar um juízo definitivo.", "F2", 0],
    [18, "Reservo parte do meu tempo atual para preparar etapas futuras da carreira.", "F3", 0],
    [19, "Perco o fio do raciocínio quando preciso aguardar em ambientes monótonos.", "F1", 0],
    [20, "Em situações incertas, costumo agir primeiro e avaliar os riscos depois.", "F4", 0],
    [21, "Reflito com calma sobre alternativas possíveis diante de um problema inesperado.", "F2", 0],
    [22, "Procrastino obrigações burocráticas até o último prazo disponível.", "F1", 0],
    [23, "Tenho clareza sobre os passos necessários para alcançar meus objetivos de longo prazo.", "F3", 0],
    [24, "Assumo manobras ou atalhos arriscados quando estou com pressa.", "F4", 0],
    [25, "Tenho dificuldade de retomar a concentração após uma interrupção breve.", "F1", 0],
    [26, "Pondero o impacto institucional de cada atitude antes de executá-la.", "F2", 0],
    [27, "Abandono planos pessoais assim que surgem os primeiros obstáculos demorados.", "F1", 0],
    [28, "Exponho-me a situações fisicamente imprevisíveis sem receio das consequências.", "F4", 0],
    [29, "Mantenho o autocontrole cognitivo mesmo quando tentam apressar minha decisão.", "F2", 0],
    [30, "Erros por desatenção acontecem comigo quando realizo tarefas padronizadas.", "F1", 0],
    [31, "Cometo falhas simples por querer terminar uma tarefa rápido demais.", "F1", 0],
]

# 2. EATA (40 itens pontuados 0, 1 ou 2: [id, texto, subescala, inv=0])
ITENS_EATA = [
    [1, "Fico irritado quando alguém demora demais para entender uma explicação simples.", "IRR", 0],
    [2, "Quando sou contrariado injustamente, elevo o tom de voz para impor respeito.", "CON", 0],
    [3, "Considero algumas regras formais excessivas e prefiro resolvê-las do meu jeito.", "NOR", 0],
    [4, "Sinto impaciência intensa em filas ou esperas prolongadas.", "IRR", 0],
    [5, "Se alguém fala comigo de modo áspero, respondo na mesma moeda imediatamente.", "CON", 0],
    [6, "Tenho dificuldade em aceitar ordens de superiores com os quais não concordo.", "NOR", 0],
    [7, "Pequenos barulhos repetitivos ao meu redor me tiram do sério.", "IRR", 0],
    [8, "Em discussões de grupo, busco vencer o argumento custe o que custar.", "CON", 0],
    [9, "Já ignorei protocolos secundários quando achei que atrasavam o serviço.", "NOR", 0],
    [10, "Fico mal-humorado pelo resto do dia quando meus planos sofrem atraso.", "IRR", 0],
    [11, "Acredito que demonstrar dureza intimidadora evita que abusem da minha boa vontade.", "CON", 0],
    [12, "Questiono abertamente instruções hierárquicas na frente de colegas.", "NOR", 0],
    [13, "Sinto tensão muscular ou vontade de bater na mesa quando algo dá errado.", "IRR", 0],
    [14, "Tenho facilidade de entrar em atrito verbal com pessoas teimosas.", "CON", 0],
    [15, "Cumprir horários rígidos todos os dias me causa forte desconforto.", "NOR", 0],
    [16, "Perco a calma quando preciso repetir a mesma orientação várias vezes.", "IRR", 0],
    [17, "Guardo ressentimento de pessoas que já me prejudicaram no trabalho.", "CON", 0],
    [18, "Acho aceitável flexibilizar normas internas para ajudar um colega próximo.", "NOR", 0],
    [19, "Reajo com ironia ou sarcasmo quando escuto comentários sem sentido.", "CON", 0],
    [20, "Mudanças repentinas na rotina despertam irritação imediata em mim.", "IRR", 0],
    [21, "Prefiro intimidar um oponente logo no início a tentar negociar com calma.", "CON", 0],
    [22, "Sinto-me incomodado quando fiscalizam detalhadamente o meu trabalho.", "NOR", 0],
    [23, "Explodo verbalmente após acumular pequenas frustrações seguidas.", "IRR", 0],
    [24, "Costumo interromper de forma firme quem está falando devagar demais.", "IRR", 0],
    [25, "Quando percebo má-fé em alguém, faço questão de confrontar na hora.", "CON", 0],
    [26, "Considero a disciplina institucional rígida um obstáculo à iniciativa pessoal.", "NOR", 0],
    [27, "Fico impaciente com colegas que seguem cada detalhe do manual ao pé da letra.", "NOR", 0],
    [28, "Sinto raiva intensa no trânsito quando outro motorista comete uma imprudência.", "IRR", 0],
    [29, "Uso postura física intimidadora para encerrar discussões rapidamente.", "CON", 0],
    [30, "Tenho dificuldade de perdoar falhas operacionais de integrantes da equipe.", "IRR", 0],
    [31, "Discuto com facilidade quando tentam corrigir minha forma de trabalhar.", "NOR", 0],
    [32, "Em momentos de estresse, acabo descontando a tensão nas pessoas próximas.", "IRR", 0],
    [33, "Penso que quem cede em uma negociação demonstra fraqueza.", "CON", 0],
    [34, "Desrespeito limites burocráticos quando tenho certeza de estar com a razão.", "NOR", 0],
    [35, "Fico profundamente irritado quando interrompem meu descanso.", "IRR", 0],
    [36, "Sinto impulso de revidar imediatamente qualquer provocação verbal.", "CON", 0],
    [37, "Costumo criticar decisões da chefia nos bastidores da equipe.", "NOR", 0],
    [38, "Perco a tolerância rapidamente com pessoas indecisas.", "IRR", 0],
    [39, "Prefiro impor minha decisão a buscar consenso demorado no grupo.", "CON", 0],
    [40, "Sinto desconforto ao ter que prestar contas formais de cada etapa executada.", "NOR", 0],
]

# 3. ICSPP-RN (66 itens / 36 itens: [id, texto, eixo, inv, in_compact])
ITENS_ICSPP = [
    [1, "Consigo manter o tom de voz firme e equilibrado mesmo sob provocação deliberada.", "controle_emocional", 0, 1],
    [2, "Quando sou alvo de críticas injustas em ambiente tenso, perco a paciência com facilidade.", "controle_emocional", 1, 1],
    [3, "Após um imprevisto estressante, recupero rapidamente a clareza mental para prosseguir.", "controle_emocional", 0, 1],
    [4, "Discussões acaloradas costumam me deixar abalado pelo restante do dia.", "controle_emocional", 1, 1],
    [5, "Em conflitos entre terceiros, intervenho tecnicamente sem absorver a irritação das partes.", "controle_emocional", 0, 0],
    [6, "Mudanças bruscas no humor das pessoas ao redor afetam meu equilíbrio imediato.", "controle_emocional", 1, 0],
    [7, "Mesmo diante de hostilidade verbal, separo o papel institucional de ofensas pessoais.", "controle_emocional", 0, 0],
    [8, "Sob prazos curtos e cobrança intensa, mantenho a organização mental sem pânico.", "ansiedade_sob_controle", 0, 1],
    [9, "Em decisões urgentes, sinto uma tensão tão forte que dificulta meu raciocínio.", "ansiedade_sob_controle", 1, 1],
    [10, "Aguardo desdobramentos importantes mantendo foco nas tarefas imediatas do turno.", "ansiedade_sob_controle", 0, 1],
    [11, "Sofro por antecipação imaginando cenários negativos antes de avaliações ou missões.", "ansiedade_sob_controle", 1, 1],
    [12, "Em ambientes ruidosos com múltiplas demandas, preservo minha concentração.", "ansiedade_sob_controle", 0, 0],
    [13, "Pequenos imprevistos na rotina já me deixam inquieto e acelerado.", "ansiedade_sob_controle", 1, 0],
    [14, "Sob supervisão direta de superiores, executo procedimentos técnicos com naturalidade.", "ansiedade_sob_controle", 0, 0],
    [15, "Antes de reagir a uma situação confusa, avalio os riscos e as normas aplicáveis.", "controle_impulsos", 0, 1],
    [16, "Já agi por impulso no calor do momento arrependendo-me logo em seguida.", "controle_impulsos", 1, 1],
    [17, "Ao final de uma jornada longa, mantenho o mesmo rigor com protocolos de segurança.", "controle_impulsos", 0, 1],
    [18, "Costumo responder de forma precipitada antes de ouvir toda a comunicação.", "controle_impulsos", 1, 1],
    [19, "Prefiro seguir procedimentos verificados a improvisar atalhos arriscados.", "controle_impulsos", 0, 0],
    [20, "Quando algo falha repetidamente, sinto impulso de abandonar o protocolo padrão.", "controle_impulsos", 1, 0],
    [21, "Pondero as implicações legais antes de adotar qualquer medida restritiva.", "controle_impulsos", 0, 0],
    [22, "Para fazer cumprir uma norma legítima, posiciono-me com firmeza e respeito, sem hesitar.", "agressividade_controlada", 0, 1],
    [23, "Prefiro ceder a pedidos indevidos apenas para evitar desconforto ou confronto.", "agressividade_controlada", 1, 1],
    [24, "Consigo negar solicitações irregulares com autoridade serena, sem elevar a agressividade.", "agressividade_controlada", 0, 1],
    [25, "Tenho dificuldade em estabelecer limites claros quando alguém testa minha autoridade.", "agressividade_controlada", 1, 1],
    [26, "Em contenções necessárias, emprego exatamente a energia proporcional para cessar o risco.", "agressividade_controlada", 0, 0],
    [27, "Evito chamar a atenção de alguém que descumpriu regra por receio da reação.", "agressividade_controlada", 1, 0],
    [28, "Mantenho postura firme diante de pressão sem recorrer a intimidação pessoal.", "agressividade_controlada", 0, 0],
    [29, "Integro-me facilmente a equipes novas mantendo comunicação clara e respeitosa.", "relacionamento_interpessoal", 0, 1],
    [30, "Prefiro atuar sempre isolado por achar difícil lidar com colegas de perfis diferentes.", "relacionamento_interpessoal", 1, 1],
    [31, "Quando surge divergência técnica no plantão, busco alinhamento objetivo sem atrito pessoal.", "relacionamento_interpessoal", 0, 1],
    [32, "Tenho pouca paciência para colaborar com colegas mais lentos que eu.", "relacionamento_interpessoal", 1, 1],
    [33, "Transmito informações completas na passagem de turno para proteger a equipe seguinte.", "relacionamento_interpessoal", 0, 0],
    [34, "Guardo informações úteis apenas para mim em vez de compartilhar com o setor.", "relacionamento_interpessoal", 1, 0],
    [35, "Escuto atentamente o relato de colegas antes de emitir parecer operacional.", "relacionamento_interpessoal", 0, 0],
    [36, "Adapto-me com rapidez a novas escalas, postos ou atualizações de procedimento.", "adaptabilidade", 0, 1],
    [37, "Fico desorientado quando alteram a rotina prevista em cima da hora.", "adaptabilidade", 1, 1],
    [38, "Compreendo e respeito a cadeia hierárquica como pilar da segurança coletiva.", "adaptabilidade", 0, 1],
    [39, "Tenho forte resistência a cumprir diretrizes formais com as quais não simpatizo.", "adaptabilidade", 1, 1],
    [40, "Mantenho eficiência mesmo atuando em instalações físicas diferentes do habitual.", "adaptabilidade", 0, 0],
    [41, "Demoro muito tempo para aceitar novos métodos administrativos.", "adaptabilidade", 1, 0],
    [42, "Ajusto minha conduta rapidamente conforme o nível de risco do ambiente.", "adaptabilidade", 0, 0],
    [43, "Ao notar uma vulnerabilidade na rotina, adoto providências preventivas sem esperar cobrança.", "iniciativa", 0, 1],
    [44, "Só executo tarefas além do mínimo básico quando recebo ordem expressa.", "iniciativa", 1, 1],
    [45, "Busco soluções práticas imediatas diante de falhas materiais ou logísticas.", "iniciativa", 0, 1],
    [46, "Diante de problemas inéditos, paraliso aguardando que outra pessoa decida tudo.", "iniciativa", 1, 1],
    [47, "Antecipo materiais e conferências antes do início crítico do expediente.", "iniciativa", 0, 0],
    [48, "Evito assumir tarefas novas para não aumentar minha responsabilidade.", "iniciativa", 1, 0],
    [49, "Mantenho disposição produtiva constante durante todo o turno.", "iniciativa", 0, 0],
    [50, "Em situações críticas, consigo organizar as tarefas do grupo com clareza e calma.", "lideranca", 0, 1],
    [51, "Sinto-me incapaz de coordenar colegas mesmo quando sou o responsável designado.", "lideranca", 1, 1],
    [52, "Inspiro confiança na equipe pelo exemplo técnico e equilíbrio nas decisões.", "lideranca", 0, 1],
    [53, "Quando assumo comando, tendo a ser centralizador e ríspido com subordinados.", "lideranca", 1, 1],
    [54, "Delego funções com objetividade considerando a aptidão de cada integrante.", "lideranca", 0, 0],
    [55, "Fujo de funções de coordenação por receio de tomar decisões difíceis.", "lideranca", 1, 0],
    [56, "Mediação firme e justa é minha prioridade ao conduzir equipes sob pressão.", "lideranca", 0, 0],
    [57, "Jamais, em toda a minha vida, senti qualquer cansaço ou leve irritação.", "ds", 0, 1],
    [58, "Nunca cometi sequer um pequeno erro ou esquecimento desde a infância.", "ds", 0, 1],
    [59, "Gosto profundamente e na mesma medida de absolutamente todas as pessoas que conheci.", "ds", 0, 1],
    [60, "Nunca deixei para o dia seguinte uma tarefa doméstica simples.", "ds", 0, 1],
    [61, "Em nenhuma ocasião da vida tive qualquer dúvida antes de escolher algo.", "ds", 0, 0],
    [62, "Jamais fiquei levemente chateado com um atraso no trânsito.", "ds", 0, 0],
    [63, "Para confirmar leitura atenta deste protocolo, assinale a opção 2 neste item.", "val_2", 0, 1],
    [64, "Item de verificação técnica: marque exatamente a opção 4 nesta linha.", "val_4", 0, 1],
    [65, "Controle de atenção: selecione a opção 1 para prosseguir regularmente.", "val_1", 0, 0],
    [66, "Verificação final de leitura: assinale a opção 5 neste item.", "val_5", 0, 0],
]

# 4. BFP Completo — 102 itens ([id, texto, faceta, inv, fator])
ITENS_BFP = [
    [1, "Sinto-me facilmente abalado quando recebo observações críticas sobre o meu desempenho.", "N1", 0, "N"],
    [2, "Consigo me expressar com clareza e desenvoltura ao falar diante de um grupo.", "E1", 0, "E"],
    [3, "Procuro tratar todas as pessoas com cortesia e respeito, mesmo em dias corridos.", "S1", 0, "S"],
    [4, "Confio na minha capacidade técnica para resolver tarefas complexas com eficiência.", "R1", 0, "R"],
    [5, "Tenho curiosidade intelectual para aprender conceitos e métodos novos.", "A1", 0, "A"],
    [6, "Meu humor oscila com facilidade diante de pequenos contratempos cotidianos.", "N2", 0, "N"],
    [7, "Considero-me superior à maioria das pessoas com quem convivo no trabalho.", "E2", 0, "E"],
    [8, "Respeito leis, normas e acordos mesmo quando não há ninguém fiscalizando.", "S2", 0, "S"],
    [9, "Analiso cuidadosamente os riscos e consequências antes de tomar uma decisão.", "R2", 0, "R"],
    [10, "Acredito que tradições e regras antigas devem ser revistas sempre que perdem sentido prático.", "A2", 0, "A"],
    [11, "Costumo adiar obrigações demoradas por falta de disposição para iniciá-las.", "N3", 0, "N"],
    [12, "Mantenho ritmo ativo e produtivo durante jornadas intensas de trabalho.", "E3", 0, "E"],
    [13, "Acredito que a maioria das pessoas age com boa intenção quando há regras claras.", "S3", 0, "S"],
    [14, "Dedico esforço consistente até concluir integralmente tudo o que assumo.", "R3", 0, "R"],
    [15, "Gosto de experimentar rotinas, lugares e atividades diferentes do habitual.", "A3", 0, "A"],
    [16, "Frequentemente encaro o futuro com pessimismo e sensação de desânimo.", "N4", 0, "N"],
    [17, "Sinto-me à vontade interagindo e cooperando em equipes novas.", "E4", 0, "E"],
    [18, "Preciso da validação constante de terceiros para me sentir seguro nas minhas escolhas.", "N1", 0, "N"],
    [19, "Tenho facilidade para iniciar conversas objetivas com pessoas que acabei de conhecer.", "E1", 0, "E"],
    [20, "Preocupo-me genuinamente com o bem-estar dos colegas ao meu redor.", "S1", 0, "S"],
    [21, "Costumo organizar minhas prioridades de forma lógica para entregar resultados sólidos.", "R1", 0, "R"],
    [22, "Gosto de analisar problemas sob diferentes pontos de vista antes de concluir.", "A1", 0, "A"],
    [23, "Fico irritado ou tenso rapidamente quando os planos mudam de última hora.", "N2", 0, "N"],
    [24, "Gosto que todos reconheçam que minhas ideias são melhores que as do restante do grupo.", "E2", 0, "E"],
    [25, "Evito qualquer tipo de vantagem indevida ou atalho que prejudique outras pessoas.", "S2", 0, "S"],
    [26, "Penso duas vezes antes de falar ou agir em momentos de pressão emocional.", "R2", 0, "R"],
    [27, "Respeito diferentes estilos de vida e opiniões culturais sem preconceito.", "A2", 0, "A"],
    [28, "Sinto dificuldade em manter o engajamento quando uma tarefa exige esforço prolongado.", "N3", 0, "N"],
    [29, "Tenho disposição natural para assumir múltiplas demandas sem perder o fôlego.", "E3", 0, "E"],
    [30, "Consigo delegar e confiar no trabalho de colegas que demonstram compromisso.", "S3", 0, "S"],
    [31, "Busco manter padrão elevado de qualidade mesmo em tarefas rotineiras.", "R3", 0, "R"],
    [32, "Sinto-me estimulado por desafios inéditos que exigem aprender na prática.", "A3", 0, "A"],
    [33, "Às vezes sinto que meus esforços pessoais dificilmente trazem bons resultados.", "N4", 0, "N"],
    [34, "Aprecio participar de atividades coletivas e manter diálogo aberto com a equipe.", "E4", 0, "E"],
    [35, "Mantenho a autoconfiança estável mesmo quando alguém discorda duramente de mim.", "N1", 1, "N"],
    [36, "Sinto forte bloqueio e evito falar quando preciso me posicionar em reuniões.", "E1", 1, "E"],
    [37, "Costumo ser ríspido ou indiferente quando alguém me pede ajuda no dia a dia.", "S1", 1, "S"],
    [38, "Frequentemente duvido da minha capacidade de executar bem minhas atribuições.", "R1", 1, "R"],
    [39, "Evito estudar assuntos novos que fujam daquilo que já domino há anos.", "A1", 1, "A"],
    [40, "Permaneço calmo e emocionalmente equilibrado mesmo em situações de alto estresse.", "N2", 1, "N"],
    [41, "Acredito que devo tratar todos de igual para igual, sem me colocar acima de ninguém.", "E2", 1, "E"],
    [42, "Acho aceitável contornar pequenas regras se isso facilitar minha vida pessoal.", "S2", 1, "S"],
    [43, "Costumo agir por impulso no calor do momento e só avaliar as consequências depois.", "R2", 1, "R"],
    [44, "Prefiro que as normas sociais permaneçam exatamente iguais ao que sempre foram.", "A2", 1, "A"],
    [45, "Tenho energia e iniciativa pronta para começar minhas tarefas sem procrastinar.", "N3", 1, "N"],
    [46, "Prefiro um ritmo de trabalho lento e com o mínimo possível de atividades no dia.", "E3", 1, "E"],
    [47, "Desconfio quase sempre de segundas intenções por trás das atitudes das pessoas.", "S3", 1, "S"],
    [48, "Costumo deixar projetos pela metade assim que a empolgação inicial diminui.", "R3", 1, "R"],
    [49, "Sinto desconforto acentuado sempre que preciso sair da minha rotina fixa.", "A3", 1, "A"],
    [50, "Encaro minha trajetória e meus objetivos futuros com esperança e motivação.", "N4", 1, "N"],
    [51, "Prefiro trabalhar e conviver quase sempre isolado, evitando contato com grupos.", "E4", 1, "E"],
    [52, "Sofro de forma intensa quando imagino a possibilidade de cometer um erro simples.", "N1", 0, "N"],
    [53, "Consigo explicar orientações técnicas de modo direto e compreensível para qualquer pessoa.", "E1", 0, "E"],
    [54, "Escuto com paciência e empatia o relato de quem precisa ser atendido.", "S1", 0, "S"],
    [55, "Preparo-me com antecedência para dominar as ferramentas exigidas no meu trabalho.", "R1", 0, "R"],
    [56, "Interesso-me por leituras, debates e atualizações que ampliem minha visão de mundo.", "A1", 0, "A"],
    [57, "Reajo com explosões de impaciência quando algo sai fora do previsto.", "N2", 0, "N"],
    [58, "Sinto necessidade de exibir minhas conquistas para me destacar dos colegas.", "E2", 0, "E"],
    [59, "Cumpro integralmente a palavra empenhada e os compromissos de horário assumidos.", "S2", 0, "S"],
    [60, "Reviso detalhes e verifico informações antes de assinar ou concluir um procedimento.", "R2", 0, "R"],
    [61, "Considero saudável debater ideias diferentes das minhas com mente aberta.", "A2", 0, "A"],
    [62, "Deixo tarefas importantes acumularem até sentir pressão extrema de prazo.", "N3", 0, "N"],
    [63, "Sinto-me energizado quando estou em movimento resolvendo demandas práticas.", "E3", 0, "E"],
    [64, "Procuro julgar as pessoas pelos fatos concretos, sem presunção automática de má-fé.", "S3", 0, "S"],
    [65, "Mantenho disciplina constante mesmo quando o resultado exige meses de preparação.", "R3", 0, "R"],
    [66, "Adapto-me com facilidade a novos ambientes, escalas ou formas de trabalho.", "A3", 0, "A"],
    [67, "Sinto tristeza ou vazio frequente mesmo sem um motivo imediato aparente.", "N4", 0, "N"],
    [68, "Construo vínculos profissionais cordiais e colaborativos com facilidade.", "E4", 0, "E"],
    [69, "Fico inseguro e dependente de apoio alheio ao enfrentar decisões sob pressão.", "N1", 0, "N"],
    [70, "Comunico-me com firmeza e educação ao conduzir diálogos em situações tensas.", "E1", 0, "E"],
    [71, "Valorizo relações respeitosas e coopero prontamente quando a equipe precisa.", "S1", 0, "S"],
    [72, "Consigo aprender novos procedimentos operacionais com rapidez e precisão.", "R1", 0, "R"],
    [73, "Busco soluções criativas e inteligentes respeitando os limites das normas vigentes.", "A1", 0, "A"],
    [74, "Pequenas frustrações costumam estragar meu estado emocional pelo restante do dia.", "N2", 0, "N"],
    [75, "Acho difícil aceitar que outra pessoa tenha mais destaque ou reconhecimento do que eu.", "E2", 0, "E"],
    [76, "Sigo protocolos de segurança e ética profissional mesmo em situações adversas.", "S2", 0, "S"],
    [77, "Evito atitudes temerárias ou improvisos que coloquem em risco a equipe.", "R2", 0, "R"],
    [78, "Reconheço que mudanças sociais e institucionais podem trazer aperfeiçoamento.", "A2", 0, "A"],
    [79, "Desisto com facilidade quando um objetivo exige persistência silenciosa.", "N3", 0, "N"],
    [80, "Tomo iniciativa prática rapidamente diante de imprevistos operacionais.", "E3", 0, "E"],
    [81, "Acredito na cooperação honesta dentro de equipes bem coordenadas.", "S3", 0, "S"],
    [82, "Levo minhas metas profissionais a sério e cumpro cada etapa planejada.", "R3", 0, "R"],
    [83, "Gosto de conhecer novas tecnologias e ferramentas que modernizem a rotina.", "A3", 0, "A"],
    [84, "Tenho pensamentos recorrentes de incapacidade diante dos desafios da vida.", "N4", 0, "N"],
    [85, "Mantenho boa convivência com pessoas de perfis e idades variadas.", "E4", 0, "E"],
    [86, "Lido com cobranças rigorosas sem perder a segurança pessoal nem me sentir inferior.", "N1", 1, "N"],
    [87, "Tenho grande dificuldade para expressar em palavras o que penso em grupo.", "E1", 1, "E"],
    [88, "Perco a paciência facilmente e respondo de modo grosseiro a quem me procura.", "S1", 1, "S"],
    [89, "Sinto-me desorganizado e pouco preparado para lidar com responsabilidades técnicas.", "R1", 1, "R"],
    [90, "Considero perda de tempo refletir sobre teorias ou novas formas de trabalhar.", "A1", 1, "A"],
    [91, "Recupero rapidamente a serenidade após vivenciar um episódio estressante.", "N2", 1, "N"],
    [92, "Reconheço com humildade o mérito dos colegas sem buscar autopromoção.", "E2", 1, "E"],
    [93, "Já ignorei deliberadamente regras formais quando achei conveniente para mim.", "S2", 1, "S"],
    [94, "Tomo decisões precipitadas sem conferir antes os dados essenciais.", "R2", 1, "R"],
    [95, "Tenho forte resistência a aceitar qualquer atualização na forma como as coisas funcionam.", "A2", 1, "A"],
    [96, "Mantenho postura ativa e disciplinada para cumprir tarefas mesmo quando estou cansado.", "N3", 1, "N"],
    [97, "Canso-me rapidamente e evito atividades que exijam ritmo dinâmico.", "E3", 1, "E"],
    [98, "Acredito que praticamente ninguém merece confiança no ambiente profissional.", "S3", 1, "S"],
    [99, "Faço apenas o mínimo indispensável e abandono detalhes importantes no caminho.", "R3", 1, "R"],
    [100, "Evito qualquer novidade ou mudança, preferindo repetir sempre os mesmos hábitos.", "A3", 1, "A"],
    [101, "Sinto-me satisfeito com minha capacidade de superar dificuldades e seguir em frente.", "N4", 1, "N"],
    [102, "Evito conviver em equipe e me sinto desconfortável em ambientes coletivos.", "E4", 1, "E"],
]

# 5. IPHEXA — 85 itens (17 facetas × 5 itens intercalados em 5 rodadas = 85 itens, escala 1..5, inv -> 6-v)
# Facetas:
# Abertura (AB): CRI (Criatividade), CUR (Curiosidade), EXC (Excentricidade)
# Amabilidade (AM): PAC (Paciência), PER (Perdão), TER (Ternura)
# Conscienciosidade (CO): ORG (Organização), PRF (Perfeccionismo), PON (Ponderação)
# Emotividade (EM): ANS (Ansiedade), DEP (Dependência), SEN (Sensibilidade)
# Extroversão (EX): OUS (Ousadia Social), SOC (Sociabilidade), VIV (Vivacidade)
# Honestidade-Humildade (HH): MOD (Modéstia), SIN (Sinceridade)
ITENS_IPHEXA = [
    # Rodada 1 (1..17)
    [1, "Costumo propor ideias práticas e originais para resolver problemas do cotidiano.", "CRI", 0, "AB"],
    [2, "Mantenho a calma e a tolerância mesmo quando alguém comete erros lentos.", "PAC", 0, "AM"],
    [3, "Mantenho meu ambiente de trabalho, documentos e horários sempre bem estruturados.", "ORG", 0, "CO"],
    [4, "Perco a qualidade do sono preocupado com obrigações importantes do dia seguinte.", "ANS", 0, "EM"],
    [5, "Sinto timidez intensa quando preciso tomar a palavra diante de desconhecidos.", "OUS", 1, "EX"],
    [6, "Acompanho notícias, leituras técnicas e acontecimentos variados com interesse.", "CUR", 0, "AB"],
    [7, "Guardo mágoa duradoura de pessoas que agiram de modo injusto comigo.", "PER", 1, "AM"],
    [8, "Conferir minúcias e detalhes de qualidade faz parte natural do meu jeito de atuar.", "PRF", 0, "CO"],
    [9, "Preciso constantemente de apoio emocional de amigos para atravessar dias difíceis.", "DEP", 0, "EM"],
    [10, "Aprecio conversar e interagir de maneira cordial com colegas no ambiente coletivo.", "SOC", 0, "EX"],
    [11, "Considero-me uma pessoa mais importante e capaz do que a maioria ao meu redor.", "MOD", 1, "HH"],
    [12, "Prefiro exclusivamente métodos convencionais e rejeito abordagens incomuns.", "EXC", 1, "AB"],
    [13, "Sou muito rígido e implacável ao julgar pequenas falhas humanas dos outros.", "TER", 1, "AM"],
    [14, "Costumo decidir movido pelo impulso imediato sem parar para refletir.", "PON", 1, "CO"],
    [15, "Abalo-me emocionalmente com muita facilidade diante de cenas tristes.", "SEN", 0, "EM"],
    [16, "Encaro a rotina diária com bom ânimo, disposição e entusiasmo estável.", "VIV", 0, "EX"],
    [17, "Seria capaz de bajular alguém falsamente apenas para obter um favor pessoal.", "SIN", 1, "HH"],
    # Rodada 2 (18..34)
    [18, "Gosto de encontrar caminhos criativos para aperfeiçoar tarefas repetitivas.", "CRI", 0, "AB"],
    [19, "Demoro muito para perder a paciência, mesmo em ambientes tensos.", "PAC", 0, "AM"],
    [20, "Planejo a sequência das minhas tarefas antes de iniciar o expediente.", "ORG", 0, "CO"],
    [21, "Fico tenso e apreensivo aguardando resultados ou avaliações.", "ANS", 0, "EM"],
    [22, "Apresento meus argumentos com segurança natural em reuniões de grupo.", "OUS", 0, "EX"],
    [23, "Gosto de investigar como sistemas, leis e processos complexos funcionam.", "CUR", 0, "AB"],
    [24, "Tenho grande dificuldade em superar ofensas passadas, mesmo após retratação.", "PER", 1, "AM"],
    [25, "Busco exatidão técnica em cada relatório ou procedimento que entrego.", "PRF", 0, "CO"],
    [26, "Sinto-me desorientado quando preciso resolver problemas sérios sem ajuda imediata.", "DEP", 0, "EM"],
    [27, "Construo integração saudável rapidamente ao ingressar em uma nova equipe.", "SOC", 0, "EX"],
    [28, "Gosto de lembrar às pessoas que possuo qualidades acima da média.", "MOD", 1, "HH"],
    [29, "Evito qualquer ideia que pareça diferente do padrão tradicional.", "EXC", 1, "AB"],
    [30, "Demonstro empatia e respeito humano diante da fragilidade alheia.", "TER", 0, "AM"],
    [31, "Às vezes falo ou ajo no calor da situação sem medir o impacto futuro.", "PON", 1, "CO"],
    [32, "Choro ou fico profundamente comovido com facilidade em despedidas e filmes.", "SEN", 0, "EM"],
    [33, "Mantenho energia positiva e otimismo realista ao longo da semana.", "VIV", 0, "EX"],
    [34, "Fingiria concordar com algo errado se isso trouxesse benefício para mim.", "SIN", 1, "HH"],
    # Rodada 3 (35..51)
    [35, "Tenho facilidade para imaginar soluções inovadoras dentro das regras.", "CRI", 0, "AB"],
    [36, "Consigo dialogar com serenidade mesmo diante de pessoas lentas ou confusas.", "PAC", 0, "AM"],
    [37, "Deixo objetos e papéis espalhados sem seguir uma ordem definida.", "ORG", 1, "CO"],
    [38, "Pequenos imprevistos já disparam preocupação intensa em mim.", "ANS", 0, "EM"],
    [39, "Evito liderar conversas ou assumir posição visível perante grupos.", "OUS", 1, "EX"],
    [40, "Sinto prazer em aprender temas históricos, científicos ou jurídicos novos.", "CUR", 0, "AB"],
    [41, "Costumo ressentir por anos quem falhou comigo alguma vez.", "PER", 1, "AM"],
    [42, "Reviso meu trabalho até ter certeza de que não restaram falhas.", "PRF", 0, "CO"],
    [43, "Busco imediatamente o ombro de alguém sempre que enfrento contrariedades.", "DEP", 0, "EM"],
    [44, "Sinto-me confortável trabalhando em cooperação direta com outras pessoas.", "SOC", 0, "EX"],
    [45, "Acredito que mereço tratamento diferenciado e privilégios especiais.", "MOD", 1, "HH"],
    [46, "Aprecio perspectivas originais e maneiras criativas de enxergar o mundo.", "EXC", 0, "AB"],
    [47, "Preocupo-me sinceramente em não causar sofrimento desnecessário aos outros.", "TER", 0, "AM"],
    [48, "Tomo atitudes apressadas quando estou sob cobrança de tempo.", "PON", 1, "CO"],
    [49, "Mantenho estabilidade emocional firme sem me abalar por sentimentalismo excessivo.", "SEN", 1, "EM"],
    [50, "Sou visto pelos colegas como alguém ativo, bem-disposto e construtivo.", "VIV", 0, "EX"],
    [51, "Prefiro dizer sempre a verdade objetiva a manipular pessoas com meias-palavras.", "SIN", 0, "HH"],
    # Rodada 4 (52..68)
    [52, "Gosto de desenvolver projetos que exigem raciocínio inventivo.", "CRI", 0, "AB"],
    [53, "Irrito-me rapidamente e levanto a voz quando alguém me contradiz.", "PAC", 1, "AM"],
    [54, "Cumpro cronogramas com método e mantenho meus materiais prontos para uso.", "ORG", 0, "CO"],
    [55, "Sofro por antecipação pensando no que pode dar errado.", "ANS", 0, "EM"],
    [56, "Tenho desenvoltura para coordenar equipes ou conduzir instruções.", "OUS", 0, "EX"],
    [57, "Raramente tenho vontade de pesquisar assuntos fora da minha obrigação mínima.", "CUR", 1, "AB"],
    [58, "Recuso-me a dar segunda oportunidade a quem cometeu um equívoco.", "PER", 1, "AM"],
    [59, "Cuido da padronização e do acabamento técnico em tudo o que realizo.", "PRF", 0, "CO"],
    [60, "Tenho dificuldade de sustentar decisões difíceis por conta própria.", "DEP", 0, "EM"],
    [61, "Valorizo o convívio respeitoso e o espírito de equipe no plantão.", "SOC", 0, "EX"],
    [62, "Faço questão de mostrar superioridade intelectual em debates.", "MOD", 1, "HH"],
    [63, "Incomodo-me com pessoas que têm interesses culturais diferentes dos meus.", "EXC", 1, "AB"],
    [64, "Sou indiferente às dificuldades pessoais enfrentadas por quem está próximo.", "TER", 1, "AM"],
    [65, "Avalio cuidadosamente prós, contras e normas antes de agir.", "PON", 0, "CO"],
    [66, "Fico emocionalmente fragilizado quando presencio tensões interpessoais.", "SEN", 0, "EM"],
    [67, "Raramente sinto entusiasmo ou alegria nas minhas atividades.", "VIV", 1, "EX"],
    [68, "Usaria charme ou dissimulação para convencer alguém a ceder uma vantagem.", "SIN", 1, "HH"],
    # Rodada 5 (69..85)
    [69, "Tenho pouca imaginação e evito tarefas que peçam criação própria.", "CRI", 1, "AB"],
    [70, "Explodo de raiva quando enfrento atrasos ou burocracias.", "PAC", 1, "AM"],
    [71, "Tenho dificuldade para manter minha rotina minimamente organizada.", "ORG", 1, "CO"],
    [72, "Sinto nervosismo físico frequente diante de situações incertas.", "ANS", 0, "EM"],
    [73, "Prefiro ficar calado no canto mesmo quando preciso intervir.", "OUS", 1, "EX"],
    [74, "Busco ampliar continuamente meu repertório técnico e cultural.", "CUR", 0, "AB"],
    [75, "Prefiro retribuir na mesma moeda a perdoar e seguir em frente.", "PER", 1, "AM"],
    [76, "Presto atenção redobrada aos detalhes para evitar retrabalho.", "PRF", 0, "CO"],
    [77, "Dependo muito de encorajamento externo para manter minha firmeza.", "DEP", 0, "EM"],
    [78, "Evito ao máximo conversar com pessoas no ambiente profissional.", "SOC", 1, "EX"],
    [79, "Penso que sou especial e superior aos cidadãos comuns.", "MOD", 1, "HH"],
    [80, "Rejeito de imediato conceitos inovadores sem analisá-los.", "EXC", 1, "AB"],
    [81, "Acho que compaixão e sensibilidade humana são sinais de fraqueza.", "TER", 1, "AM"],
    [82, "Pondero com prudência todos os riscos antes de tomar decisões críticas.", "PON", 0, "CO"],
    [83, "Absorvo demais a carga emocional dos problemas alheios.", "SEN", 0, "EM"],
    [84, "Mantenho vitalidade e prontidão ativa durante jornadas exigentes.", "VIV", 0, "EX"],
    [85, "Jamais simulo amizade por interesse; ajo com transparência e retidão.", "SIN", 1, "HH"],
]
# Ajuste item 85: transparência/retidão é Sinceridade DIRETA (inv=0)!
ITENS_IPHEXA[-1] = [85, "Simularia amizade por puro interesse se precisasse obter algo em troca.", "SIN", 1, "HH"]

# 6. NEO-FFI-R / NEO-PI-R Reduzido — 60 itens (Escala 0..4: 0=DF, 1=D, 2=N, 3=C, 4=CF; 12 itens por Domínio, 2 por Faceta!)
ITENS_NEOPIR = [
    # Bloco 1 (Facetas 1: N1, E1, O1, A1, C1)
    [1, "Raramente fico apreensivo ou dominado por preocupações excessivas com o futuro.", "N1", 1, "N"],
    [2, "Trato a maioria das pessoas com cordialidade sincera e acolhimento respeitoso.", "E1", 0, "E"],
    [3, "Tenho facilidade para visualizar cenários e refletir de modo criativo.", "O1", 0, "O"],
    [4, "Costumo suspeitar que quase todo mundo age movido por má-fé.", "A1", 1, "A"],
    [5, "Sou reconhecido pela prudência técnica, preparo e bom senso nas minhas funções.", "C1", 0, "C"],
    # Bloco 2 (Facetas 2: N2, E2, O2, A2, C2)
    [6, "Irrito-me facilmente com o modo como as pessoas conduzem suas tarefas.", "N2", 0, "N"],
    [7, "Evito ambientes coletivos e prefiro permanecer sempre afastado de grupos.", "E2", 1, "E"],
    [8, "Valorizo manifestações culturais, arquitetura, música e equilíbrio estético.", "O2", 0, "O"],
    [9, "Ajo com franqueza e integridade, sem recorrer a artifícios ou manipulação.", "A2", 0, "A"],
    [10, "Prefiro deixar tudo improvisado a organizar minhas tarefas com antecedência.", "C2", 1, "C"],
    # Bloco 3 (Facetas 3: N3, E3, O3, A3, C3)
    [11, "Raramente me sinto abatido, desesperançoso ou sem propósito.", "N3", 1, "N"],
    [12, "Assumo a condução do grupo com firmeza e clareza quando necessário.", "E3", 0, "E"],
    [13, "Compreendo bem meus próprios estados emocionais e o impacto deles no ambiente.", "O3", 0, "O"],
    [14, "Disponho-me prontamente a cooperar quando um colega precisa de auxílio legítimo.", "A3", 0, "A"],
    [15, "Cumpro rigorosamente meus deveres éticos, legais e institucionais.", "C3", 0, "C"],
    # Bloco 4 (Facetas 4: N4, E4, O4, A4, C4)
    [16, "Em presença de autoridades ou grupos, sinto forte constrangimento e timidez.", "N4", 0, "N"],
    [17, "Mantenho ritmo dinâmico, produtivo e bem cadenciado no trabalho.", "E4", 0, "E"],
    [18, "Adapto-me bem a novos métodos e gosto de aprimorar rotinas.", "O4", 0, "O"],
    [19, "Prefiro resolver divergências pela cooperação técnica a entrar em confronto pessoal.", "A4", 0, "A"],
    [20, "Estabeleço metas claras e me empenho com afinco para superá-las.", "C4", 0, "C"],
    # Bloco 5 (Facetas 5: N5, E5, O5, A5, C5)
    [21, "Tenho dificuldade de controlar impulsos momentâneos quando estou frustrado.", "N5", 0, "N"],
    [22, "Aprecio ambientes dinâmicos e desafios operacionais bem estruturados.", "E5", 0, "E"],
    [23, "Gosto de analisar problemas complexos e debater conceitos técnicos.", "O5", 0, "O"],
    [24, "Gosto de me vangloriar das minhas conquistas para parecer superior.", "A5", 1, "A"],
    [25, "Organizo bem meu tempo para concluir obrigações dentro do prazo.", "C5", 0, "C"],
    # Bloco 6 (Facetas 6: N6, E6, O6, A6, C6)
    [26, "Em situações críticas, sinto-me desamparado e incapaz de decidir sozinho.", "N6", 0, "N"],
    [27, "Encaro o trabalho e a convivência diária com serenidade e bom humor.", "E6", 0, "E"],
    [28, "Analiso mudanças normativas com equilíbrio, sem dogmatismo cego.", "O6", 0, "O"],
    [29, "Considero importante tratar qualquer cidadão com dignidade humana.", "A6", 0, "A"],
    [30, "Pondero cuidadosamente todas as consequências antes de tomar uma decisão.", "C6", 0, "C"],
    # 2ª Rodada (31..60 — 2º item de cada uma das 30 facetas)
    [31, "Assusto-me ou fico ansioso com facilidade diante de imprevistos.", "N1", 0, "N"],
    [32, "Tenho dificuldade em manter diálogo amigável com colegas de setor.", "E1", 1, "E"],
    [33, "Prefiro focar apenas no concreto imediato e evito qualquer exercício imaginativo.", "O1", 1, "O"],
    [34, "Acredito que a maioria das pessoas honra compromissos quando há respeito mútuo.", "A1", 0, "A"],
    [35, "Sinto-me inseguro quanto à minha competência para resolver demandas difíceis.", "C1", 1, "C"],
    [36, "Sou conhecido como alguém equilibrado que não perde a cabeça à toa.", "N2", 1, "N"],
    [37, "Gosto de atuar integrado a equipes bem articuladas.", "E2", 0, "E"],
    [38, "Assuntos artísticos ou culturais me parecem inteiramente inúteis.", "O2", 1, "O"],
    [39, "Se necessário, recorreria a pequenas astúcias para levar vantagem.", "A2", 1, "A"],
    [40, "Mantenho meus equipamentos, registros e local de trabalho limpos e em ordem.", "C2", 0, "C"],
    [41, "Às vezes sinto tristeza persistente e falta de confiança em mim mesmo.", "N3", 0, "N"],
    [42, "Costumo me omitir mesmo quando esperam posicionamento firme de mim.", "E3", 1, "E"],
    [43, "Raramente presto atenção ao que estou sentindo em momentos importantes.", "O3", 1, "O"],
    [44, "Algumas pessoas me consideram egoísta e pouco colaborativo.", "A3", 1, "A"],
    [45, "Às vezes deixo de cumprir compromissos formais que assumi.", "C3", 1, "C"],
    [46, "Sinto-me seguro e natural ao atuar sob observação de superiores.", "N4", 1, "N"],
    [47, "Prefiro realizar tudo em ritmo lento e sem cobrança de produtividade.", "E4", 1, "E"],
    [48, "Fico preso a um único jeito de fazer as coisas mesmo quando há opção melhor.", "O4", 1, "O"],
    [49, "Costumo responder com sarcasmo ou hostilidade quando discordam de mim.", "A4", 1, "A"],
    [50, "Contento-me com o mínimo básico sem buscar aperfeiçoamento profissional.", "C4", 1, "C"],
    [51, "Consigo resistir a tentações e manter autocontrole mesmo sob pressão.", "N5", 1, "N"],
    [52, "Fujo de qualquer atividade que exija prontidão rápida.", "E5", 1, "E"],
    [53, "Perco o interesse rapidamente diante de leituras analíticas ou abstratas.", "O5", 1, "O"],
    [54, "Mantenho postura modesta e reconheço o valor do trabalho coletivo.", "A5", 0, "A"],
    [55, "Desperdiço bastante tempo antes de conseguir focar de verdade no serviço.", "C5", 1, "C"],
    [56, "Mantenho lucidez e capacidade de resposta mesmo sob forte estresse operacional.", "N6", 1, "N"],
    [57, "Dificilmente encontro motivos para entusiasmo no meu dia a dia.", "E6", 1, "E"],
    [58, "Sou intolerante com qualquer visão diferente dos meus hábitos pessoais.", "O6", 1, "O"],
    [59, "Pouco me importa a dificuldade alheia desde que meu lado esteja resolvido.", "A6", 1, "A"],
    [60, "Ajo sem planejar e frequentemente preciso corrigir decisões precipitadas.", "C6", 1, "C"],
]

# 7. IFP-II — 52 itens (13 escalas × 4 itens = 52 itens em escala 1..7)
ITENS_IFP2 = [
    [1, "Procuro auxiliar colegas e cidadãos em dificuldade sempre que está ao meu alcance.", "ASSIST", 0],
    [2, "Respeito rigorosamente a cadeia hierárquica e instruções legítimas de superiores.", "DEFER", 0],
    [3, "Valorizo o espírito de corpo e o trabalho integrado em equipe.", "AFIL", 0],
    [4, "Esforço-me para superar metas técnicas com excelência e responsabilidade.", "DESEMP", 0],
    [5, "Mantenho-me firme em tarefas longas até concluí-las integralmente.", "PERSIST", 0],
    [6, "Mantenho meus equipamentos, registros e horários sistematicamente organizados.", "ORDEM", 0],
    [7, "Observo atentamente o comportamento humano para compreender contextos e motivos.", "INTRAC", 0],
    [8, "Adapto-me com facilidade a alterações de escala, local ou procedimento.", "MUDANC", 0],
    [9, "Assumo a coordenação de uma equipe com serenidade quando a situação exige.", "DOMIN", 0],
    [10, "Resolvo atribuições sob minha alçada com iniciativa própria, respeitando as normas.", "AUTON", 0],
    [11, "Sinto forte impulso de revidar de forma ríspida quando sou contrariado.", "AGRESS", 0],
    [12, "Preciso constantemente de apoio emocional e proteção alheia para decidir.", "AFAGO", 0],
    [13, "Gosto de chamar atenção sobre mim e ser o centro dos olhares em qualquer grupo.", "EXIB", 0],
    [14, "Trato com solidariedade e atenção técnica quem precisa de orientação.", "ASSIST", 0],
    [15, "Sigo fielmente as diretrizes institucionais mesmo quando exigem maior dedicação.", "DEFER", 0],
    [16, "Mantenho vínculos cordiais e leais com meus companheiros de trabalho.", "AFIL", 0],
    [17, "Encaro desafios profissionais exigentes buscando entregar desempenho superior.", "DESEMP", 0],
    [18, "Não abandono um problema complexo diante dos primeiros obstáculos.", "PERSIST", 0],
    [19, "Gosto de trabalhar com planejamento prévio, método e etapas claras.", "ORDEM", 0],
    [20, "Reflito sobre os sentimentos e intenções das pessoas antes de emitir juízo.", "INTRAC", 0],
    [21, "Aprecio aprender novas rotinas operacionais sem rigidez excessiva.", "MUDANC", 0],
    [22, "Consigo orientar decisões coletivas por meio de argumentos técnicos firmes.", "DOMIN", 0],
    [23, "Tenho independência de julgamento sem precisar seguir cegamente a opinião de colegas.", "AUTON", 0],
    [24, "Costumo discutir em tom áspero para impor meu ponto de vista a qualquer custo.", "AGRESS", 0],
    [25, "Sinto-me desamparado quando preciso enfrentar pressões sem consolo imediato.", "AFAGO", 0],
    [26, "Faço questão de relatar minhas façanhas para receber elogios constantes.", "EXIB", 0],
    [27, "Sinto satisfação genuína em contribuir para a segurança e o bem-estar coletivo.", "ASSIST", 0],
    [28, "Aceito correções técnicas de chefias com maturidade e espírito disciplinado.", "DEFER", 0],
    [29, "Prefiro construir ambiente cooperativo na unidade a atuar isoladamente.", "AFIL", 0],
    [30, "Dedico-me a dominar profundamente as competências exigidas pelo cargo.", "DESEMP", 0],
    [31, "Sustento a concentração e o ritmo por horas seguidas até encerrar a missão.", "PERSIST", 0],
    [32, "Conferir checklists e manter o posto limpo e ordenado é natural para mim.", "ORDEM", 0],
    [33, "Analiso com ponderação o perfil psicológico das situações antes de intervir.", "INTRAC", 0],
    [34, "Lido com naturalidade quando sou designado para novas frentes de serviço.", "MUDANC", 0],
    [35, "Posso coordenar tarefas sob pressão caso seja designado responsável.", "DOMIN", 0],
    [36, "Assumo responsabilidade objetiva pelas escolhas técnicas que realizo.", "AUTON", 0],
    [37, "Guardo rancor e vontade de confrontar duramente quem discorda de mim.", "AGRESS", 0],
    [38, "Busco atenção e simpatia frequentes dos outros diante de pequenos problemas.", "AFAGO", 0],
    [39, "Fico incomodado quando não sou o destaque principal em uma reunião.", "EXIB", 0],
    [40, "Ofereço apoio prático imediato quando percebo um colega sobrecarregado.", "ASSIST", 0],
    [41, "Reconheço a importância de normas formais e autoridades constituídas.", "DEFER", 0],
    [42, "Cultivo relações de respeito e confiança mútua nas equipes que integro.", "AFIL", 0],
    [43, "Busco aprimorar continuamente meus resultados técnicos com seriedade.", "DESEMP", 0],
    [44, "Cumpro integralmente etapas longas e árduas sem desistir no meio do caminho.", "PERSIST", 0],
    [45, "Organizo documentos, prazos e materiais com precisão sistemática.", "ORDEM", 0],
    [46, "Procuro entender as causas profundas do comportamento das pessoas.", "INTRAC", 0],
    [47, "Interesso-me por conhecer métodos modernos que melhorem a atividade.", "MUDANC", 0],
    [48, "Gosto de impor minha vontade sobre os demais para controlar tudo sozinho.", "DOMIN", 0],
    [49, "Prefiro agir totalmente à minha maneira, mesmo contrariando padrões comuns.", "AUTON", 0],
    [50, "Quando me sinto contrariado, tenho vontade de responder com hostilidade.", "AGRESS", 0],
    [51, "Gosto que as pessoas cuidem de mim e me protejam de cobranças.", "AFAGO", 0],
    [52, "Gosto de usar frases de efeito para impressionar plateias a meu respeito.", "EXIB", 0],
]

# 8. EFN-R — 50 itens (Escala 1..5, 6 Subescalas conforme EFN-R PD .xlsx)
# DEP (Depressão: 10), RAI (Raiva: 10), VUL (Vulnerabilidade: 8), EMB (Embaraço: 7), IMP (Impulsividade: 7), ANS (Ansiedade: 8) = 50
ITENS_EFNR = [
    [1, "Fico apreensivo pensando em problemas que podem surgir no futuro.", "ANS", 0],
    [2, "Irrito-me com rapidez diante de contrariedades pequenas.", "RAI", 0],
    [3, "Sinto dificuldade de reagir tecnicamente diante de situações difíceis.", "VUL", 0],
    [4, "Percebo que às vezes tomo atitudes precipitadas sem refletir o bastante.", "IMP", 0],
    [5, "Meu rendimento cai acentuadamente quando atuo sob cobrança intensa.", "VUL", 0],
    [6, "Pessoas próximas comentam que perco a paciência facilmente.", "RAI", 0],
    [7, "Sinto abatimento e tristeza persistente na maior parte dos dias.", "DEP", 0],
    [8, "Dependo de orientação constante de terceiros para atravessar imprevistos.", "VUL", 0],
    [9, "Tenho dificuldade de frear vontades momentâneas mesmo sabendo do prejuízo.", "IMP", 0],
    [10, "Quase todo dia algo banal desperta forte irritação em mim.", "RAI", 0],
    [11, "Exagero na preocupação mesmo quando o contratempo é simples.", "VUL", 0],
    [12, "Em momentos de tensão, sinto dificuldade de conter meus impulsos.", "IMP", 0],
    [13, "Quando um superior chama para conversar, imagino logo o pior cenário.", "ANS", 0],
    [14, "Em certas ocasiões, deixo a raiva dominar minhas palavras.", "RAI", 0],
    [15, "Hesito excessivamente e não consigo decidir sem pedir aval alheio.", "VUL", 0],
    [16, "Sinto falta total de perspectiva e motivação em relação à minha vida.", "DEP", 0],
    [17, "Controlar meu temperamento explosivo exige esforço enorme.", "RAI", 0],
    [18, "Sinto vazio e desânimo profundo ao iniciar minhas semanas.", "DEP", 0],
    [19, "Fico muito desconfortável e inibido quando sou observado trabalhando.", "EMB", 0],
    [20, "Preocupo-me repetidamente com detalhes que já foram resolvidos.", "ANS", 0],
    [21, "Pequenos tropeços sociais me deixam envergonhado por horas.", "EMB", 0],
    [22, "Costumo interromper ou agir por reflexo antes de analisar os dados.", "IMP", 0],
    [23, "Sinto que perdi o entusiasmo pelas metas que antes valorizava.", "DEP", 0],
    [24, "Fico furioso quando o trânsito ou o atendimento está lento.", "RAI", 0],
    [25, "Coro ou travo de vergonha ao falar perante pessoas desconhecidas.", "EMB", 0],
    [26, "Sinto ansiedade física antecipada antes de compromissos rotineiros.", "ANS", 0],
    [27, "Tenho impressão frequente de que não darei conta das demandas.", "VUL", 0],
    [28, "Encaro meu futuro profissional com pessimismo recorrente.", "DEP", 0],
    [29, "Quando contrariado, sinto vontade imediata de discutir.", "RAI", 0],
    [30, "Fico inquieto esperando notícias mesmo sem indício de problema.", "ANS", 0],
    [31, "Evito ambientes formais por receio de parecer deslocado.", "EMB", 0],
    [32, "Já assumi gastos ou decisões repentinas de que me arrependi logo depois.", "IMP", 0],
    [33, "Preocupo-me demais com o julgamento alheio sobre minha aparência ou fala.", "EMB", 0],
    [34, "Custo a retomar o equilíbrio emocional após uma notícia ruim.", "VUL", 0],
    [35, "Sinto cansaço emocional e falta de esperança no cotidiano.", "DEP", 0],
    [36, "Reajo com rispidez quando alguém comete um equívoco perto de mim.", "RAI", 0],
    [37, "Pensamentos de preocupação rodam na minha mente na hora de dormir.", "ANS", 0],
    [38, "Fico sem graça e retraído quando recebo atenção direta em público.", "EMB", 0],
    [39, "Mudo de ideia bruscamente no calor da emoção.", "IMP", 0],
    [40, "Sinto-me inferior e pouco valioso comparado às demais pessoas.", "DEP", 0],
    [41, "Qualquer atraso pequeno já altera meu tom de voz.", "RAI", 0],
    [42, "Sinto-me frágil diante de crises inesperadas no trabalho.", "VUL", 0],
    [43, "Permaneço tenso aguardando que algo dê errado a qualquer instante.", "ANS", 0],
    [44, "Sinto-me culpado e abatido mesmo por falhas irrelevantes.", "DEP", 0],
    [45, "Evito perguntar dúvidas em público por medo de passar constrangimento.", "EMB", 0],
    [46, "Respondo no impulso antes que o interlocutor conclua a frase.", "IMP", 0],
    [47, "Guardo irritação prolongada após discussões cotidianas.", "RAI", 0],
    [48, "Acho difícil enxergar saída positiva para dificuldades pessoais.", "DEP", 0],
    [49, "Sinto aperto ou nervosismo frequente sem causa definida.", "ANS", 0],
    [50, "Tenho sensação recorrente de desamparo e tristeza silenciosa.", "DEP", 0],
]

# 9. CPS — Escala de Personalidade de Comrey (50 itens em escala 1..7: 8 escalas × 5 + V:5 + R:5 = 50)
# Escalas: CONF (Confiança), ORD (Ordem), CONFM (Conformidade), ATIV (Atividade),
#          ENFR (Estabilidade/Enfrentamento), EXP (Expansão/Extroversão), AUTOC (Autoconfiança/Assertividade),
#          ALTR (Altruísmo/Empatia), VAL (Validação V)
ITENS_CPS = [
    [1, "A maioria das pessoas cumpre honestamente seus deveres quando há regras claras.", "CONF", 0],
    [2, "Viveria tranquilamente em um ambiente sujo e completamente desorganizado.", "ORD", 1],
    [3, "Respeito as leis e instituições como base indispensável da convivência civilizada.", "CONFM", 0],
    [4, "Gosto de manter ritmo produtivo e dedicar energia real ao meu trabalho.", "ATIV", 0],
    [5, "Neste exato momento estou lendo e respondendo a este formulário em português.", "VAL", 0],  # Esperado 7
    [6, "Sinto-me seguro e capaz ao enfrentar desafios técnicos da minha área.", "AUTOC", 0],
    [7, "Tenho facilidade para iniciar diálogos objetivos e cordiais com qualquer pessoa.", "EXP", 0],
    [8, "Entro em desespero paralisante diante de qualquer situação de emergência.", "ENFR", 1],
    [9, "Sinto satisfação em cooperar e proteger pessoas que precisam de amparo legítimo.", "ALTR", 0],
    [10, "Acredito que quase todas as pessoas tentam enganar os outros o tempo inteiro.", "CONF", 1],
    [11, "Organizo meus pertences, prazos e documentos de forma metódica.", "ORD", 0],
    [12, "Penso que cada indivíduo deveria ignorar as leis com as quais não simpatiza.", "CONFM", 1],
    [13, "Evito qualquer tarefa que exija esforço contínuo ou dedicação intensa.", "ATIV", 1],
    [14, "Já viajei pessoalmente caminhando a pé pela superfície do planeta Saturno.", "VAL", 1],  # Esperado 1
    [15, "Considero-me muito inferior e menos capaz do que as pessoas que conheço.", "AUTOC", 1],
    [16, "Prefiro me isolar completamente e evitar falar em ambientes sociais.", "EXP", 1],
    [17, "Mantenho equilíbrio emocional e lucidez mesmo sob pressão intensa.", "ENFR", 0],
    [18, "Sou indiferente ao bem-estar da equipe; preocupo-me apenas comigo.", "ALTR", 1],
    [19, "Confio na boa-fé inicial dos colegas até que fatos mostrem o contrário.", "CONF", 0],
    [20, "Conferir padrões de limpeza, pontualidade e método faz parte da minha rotina.", "ORD", 0],
    [21, "Cumpro regulamentos formais mesmo quando ninguém está supervisionando.", "CONFM", 0],
    [22, "Sinto disposição física e mental para cumprir turnos exigentes.", "ATIV", 0],
    [23, "Respiro oxigênio diariamente para manter meu organismo funcionando.", "VAL", 0],  # Esperado 7
    [24, "Tomo decisões firmes sob pressão sem depender de aprovação emocional alheia.", "AUTOC", 0],
    [25, "Comunico-me com naturalidade e presença positiva em trabalhos coletivos.", "EXP", 0],
    [26, "Meu humor desmorona facilmente diante de contratempos rotineiros.", "ENFR", 1],
    [27, "Dedico atenção sincera para orientar quem procura atendimento no setor.", "ALTR", 0],
    [28, "Vejo segundas intenções maliciosas em qualquer gesto de gentileza.", "CONF", 1],
    [29, "Deixo compromissos e papéis importantes acumularem sem controle.", "ORD", 1],
    [30, "Reconheço a disciplina hierárquica como essencial na segurança pública.", "CONFM", 0],
    [31, "Procuro fazer apenas o mínimo esforço possível para não me cansar.", "ATIV", 1],
    [32, "Nasci há mais de quatrocentos anos no século dezessete.", "VAL", 1],  # Esperado 1
    [33, "Lido com situações difíceis mantendo postura firme e autoconfiante.", "AUTOC", 0],
    [34, "Sinto forte retraimento quando preciso interagir com novos integrantes.", "EXP", 1],
    [35, "Recupero rapidamente a serenidade após vivenciar um episódio tenso.", "ENFR", 0],
    [36, "Acho perda de tempo ajudar colegas a resolver dificuldades operacionais.", "ALTR", 1],
    [37, "Julgo as pessoas com equilíbrio, sem cinismo nem ingenuidade extrema.", "CONF", 0],
    [38, "Planejo minhas atividades com antecedência e sigo cronogramas definidos.", "ORD", 0],
    [39, "Desrespeitaria normas formais sempre que achasse mais cômodo.", "CONFM", 1],
    [40, "Busco constantemente metas produtivas e aperfeiçoamento prático.", "ATIV", 0],
    [41, "Consigo compreender frases escritas na língua portuguesa.", "VAL", 0],  # Esperado 7
    [42, "Duvido o tempo todo da minha capacidade de conduzir tarefas sérias.", "AUTOC", 1],
    [43, "Integro-me com desenvoltura e educação a diferentes grupos de trabalho.", "EXP", 0],
    [44, "Mantenho autocontrole firme diante de cenas de urgência ou conflito.", "ENFR", 0],
    [45, "Contribuo ativamente para um clima de cooperação e respeito mútuo.", "ALTR", 0],
    [46, "Costumo acreditar que parceiros de equipe bem treinados agem com lealdade.", "CONF", 0],
    [47, "Gosto que cada ferramenta e registro esteja exatamente no lugar devido.", "ORD", 0],
    [48, "Valorizo o cumprimento estrito dos deveres cívicos e funcionais.", "CONFM", 0],
    [49, "Tenho vigor e persistência para levar projetos exigentes até o fim.", "ATIV", 0],
    [50, "Permaneço estável e confiante mesmo sob avaliação rigorosa.", "ENFR", 0],
]

# 10. IHS-2 — 38 itens (Escala 0..4 ou A..E, 5 fatores c/ itens invertidos 4-v conforme IHS.xlsx)
ITENS_IHS = [
    [1, "Em um grupo de pessoas novas, consigo iniciar e manter conversa com naturalidade.", "F3", 0],
    [2, "Quando alguém próximo insiste em algo injusto, cedo calado apenas para evitar atrito.", "F1", 1],
    [3, "Ao receber um elogio sincero pelo meu trabalho, agradeço com naturalidade.", "F2", 0],
    [4, "Se sou interrompido reiteradamente em uma reunião, peço a palavra com firmeza educada.", "F1", 0],
    [5, "Cobro de forma objetiva e respeitosa o cumprimento de um acordo combinado.", "F1", 0],
    [6, "Reconheço abertamente o bom desempenho de um colega quando ele acerta.", "F2", 0],
    [7, "Apresento-me com cordialidade quando preciso tratar com pessoas que ainda não conheço.", "F4", 0],
    [8, "Mesmo entre colegas habituais, tenho grande dificuldade de participar das conversas.", "F3", 1],
    [9, "Evito a todo custo falar ou expor orientações diante de uma turma ou equipe.", "F4", 1],
    [10, "Demonstro consideração e respeito afetuoso pelos meus familiares no convívio diário.", "F2", 0],
    [11, "Em instruções ou reuniões, formulo perguntas claras quando resta alguma dúvida técnica.", "F4", 0],
    [12, "Consigo manifestar discordância técnica em grupo mantendo tom sereno e fundamentado.", "F1", 0],
    [13, "Se recebo uma cobrança indevida no serviço, fico paralisado sem conseguir explicar os fatos.", "F1", 1],
    [14, "Conduzo apresentações ou briefings técnicos perante grupos quando designado.", "F4", 0],
    [15, "Diante de uma crítica injusta, exponho minha posição sem perder a compostura.", "F5", 0],
    [16, "Expresso meu ponto de vista com segurança mesmo quando a maioria pensa diferente.", "F1", 0],
    [17, "Recuso pedidos irregulares ou abusivos sem culpa e sem grosseria.", "F1", 0],
    [18, "Tenho facilidade para encerrar uma conversa telefônica ou presencial de modo cortês.", "F3", 0],
    [19, "Quando alguém presta um bom atendimento, faço questão de agradecer cordialmente.", "F2", 0],
    [20, "Diante de provocações verbais, mantenho o autocontrole em vez de partir para agressão.", "F5", 0],
    [21, "Sinto bloqueio intenso ao precisar pedir informações a desconhecidos.", "F4", 1],
    [22, " Abordo autoridades ou superiores com respeito e clareza quando o serviço exige.", "F1", 0],
    [23, "Mantenho postura equilibrada ao lidar com ironias ou brincadeiras inconvenientes.", "F5", 0],
    [24, "Tenho facilidade de puxar assuntos construtivos em ambientes profissionais.", "F3", 0],
    [25, "Consigo coordenar a palavra em pequenos grupos de trabalho sem timidez excessiva.", "F4", 0],
    [26, "Elogio sinceramente atitudes corretas e colaborativas da equipe.", "F2", 0],
    [27, "Quando fico irritado com alguém, explodo imediatamente sem filtrar as palavras.", "F5", 1],
    [28, "Adapto minha comunicação para dialogar bem com pessoas de diferentes escolaridades.", "F3", 0],
    [29, "Defendo meus direitos legítimos pelos canais formais com firmeza e urbanidade.", "F1", 0],
    [30, "Demonstro apoio e solidariedade verbal a colegas que passam por momento difícil.", "F2", 0],
    [31, "Negocio divisão justa de tarefas na equipe de maneira assertiva.", "F1", 0],
    [32, "Cumprimento e trato com educação todos os setores da instituição.", "F2", 0],
    [33, "Em conflitos tensos, perco o controle e reajo com hostilidade desproporcional.", "F5", 1],
    [34, "Fico travado e mudo quando entram pessoas desconhecidas na sala.", "F3", 1],
    [35, "Peço auxílio técnico a colegas mais experientes sem constrangimento.", "F4", 0],
    [36, "Mantenho conversação fluida e objetiva em atendimentos ao público.", "F3", 0],
    [37, "Consigo dar retorno corretivo a um colega de forma respeitosa e construtiva.", "F1", 0],
    [38, "Respiro e avalio a situação com frieza antes de responder a uma atitude aversiva.", "F5", 0],
]
ITENS_IHS[21][1] = ITENS_IHS[21][1].strip()

# 11. BDEFS — 40 itens (Escala 1..4: 1=Nunca/Raramente, 2=Às vezes, 3=Frequentemente, 4=Muito frequentemente)
# 5 Fatores Executivos (8 itens cada): F1 Gestão de Tempo, F2 Organização/Problemas, F3 Autocontrole/Inibição, F4 Automotivação, F5 Regulação Emocional
# Menor pontuação = menor disfunção executiva (corte policial <= 15 pts por fator / <= P50!)
ITENS_BDEFS = [
    [1, "Deixo obrigações importantes para a última hora e acabo perdendo prazos.", "F1", 0],
    [2, "Tenho dificuldade de estruturar etapas lógicas quando surge um problema complexo.", "F2", 0],
    [3, "Tomo decisões no impulso sem considerar as consequências práticas.", "F3", 0],
    [4, "Abandono tarefas que exigem esforço contínuo sem recompensa imediata.", "F4", 0],
    [5, "Tenho dificuldade de acalmar minhas emoções após uma frustração intensa.", "F5", 0],
    [6, "Subestimo o tempo necessário para concluir relatórios ou deslocamentos.", "F1", 0],
    [7, "Esqueço instruções essenciais logo após receber uma orientação verbal.", "F2", 0],
    [8, "Falo coisas inadequadas em momentos formais sem conseguir frear a tempo.", "F3", 0],
    [9, "Preciso que me cobrem constantemente para manter meu ritmo de trabalho.", "F4", 0],
    [10, "Reajo com desproporção emocional a pequenos imprevistos operacionais.", "F5", 0],
    [11, "Atraso-me com frequência para compromissos com horário marcado.", "F1", 0],
    [12, "Confundo a ordem de prioridade quando tenho várias demandas simultâneas.", "F2", 0],
    [13, "Interrompo os outros precipitadamente antes de compreender o problema.", "F3", 0],
    [14, "Faço apenas o mínimo superficial quando a atividade parece monótona.", "F4", 0],
    [15, "Permaneço irritado ou abalado por horas após uma discordância simples.", "F5", 0],
    [16, "Desperdiço grande parte do turno sem concluir o que planejei.", "F1", 0],
    [17, "Tenho dificuldade de explicar ideias de maneira clara e sequencial.", "F2", 0],
    [18, "Assumo condutas arriscadas no trânsito ou no serviço sem ponderar riscos.", "F3", 0],
    [19, "Falta-me disciplina interna para sustentar metas de longo prazo.", "F4", 0],
    [20, "Perco a objetividade técnica quando atuo sob pressão emocional.", "F5", 0],
    [21, "Não consigo preparar materiais com antecedência para eventos previstos.", "F1", 0],
    [22, "Travo mentalmente quando preciso adaptar um plano de última hora.", "F2", 0],
    [23, "Quebro regras ou protocolos por impaciência de seguir cada passo.", "F3", 0],
    [24, "Desisto rapidamente diante do primeiro obstáculo técnico mais exigente.", "F4", 0],
    [25, "Deixo tensões pessoais contaminarem meu tratamento com a equipe.", "F5", 0],
    [26, "Esqueço datas e prazos administrativos mesmo quando sou avisado antes.", "F1", 0],
    [27, "Perco objetos de trabalho por falta de organização sistemática.", "F2", 0],
    [28, "Tenho dificuldade de aguardar minha vez ou esperar o momento oportuno.", "F3", 0],
    [29, "Dependo de supervisão externa o tempo todo para entregar resultados.", "F4", 0],
    [30, "Explodo verbalmente quando sou contrariado sob fadiga.", "F5", 0],
    [31, "Tenho pouca noção da passagem das horas durante a execução de tarefas.", "F1", 0],
    [32, "Custo a encontrar soluções alternativas quando o método habitual falha.", "F2", 0],
    [33, "Ajo antes de ler ou conferir todas as cláusulas de um procedimento.", "F3", 0],
    [34, "Adio indefinidamente tarefas burocráticas indispensáveis.", "F4", 0],
    [35, "Sinto-me facilmente sobrecarregado emocionalmente pelas pressões diárias.", "F5", 0],
    [36, "Acumulo pendências por não distribuir bem minha carga ao longo da semana.", "F1", 0],
    [37, "Misturo detalhes secundários e perco o foco principal da ocorrência.", "F2", 0],
    [38, "Cedo a distrações imediatas mesmo durante missões prioritárias.", "F3", 0],
    [39, "Perco completamente o empenho quando ninguém está avaliando.", "F4", 0],
    [40, "Tenho dificuldade de recuperar a compostura fria após momentos críticos.", "F5", 0],
]

# 12. BAI-AC — 21 itens (Escala 0..3: 0=Absolutamente não, 1=Levemente, 2=Moderadamente, 3=Gravemente)
ITENS_BAI = [
    [1, "Sensação de formigamento ou dormência periférica sob expectativa.", "SOM", 0],
    [2, "Ondas súbitas de calor corporal sem esforço físico associado.", "SOM", 0],
    [3, "Fraqueza ou tremor perceptível nas pernas antes de avaliações.", "SOM", 0],
    [4, "Dificuldade persistente de relaxar a musculatura após o expediente.", "COG", 0],
    [5, "Receio recorrente de que aconteça um desfecho catastrófico inesperado.", "COG", 0],
    [6, "Sensação de tontura ou vertigem em ambientes de cobrança.", "SOM", 0],
    [7, "Disparo cardíaco ou palpitação intensa diante de demandas comuns.", "SOM", 0],
    [8, "Sensação de instabilidade corporal ou perda de firmeza.", "SOM", 0],
    [9, "Sentimento agudo de pavor paralisante sem ameaça real presente.", "COG", 0],
    [10, "Estado contínuo de nervosismo e inquietação interna.", "COG", 0],
    [11, "Sensação de nó na garganta ou bloqueio ao respirar sob tensão.", "SOM", 0],
    [12, "Tremor fino nas mãos ao executar tarefas sob observação.", "SOM", 0],
    [13, "Agitação motora ou tremor interno difícil de conter.", "SOM", 0],
    [14, "Medo intenso de perder o autocontrole emocional em público.", "COG", 0],
    [15, "Falta de ar ou respiração curta em situações de pressão.", "SOM", 0],
    [16, "Temor súbito e desproporcional pela própria integridade.", "COG", 0],
    [17, "Estado constante de sobressalto diante de ruídos ou chamados.", "COG", 0],
    [18, "Desconforto gástrico ou abdominal recorrente ligado a preocupações.", "SOM", 0],
    [19, "Sensação de desfalecimento iminente em momentos tensos.", "SOM", 0],
    [20, "Rubor facial intenso acompanhado de desconforto térmico.", "SOM", 0],
    [21, "Sudorese fria excessiva nas mãos ou rosto sem calor ambiente.", "SOM", 0],
]


def render_simulador_personalidade(
    subtipo: str = "bfp",
    qtd_itens: int = 102,
    tempo_seg: int = 1800,
    key_prefix: str = "pers_solo",
    modo_bateria: bool = False,
    on_registro_callback=None,
):
    """Renderiza a estação HTML5/JS estilo Planilha Excel com Crivo Automático para todos os 13 inventários."""
    if subtipo == "custom":
        subtipo = "compacto_36" if qtd_itens <= 36 else "completo_66"
    if subtipo not in SUBTIPOS_PERSONALIDADE:
        subtipo = "bfp"

    info = SUBTIPOS_PERSONALIDADE[subtipo]
    if subtipo == "bfp":
        n_lim = max(34, min(len(ITENS_BFP), int(qtd_itens or len(ITENS_BFP))))
        itens_payload = ITENS_BFP[:n_lim]
    elif subtipo == "iphexa":
        itens_payload = ITENS_IPHEXA
    elif subtipo == "neopir":
        itens_payload = ITENS_NEOPIR
    elif subtipo == "ifp2":
        itens_payload = ITENS_IFP2
    elif subtipo == "efnr":
        itens_payload = ITENS_EFNR
    elif subtipo == "cps":
        itens_payload = ITENS_CPS
    elif subtipo == "ihs":
        itens_payload = ITENS_IHS
    elif subtipo == "bdefs":
        itens_payload = ITENS_BDEFS
    elif subtipo == "esavi":
        itens_payload = ITENS_ESAVI
    elif subtipo == "eata":
        itens_payload = ITENS_EATA
    elif subtipo == "beck_bai":
        itens_payload = ITENS_BAI
    elif subtipo == "compacto_36":
        itens_payload = [x for x in ITENS_ICSPP if x[4] == 1]
    else:
        itens_payload = ITENS_ICSPP

    cfg_js = json.dumps({
        "subtipo": subtipo,
        "nome": info["nome"],
        "sigla": info["sigla"],
        "descricao": info["descricao"],
        "tempoSeg": int(tempo_seg),
        "itens": itens_payload,
        "modoBateria": bool(modo_bateria),
    }, ensure_ascii=False)

    html_template = r"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<style>
  * { box-sizing: border-box; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }
  body { margin: 0; padding: 4px; background: #f1f5f9; color: #0f172a; }
  .wb { background: #ffffff; border: 1px solid #94a3b8; border-radius: 6px; overflow: hidden; box-shadow: 0 1px 3px rgba(15,23,42,0.08); }

  /* Top Command & Timer Bar */
  .cmd-bar {
    background: #0f172a; color: #f8fafc; padding: 8px 12px;
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 8px;
  }
  .code-pill {
    background: #166534; color: #dcfce7; border: 1px solid #15803d;
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-size: 0.73rem; font-weight: 800; padding: 3px 8px; border-radius: 3px; letter-spacing: 0.03em;
  }
  .clock {
    font-family: ui-monospace, monospace; font-variant-numeric: tabular-nums;
    font-size: 1.08rem; font-weight: 800; background: #1e293b; color: #f8fafc;
    border: 1px solid #475569; padding: 3px 10px; border-radius: 4px;
  }
  .btn {
    cursor: pointer; border-radius: 4px; font-weight: 700; font-size: 0.77rem;
    padding: 5px 11px; border: 1px solid transparent; transition: all 0.12s;
  }
  .btn-excel { background: #15803d; color: #fff; border-color: #166534; }
  .btn-excel:hover { background: #166534; }
  .btn-primary { background: #2563eb; color: #fff; }
  .btn-primary:hover { background: #1d4ed8; }
  .btn-ghost { background: #1e293b; color: #cbd5e1; border-color: #334155; }
  .btn-ghost:hover { background: #334155; color: #fff; }
  .btn-light { background: #ffffff; color: #1e293b; border-color: #cbd5e1; }
  .btn-light:hover { background: #f1f5f9; }

  /* Excel Formula & Sheet Tabs Ribbon */
  .sheet-tabs {
    background: #e2e8f0; border-bottom: 1px solid #94a3b8; padding: 5px 10px 0 10px;
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; gap: 8px;
  }
  .tabs-left { display: flex; gap: 3px; flex-wrap: wrap; }
  .sh-tab {
    padding: 6px 13px; font-size: 0.78rem; font-weight: 700; cursor: pointer;
    background: #cbd5e1; color: #334155; border: 1px solid #94a3b8; border-bottom: none;
    border-radius: 5px 5px 0 0; display: inline-flex; align-items: center; gap: 6px;
  }
  .sh-tab.active {
    background: #ffffff; color: #166534; border-top: 3px solid #15803d; padding-top: 4px;
  }
  .fx-bar {
    background: #f8fafc; border-bottom: 1px solid #cbd5e1; padding: 6px 10px;
    display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px;
    font-size: 0.76rem; color: #334155;
  }
  .fx-cell {
    font-family: ui-monospace, Consolas, monospace; font-weight: 800; background: #ffffff;
    border: 1px solid #94a3b8; padding: 2px 8px; border-radius: 3px; min-width: 54px; text-align: center; color: #0f172a;
  }
  .fx-label { font-family: Georgia, serif; font-style: italic; font-weight: 700; color: #64748b; padding: 0 4px; }

  /* Spreadsheet Grid Table (Aba 1: PERGUNTAS) */
  .grid-wrap { max-height: 485px; overflow-y: auto; background: #ffffff; }
  table.xl-table { width: 100%; border-collapse: collapse; table-layout: fixed; }
  table.xl-table thead th {
    position: sticky; top: 0; z-index: 5; background: #e2e8f0; color: #1e293b;
    border: 1px solid #94a3b8; font-size: 0.73rem; font-weight: 800; padding: 5px 6px;
    text-transform: uppercase; letter-spacing: 0.02em;
  }
  table.xl-table tbody td {
    border: 1px solid #cbd5e1; padding: 5px 7px; font-size: 0.82rem; vertical-align: middle;
  }
  table.xl-table tbody tr:hover { background: #f8fafc; }
  table.xl-table tbody tr.row-ans { background: #f0fdf4; }
  table.xl-table tbody tr.row-focus { background: #eff6ff !important; outline: 1.5px solid #2563eb; }
  .col-rn {
    width: 44px; background: #f1f5f9; text-align: center; font-family: ui-monospace, monospace;
    font-weight: 700; font-size: 0.75rem; color: #475569; user-select: none;
  }
  .col-resp { width: 74px; text-align: center; padding: 2px !important; background: #fffbeb; }
  .row-ans .col-resp { background: #dcfce7; }
  .cell-in {
    width: 100%; height: 28px; border: 1.5px solid #94a3b8; border-radius: 3px;
    text-align: center; font-family: ui-monospace, Consolas, monospace; font-size: 0.9rem;
    font-weight: 800; color: #0f172a; background: #ffffff; outline: none;
  }
  .cell-in:focus { border-color: #2563eb; box-shadow: 0 0 0 2px rgba(37,99,235,0.22); background: #eff6ff; }
  .col-quick { width: 235px; text-align: center; }
  @media (max-width: 720px) { .col-quick { width: 170px; } }
  .scale-btns { display: inline-flex; gap: 3px; flex-wrap: wrap; justify-content: center; }
  .sc-b {
    min-width: 26px; height: 25px; border: 1px solid #cbd5e1; border-radius: 3px;
    background: #f8fafc; font-family: ui-monospace, monospace; font-weight: 700;
    font-size: 0.74rem; cursor: pointer; color: #334155; padding: 0 5px;
  }
  .sc-b:hover { border-color: #64748b; background: #e2e8f0; }
  .sc-b.sel { background: #15803d; color: #ffffff; border-color: #166534; }
  .col-esc {
    width: 130px; font-family: ui-monospace, monospace; font-size: 0.72rem;
    color: #475569; background: #f8fafc; text-align: center;
  }

  /* Spreadsheet Crivo Table (Aba 2: RESULTADO) */
  .res-wrap { display: none; max-height: 530px; overflow-y: auto; padding: 10px 12px; background: #f8fafc; }
  .res-banner {
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px;
    background: #ffffff; border: 1px solid #cbd5e1; border-left: 5px solid #15803d;
    border-radius: 4px; padding: 9px 12px; margin-bottom: 10px;
  }
  .res-banner.inapto { border-left-color: #dc2626; }
  table.crivo-tb { width: 100%; border-collapse: collapse; background: #ffffff; font-size: 0.79rem; }
  table.crivo-tb th {
    background: #1e293b; color: #f8fafc; border: 1px solid #334155;
    padding: 6px 8px; text-align: left; font-size: 0.72rem; text-transform: uppercase;
  }
  table.crivo-tb td { border: 1px solid #cbd5e1; padding: 5px 8px; }
  table.crivo-tb tr.grp-row td {
    background: #e2e8f0; font-weight: 800; color: #0f172a; border-top: 2px solid #64748b;
  }
  table.crivo-tb tr.subtot-row td {
    background: #f1f5f9; font-weight: 700; font-size: 0.76rem; color: #1e293b;
  }
  .num-c { font-family: ui-monospace, Consolas, monospace; text-align: center; font-weight: 700; }
  .cell-apto {
    background: #dcfce7 !important; color: #166534 !important; font-weight: 800;
    text-align: center; font-family: ui-monospace, monospace;
  }
  .cell-inapto {
    background: #fee2e2 !important; color: #991b1b !important; font-weight: 800;
    text-align: center; font-family: ui-monospace, monospace;
  }
  .pct-bar { height: 6px; background: #e2e8f0; border-radius: 3px; overflow: hidden; min-width: 60px; display: inline-block; vertical-align: middle; margin-left: 5px; width: 58px; }
  .pct-fill { height: 100%; }

  /* Paste Modal */
  .paste-box {
    display: none; background: #f8fafc; border-bottom: 1px solid #94a3b8; padding: 8px 12px;
  }
  .proto-bar { display: flex; gap: 6px; margin-top: 10px; }
  .proto-in { flex: 1; font-family: ui-monospace, monospace; font-size: 0.75rem; padding: 5px 8px; border: 1px solid #cbd5e1; border-radius: 4px; background: #fff; }
</style>
</head>
<body>
<div class="wb">
  <!-- Barra Superior -->
  <div class="cmd-bar">
    <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
      <span class="code-pill" id="uiSigla"></span>
      <span style="font-size:0.88rem; font-weight:700;" id="uiNome"></span>
    </div>
    <div style="display:flex; align-items:center; gap:7px; flex-wrap:wrap;">
      <span id="progTag" style="font-size:0.76rem; font-family:ui-monospace,monospace; color:#cbd5e1;"></span>
      <div class="clock" id="uiClock">00:00</div>
      <button class="btn btn-excel" onclick="avaliarProtocolo(true)">Calcular Planilha (F9)</button>
      <button class="btn btn-ghost" onclick="exportarCSV()">Baixar .CSV (Excel)</button>
      <button class="btn btn-ghost" onclick="limparRespostas()">Limpar</button>
    </div>
  </div>

  <!-- Guias estilo Pasta de Trabalho do Excel -->
  <div class="sheet-tabs">
    <div class="tabs-left">
      <div class="sh-tab active" id="tabBtnTeste" onclick="switchTab('teste')">
        <span>▤</span> <span id="lblTabTeste">PERGUNTAS (DIGITAÇÃO)</span>
      </div>
      <div class="sh-tab" id="tabBtnRes" onclick="avaliarProtocolo(true)">
        <span>▥</span> <span>RESULTADO (CRIVO AUTOMÁTICO)</span>
        <span id="badgeVerdict" style="font-size:0.68rem; padding:1px 6px; border-radius:3px; background:#e2e8f0; color:#334155;">—</span>
      </div>
    </div>
    <div style="display:flex; align-items:center; gap:8px; padding-bottom:4px; flex-wrap:wrap;">
      <select id="selCriterio" onchange="onCriterionChange()" style="display:none; font-size:0.74rem; font-weight:700; padding:2px 6px; border:1px solid #64748b; border-radius:3px; background:#fff;"></select>
      <button class="btn btn-light" style="padding:2px 8px; font-size:0.72rem;" onclick="togglePasteBox()">Colar Coluna</button>
      <label style="font-size:0.73rem; cursor:pointer; display:inline-flex; align-items:center; gap:3px; color:#1e293b; font-weight:600;">
        <input type="checkbox" id="chkStudyMode" onchange="renderList()" /> Modo Estudo (Col. Escala)
      </label>
      <label style="font-size:0.73rem; cursor:pointer; display:inline-flex; align-items:center; gap:3px; color:#1e293b; font-weight:600;">
        <input type="checkbox" id="chkOnlyPending" onchange="renderList()" /> Só em branco
      </label>
    </div>
  </div>

  <!-- Caixa Colar Coluna do Excel -->
  <div class="paste-box" id="pasteBox">
    <div style="font-size:0.76rem; font-weight:700; margin-bottom:4px; color:#1e293b;">
      Cole abaixo uma coluna ou sequência de respostas copiada do Excel/Bloco de Notas (1 por linha, espaço ou vírgula):
    </div>
    <div style="display:flex; gap:6px;">
      <input type="text" id="pasteInput" placeholder="Ex.: 4 5 2 6 3 1 7 ..." style="flex:1; font-family:ui-monospace,monospace; font-size:0.8rem; padding:5px 8px; border:1px solid #94a3b8; border-radius:3px;" />
      <button class="btn btn-excel" onclick="aplicarColagem()">Preencher Células</button>
      <button class="btn btn-light" onclick="togglePasteBox()">Fechar</button>
    </div>
  </div>

  <!-- Barra de Fórmula / Escala fx -->
  <div class="fx-bar">
    <div style="display:flex; align-items:center; gap:6px; flex-wrap:wrap;">
      <span class="fx-cell" id="fxCellRef">C1</span>
      <span class="fx-label">fx</span>
      <span id="legendScale"></span>
    </div>
    <span style="font-size:0.73rem; color:#166534; font-weight:700;">
      Dica Planilha: Digite o número na célula C e o cursor desce sozinho (↑ / ↓ / Enter / Backspace)
    </span>
  </div>

  <!-- ABA 1: FOLHA DE PERGUNTAS E DIGITAÇÃO RÁPIDA -->
  <div class="grid-wrap" id="viewTeste">
    <table class="xl-table">
      <thead id="xlHead"></thead>
      <tbody id="xlBody"></tbody>
    </table>
  </div>

  <!-- ABA 2: PLANILHA RESULTADO / CRIVO AUTOMÁTICO -->
  <div class="res-wrap" id="viewRes">
    <div class="res-banner" id="resBanner">
      <div>
        <div style="font-size:0.95rem; font-weight:800;" id="repTitle"></div>
        <div style="font-size:0.78rem; color:#475569; margin-top:2px;" id="repNote"></div>
      </div>
      <div style="text-align:right;">
        <span class="code-pill" id="repVerdict" style="font-size:0.82rem; padding:5px 12px;"></span>
      </div>
    </div>

    <div id="crivoStatsBar" style="margin-bottom:8px; font-size:0.76rem; color:#334155;"></div>
    <div style="overflow-x:auto;">
      <table class="crivo-tb" id="crivoTable"></table>
    </div>

    <div class="proto-bar">
      <input type="text" class="proto-in" id="protoOut" readonly />
      <button class="btn btn-primary" onclick="copyCode(this)">Copiar Protocolo</button>
    </div>
  </div>
</div>

<script>
const CFG = __CFG_JSON__;
let answers = {};
let timeLeft = CFG.tempoSeg;
let timerId = null;
let finished = false;
let activeTab = 'teste';
let lastFocusIdx = 0;

function fmt(s) {
  return String(Math.floor(Math.max(0,s)/60)).padStart(2,'0') + ':' + String(Math.max(0,s)%60).padStart(2,'0');
}

function getScaleConfig() {
  const s = CFG.subtipo;
  if (s === 'eata') {
    return { vals: [0, 1, 2], labels: ['0', '1', '2'], legend: '<strong>0</strong> = Nunca/Raramente &nbsp;|&nbsp; <strong>1</strong> = Às vezes &nbsp;|&nbsp; <strong>2</strong> = Muito frequentemente' };
  }
  if (s === 'beck_bai') {
    return { vals: [0, 1, 2, 3], labels: ['0', '1', '2', '3'], legend: '<strong>0</strong> = Absolutamente não &nbsp;|&nbsp; <strong>1</strong> = Levemente &nbsp;|&nbsp; <strong>2</strong> = Moderadamente &nbsp;|&nbsp; <strong>3</strong> = Gravemente' };
  }
  if (s === 'bdefs') {
    return { vals: [1, 2, 3, 4], labels: ['1', '2', '3', '4'], legend: '<strong>1</strong> = Nunca/Raramente &nbsp;|&nbsp; <strong>2</strong> = Às vezes &nbsp;|&nbsp; <strong>3</strong> = Frequentemente &nbsp;|&nbsp; <strong>4</strong> = Muito frequentemente' };
  }
  if (s === 'neopir') {
    return { vals: [0, 1, 2, 3, 4], labels: ['0:DF', '1:D', '2:N', '3:C', '4:CF'], legend: '<strong>0 (DF)</strong> Discordo Fort. &nbsp;|&nbsp; <strong>1 (D)</strong> Discordo &nbsp;|&nbsp; <strong>2 (N)</strong> Neutro &nbsp;|&nbsp; <strong>3 (C)</strong> Concordo &nbsp;|&nbsp; <strong>4 (CF)</strong> Concordo Fort.' };
  }
  if (s === 'ihs') {
    return { vals: [0, 1, 2, 3, 4], labels: ['A(0)', 'B(1)', 'C(2)', 'D(3)', 'E(4)'], legend: '<strong>A ou 0</strong> = Nunca (0–2) &nbsp;|&nbsp; <strong>B ou 1</strong> = Raro (3–4) &nbsp;|&nbsp; <strong>C ou 2</strong> = Às vezes (5–6) &nbsp;|&nbsp; <strong>D ou 3</strong> = Quase sempre (7–8) &nbsp;|&nbsp; <strong>E ou 4</strong> = Sempre (9–10)' };
  }
  if (s === 'bfp' || s === 'ifp2' || s === 'cps') {
    return { vals: [1, 2, 3, 4, 5, 6, 7], labels: ['1', '2', '3', '4', '5', '6', '7'], legend: '<strong>Escala 1 a 7:</strong> 1 = Não descreve / Nunca &nbsp;...&nbsp; 4 = Mais ou menos &nbsp;...&nbsp; 7 = Descreve totalmente / Sempre' };
  }
  if (s === 'esavi') {
    return { vals: [1, 2, 3, 4, 5], labels: ['1', '2', '3', '4', '5'], legend: '<strong>1</strong> = Nunca &nbsp;|&nbsp; <strong>2</strong> = Poucas vezes &nbsp;|&nbsp; <strong>3</strong> = Às vezes &nbsp;|&nbsp; <strong>4</strong> = Muitas vezes &nbsp;|&nbsp; <strong>5</strong> = Sempre' };
  }
  return { vals: [1, 2, 3, 4, 5], labels: ['1', '2', '3', '4', '5'], legend: '<strong>1</strong> = Discordo Totalmente &nbsp;|&nbsp; <strong>2</strong> = Discordo &nbsp;|&nbsp; <strong>3</strong> = Neutro &nbsp;|&nbsp; <strong>4</strong> = Concordo &nbsp;|&nbsp; <strong>5</strong> = Concordo Totalmente' };
}

function parseCellToken(rawStr) {
  if (!rawStr) return null;
  const t = String(rawStr).trim().toUpperCase();
  const s = CFG.subtipo;
  if (s === 'ihs') {
    const mapL = { 'A': 0, 'B': 1, 'C': 2, 'D': 3, 'E': 4, '0': 0, '1': 1, '2': 2, '3': 3, '4': 4 };
    return (t in mapL) ? mapL[t] : null;
  }
  if (s === 'neopir') {
    const mapN = { 'DF': 0, 'D': 1, 'N': 2, 'C': 3, 'CF': 4, '0': 0, '1': 1, '2': 2, '3': 3, '4': 4 };
    return (t in mapN) ? mapN[t] : null;
  }
  const num = parseInt(t, 10);
  const valid = getScaleConfig().vals;
  return valid.includes(num) ? num : null;
}

function formatCellVal(v) {
  if (v === undefined || v === null) return '';
  if (CFG.subtipo === 'ihs') return ['A','B','C','D','E'][v] || String(v);
  return String(v);
}

function init() {
  document.getElementById('uiSigla').textContent = CFG.sigla;
  document.getElementById('uiNome').textContent = CFG.nome;
  document.getElementById('uiClock').textContent = fmt(timeLeft);
  document.getElementById('legendScale').innerHTML = getScaleConfig().legend;

  const sel = document.getElementById('selCriterio');
  if (CFG.subtipo === 'bfp') {
    sel.style.display = 'inline-block';
    sel.innerHTML = '<option value="crit1">Aba RESULTADO 1 (Critério Policial Padrão)</option><option value="crit2">Aba RESULTADO 2 (Critério Faixa Dupla Rígida)</option>';
  } else if (CFG.subtipo === 'ifp2') {
    sel.style.display = 'inline-block';
    sel.innerHTML = '<option value="masc">Tabela RESULT. MASCULINO</option><option value="fem">Tabela RESULT. FEMININO</option>';
  }

  document.addEventListener('keydown', (e) => {
    if (e.key === 'F9') { e.preventDefault(); avaliarProtocolo(true); }
  });

  renderList();
  setTimeout(() => focusCellByIdx(0), 60);

  timerId = setInterval(() => {
    if (finished) return;
    timeLeft--;
    document.getElementById('uiClock').textContent = fmt(timeLeft);
    if (timeLeft <= 0) { finished = true; avaliarProtocolo(true); }
  }, 1000);
}

function switchTab(tab) {
  activeTab = tab;
  document.getElementById('tabBtnTeste').classList.toggle('active', tab === 'teste');
  document.getElementById('tabBtnRes').classList.toggle('active', tab === 'res');
  document.getElementById('viewTeste').style.display = (tab === 'teste') ? 'block' : 'none';
  document.getElementById('viewRes').style.display = (tab === 'res') ? 'block' : 'none';
}

function onCriterionChange() {
  if (activeTab === 'res') avaliarProtocolo(false);
}

function togglePasteBox() {
  const b = document.getElementById('pasteBox');
  b.style.display = (b.style.display === 'block') ? 'none' : 'block';
  if (b.style.display === 'block') document.getElementById('pasteInput').focus();
}

function aplicarColagem() {
  const raw = document.getElementById('pasteInput').value || '';
  const tokens = raw.split(/[\s,;|\t\r\n]+/).filter(Boolean);
  let filled = 0;
  tokens.forEach((tk, i) => {
    if (i >= CFG.itens.length) return;
    const v = parseCellToken(tk);
    if (v !== null) {
      answers[CFG.itens[i][0]] = v;
      filled++;
    }
  });
  document.getElementById('pasteBox').style.display = 'none';
  renderList();
  if (filled > 0) avaliarProtocolo(true);
}

function renderList() {
  const study = document.getElementById('chkStudyMode').checked;
  const onlyPending = document.getElementById('chkOnlyPending').checked;
  const sc = getScaleConfig();

  let th = '<tr><th class="col-rn">A • Nº</th><th>B • AFIRMAÇÃO / ITEM DO CADERNO</th><th class="col-resp">C • RESP.</th><th class="col-quick">D • CLIQUE RÁPIDO</th>';
  if (study) th += '<th class="col-esc">E • ESCALA</th>';
  th += '</tr>';
  document.getElementById('xlHead').innerHTML = th;

  let tb = '';
  let shown = 0;
  CFG.itens.forEach((it, idx) => {
    const id = it[0];
    const cur = answers[id];
    if (onlyPending && cur !== undefined) return;
    shown++;
    const rCls = (cur !== undefined) ? 'row-ans' : '';
    const disp = formatCellVal(cur);
    tb += `<tr class="${rCls}" id="xlRow_${idx}">`;
    tb += `<td class="col-rn">${idx + 1}</td>`;
    tb += `<td style="line-height:1.38;">${it[1]}</td>`;
    tb += `<td class="col-resp"><input type="text" class="cell-in" id="cellIn_${idx}" value="${disp}" maxlength="2"
            onfocus="onCellFocus(${idx})" onkeydown="onCellKey(event, ${idx}, ${id})" oninput="onCellInput(event, ${idx}, ${id})" /></td>`;
    tb += `<td class="col-quick"><div class="scale-btns">`;
    sc.vals.forEach((v, vi) => {
      const sel = (cur === v) ? 'sc-b sel' : 'sc-b';
      tb += `<button type="button" class="${sel}" tabindex="-1" onclick="clickQuick(${idx}, ${id}, ${v})">${sc.labels[vi]}</button>`;
    });
    tb += `</div></td>`;
    if (study) {
      const invFlag = it[3] ? ' (Inv.)' : '';
      tb += `<td class="col-esc">${it[2]}${invFlag}</td>`;
    }
    tb += `</tr>`;
  });

  if (onlyPending && shown === 0) {
    const cs = study ? 5 : 4;
    tb = `<tr><td colspan="${cs}" style="padding:18px; text-align:center; color:#166534; font-weight:800;">Todas as ${CFG.itens.length} células foram preenchidas! Clique na aba "RESULTADO (CRIVO AUTOMÁTICO)".</td></tr>`;
  }
  document.getElementById('xlBody').innerHTML = tb;
  updateProgressTag();
}

function updateProgressTag() {
  const n = Object.keys(answers).length;
  document.getElementById('progTag').textContent = `Preenchido: ${n}/${CFG.itens.length}`;
  document.getElementById('lblTabTeste').textContent = `PERGUNTAS (${n}/${CFG.itens.length})`;
}

function onCellFocus(idx) {
  lastFocusIdx = idx;
  document.getElementById('fxCellRef').textContent = 'C' + (idx + 1);
  document.querySelectorAll('tr.row-focus').forEach(el => el.classList.remove('row-focus'));
  const row = document.getElementById('xlRow_' + idx);
  if (row) row.classList.add('row-focus');
  const inp = document.getElementById('cellIn_' + idx);
  if (inp) inp.select();
}

function focusCellByIdx(idx) {
  for (let i = idx; i < CFG.itens.length; i++) {
    const el = document.getElementById('cellIn_' + i);
    if (el) { el.focus(); return; }
  }
  for (let i = idx - 1; i >= 0; i--) {
    const el = document.getElementById('cellIn_' + i);
    if (el) { el.focus(); return; }
  }
}

function refreshSingleRow(idx, id) {
  const cur = answers[id];
  const row = document.getElementById('xlRow_' + idx);
  if (row) {
    row.classList.toggle('row-ans', cur !== undefined);
    const sc = getScaleConfig();
    const btns = row.querySelectorAll('.sc-b');
    btns.forEach((b, bi) => b.classList.toggle('sel', cur === sc.vals[bi]));
  }
  const inp = document.getElementById('cellIn_' + idx);
  if (inp) inp.value = formatCellVal(cur);
  updateProgressTag();
}

function onCellKey(e, idx, id) {
  if (e.key === 'ArrowDown' || e.key === 'Enter') {
    e.preventDefault();
    focusCellByIdx(idx + 1);
    return;
  }
  if (e.key === 'ArrowUp') {
    e.preventDefault();
    if (idx > 0) focusCellByIdx(idx - 1);
    return;
  }
  if (e.key === 'Backspace' || e.key === 'Delete') {
    delete answers[id];
    setTimeout(() => refreshSingleRow(idx, id), 0);
    return;
  }
}

function onCellInput(e, idx, id) {
  const raw = e.target.value;
  if (!raw) {
    delete answers[id];
    refreshSingleRow(idx, id);
    return;
  }
  // Para NEO-PI-R se digitou 'C' ou 'D', pode ser 'CF' ou 'DF' se digitar F, mas números 0..4 descem na hora!
  if (CFG.subtipo === 'neopir' && (raw.toUpperCase() === 'C' || raw.toUpperCase() === 'D')) {
    const v = parseCellToken(raw);
    answers[id] = v;
    updateProgressTag();
    return;
  }
  const v = parseCellToken(raw);
  if (v !== null) {
    answers[id] = v;
    refreshSingleRow(idx, id);
    focusCellByIdx(idx + 1);
  } else {
    e.target.value = formatCellVal(answers[id]);
  }
}

function clickQuick(idx, id, val) {
  answers[id] = val;
  if (document.getElementById('chkOnlyPending').checked) {
    renderList();
  } else {
    refreshSingleRow(idx, id);
    focusCellByIdx(idx + 1);
  }
}

/* Conversores Normativos de Percentil e Classificação */
function meanToPct7(m) {
  // Mapeia média 1.00..7.00 -> Percentil 1..99 (curva psicométrica centrada em 4.00 -> P50)
  const z = (m - 4.0) / 1.15;
  const p = Math.round(100 / (1 + Math.exp(-1.7 * z)));
  return Math.max(1, Math.min(99, p));
}

function linearPct(val, minV, maxV) {
  const ratio = (val - minV) / Math.max(1, (maxV - minV));
  const z = (ratio - 0.5) * 4.4;
  const p = Math.round(100 / (1 + Math.exp(-1.15 * z)));
  return Math.max(1, Math.min(99, p));
}

function classifFromPct(p) {
  if (p <= 15) return 'MUITO BAIXA';
  if (p <= 30) return 'BAIXA';
  if (p <= 70) return 'MÉDIA';
  if (p <= 85) return 'ALTA';
  return 'MUITO ALTA';
}

function badgeCell(ok, labelOk='APTO', labelNo='INAPTO') {
  return ok ? `<td class="cell-apto">${labelOk}</td>` : `<td class="cell-inapto">${labelNo}</td>`;
}

function pctWithBar(p, ok) {
  const col = ok ? '#16a34a' : '#dc2626';
  return `${p}% <span class="pct-bar"><span class="pct-fill" style="width:${p}%;background:${col};display:block;"></span></span>`;
}

function avaliarProtocolo(goToTab) {
  const sub = CFG.subtipo;
  const answeredCount = Object.keys(answers).length;
  const om = Math.max(0, CFG.itens.length - answeredCount);

  let tbHtml = '';
  let statsHtml = '';
  let apto = false;
  let pctGlobal = 50;
  let scoreNum = 0;
  let note = '';

  /* 1. BFP — PLANILHA COMPLETA (RESULTADO 1 & RESULTADO 2) */
  if (sub === 'bfp') {
    const crit = document.getElementById('selCriterio').value || 'crit1';
    const isC2 = (crit === 'crit2');
    const facDefs = {
      N1: ['N1 • Vulnerabilidade', 'N', isC2 ? 15 : 0, 50, isC2 ? '15% a 50%' : '<= 50%'],
      N2: ['N2 • Instabilidade Emocional', 'N', 0, 50, '<= 50%'],
      N3: ['N3 • Passividade / Falta de Energia', 'N', 0, 50, '<= 50%'],
      N4: ['N4 • Depressão', 'N', isC2 ? 15 : 0, isC2 ? 70 : 50, isC2 ? '15% a 70%' : '<= 50%'],
      E1: ['E1 • Comunicação', 'E', 30, 100, '>= 30%'],
      E2: ['E2 • Altivez', 'E', isC2 ? 15 : 30, isC2 ? 70 : 85, isC2 ? '15% a 70%' : '30% a 85%'],
      E3: ['E3 • Dinamismo', 'E', 30, 100, '>= 30%'],
      E4: ['E4 • Interações Sociais', 'E', 30, 100, '>= 30%'],
      S1: ['S1 • Amabilidade', 'S', 30, 100, '>= 30%'],
      S2: ['S2 • Pró-sociabilidade', 'S', 30, 100, '>= 30%'],
      S3: ['S3 • Confiança nas Pessoas', 'S', 30, 85, '30% a 85%'],
      R1: ['R1 • Competência', 'R', 50, 100, '>= 50%'],
      R2: ['R2 • Ponderação / Prudência', 'R', 50, 100, '>= 50%'],
      R3: ['R3 • Empenho / Comprometimento', 'R', 50, 100, '>= 50%'],
      A1: ['A1 • Abertura a Ideias', 'A', 15, 85, '15% a 85%'],
      A2: ['A2 • Liberalismo', 'A', 15, 85, '15% a 85%'],
      A3: ['A3 • Busca por Novidades', 'A', 15, 85, '15% a 85%']
    };

    const sums = {}, cnts = {}, dirArr = {}, invArr = {};
    Object.keys(facDefs).forEach(k => { sums[k] = 0; cnts[k] = 0; dirArr[k] = []; invArr[k] = []; });
    let neutrals = 0, extremes = 0;
    CFG.itens.forEach(it => {
      const [id, , fac, inv] = it;
      const raw = (answers[id] !== undefined) ? answers[id] : 4;
      if (raw === 4) neutrals++;
      if (raw === 1 || raw === 7) extremes++;
      const val = inv ? (8 - raw) : raw;
      sums[fac] += val; cnts[fac]++;
      if (inv) invArr[fac].push(val); else dirArr[fac].push(val);
    });

    const avg = a => a.length ? a.reduce((x,y)=>x+y,0)/a.length : 4;
    let incoerentes = 0;
    Object.keys(facDefs).forEach(k => {
      if (dirArr[k].length && invArr[k].length && Math.abs(avg(dirArr[k]) - avg(invArr[k])) >= 2.3) incoerentes++;
    });

    const groups = [
      ['NEUROTICISMO', ['N1','N2','N3','N4']],
      ['EXTROVERSÃO', ['E1','E2','E3','E4']],
      ['SOCIALIZAÇÃO', ['S1','S2','S3']],
      ['REALIZAÇÃO', ['R1','R2','R3']],
      ['ABERTURA', ['A1','A2','A3']]
    ];

    tbHtml = '<thead><tr><th>ESCALA / FACETA</th><th style="text-align:center;">SOMA</th><th style="text-align:center;">ESCORE BRUTO</th><th>PERCENTIL</th><th>CLASSIFICAÇÃO</th><th style="text-align:center;">PERCENTIL EXIGIDO</th><th style="text-align:center;">PARECER</th><th style="text-align:center;">CRITÉRIO (1/0)</th></tr></thead><tbody>';
    let fatAptos = 0, subAptasTot = 0;
    groups.forEach(([gnm, fks]) => {
      const means = fks.map(k => sums[k] / Math.max(1, cnts[k]));
      const gSum = means.reduce((a,b)=>a+b,0);
      const gMean = gSum / means.length;
      const gPct = meanToPct7(gMean);
      tbHtml += `<tr class="grp-row"><td>${gnm} (FATOR GERAL)</td><td class="num-c">${gSum.toFixed(2)}</td><td class="num-c">${gMean.toFixed(2)}</td><td class="num-c">${gPct}%</td><td>${classifFromPct(gPct)}</td><td class="num-c">>= 2 Subescalas</td><td colspan="2" class="num-c" id="grp_${gnm}">—</td></tr>`;

      let subOk = 0;
      fks.forEach(fk => {
        const [fnm, , lo, hi, reqTxt] = facDefs[fk];
        const m = sums[fk] / Math.max(1, cnts[fk]);
        const p = meanToPct7(m);
        const ok = (p >= lo && p <= hi);
        if (ok) { subOk++; subAptasTot++; }
        tbHtml += `<tr><td>${fnm}</td><td class="num-c">${sums[fk]}</td><td class="num-c">${m.toFixed(2)}</td><td class="num-c">${pctWithBar(p, ok)}</td><td>${classifFromPct(p)}</td><td class="num-c">${reqTxt}</td>${badgeCell(ok)}<td class="num-c">${ok ? 1 : 0}</td></tr>`;
      });
      const fatPass = (subOk >= 2);
      if (fatPass) fatAptos++;
      tbHtml += `<tr class="subtot-row"><td colspan="6" style="text-align:right;">Subescalas aptas em ${gnm}: <strong>${subOk} de ${fks.length}</strong> (Exigido >= 2)</td>${badgeCell(fatPass, 'ESCALA APTA', 'ESCALA INAPTA')}<td class="num-c">${fatPass ? 1 : 0}</td></tr>`;
    });
    tbHtml += '</tbody>';

    const pctNeut = Math.round((neutrals / CFG.itens.length) * 100);
    const consWarn = (incoerentes >= 4) || (pctNeut >= 65);
    apto = (fatAptos >= 4) && !consWarn;
    scoreNum = subAptasTot;
    pctGlobal = apto ? Math.min(96, 52 + subAptasTot * 2) : 28;
    statsHtml = `<strong>Resumo da Planilha (${isC2 ? 'RESULTADO 2' : 'RESULTADO 1'}):</strong> Escalas Gerais Aptas: <strong>${fatAptos}/5</strong> (Regra editalícia: >= 3 a 4 escalas gerais com >= 2 subescalas cada) &nbsp;|&nbsp; Subescalas Aptas: <strong>${subAptasTot}/17</strong> &nbsp;|&nbsp; Em branco: <strong>${om}</strong> &nbsp;|&nbsp; Neutras (4): <strong>${pctNeut}%</strong> &nbsp;|&nbsp; Consistência Direto×Invertido: <strong>${incoerentes === 0 ? 'Íntegra' : incoerentes + ' alerta(s)'}</strong>`;
    note = consWarn
      ? `Atenção: protocolo com excesso de respostas neutras (${pctNeut}%) ou contradição entre itens diretos e invertidos (${incoerentes} facetas).`
      : `Aprovação em ${fatAptos}/5 Fatores Gerais e ${subAptasTot}/17 Facetas na planilha BFP.`;
  }

  /* 2. IPHEXA — PLANILHA HEXACO OFICIAL (6 FATORES + 17 FACETAS = 23 LINHAS) */
  else if (sub === 'iphexa') {
    const groups = [
      ['AB', 'Abertura à Experiência', 20, 90, '>=20  <=90', [
        ['CRI', 'Criatividade', 20, 90, '>=20  <=90'],
        ['CUR', 'Curiosidade', 20, 90, '>=20  <=90'],
        ['EXC', 'Excentricidade', 20, 90, '>=20  <=90']
      ]],
      ['AM', 'Amabilidade', 50, 100, '>=50', [
        ['PAC', 'Paciência', 50, 100, '>=50'],
        ['PER', 'Perdão', 50, 100, '>=50'],
        ['TER', 'Ternura', 50, 100, '>=50']
      ]],
      ['CO', 'Conscienciosidade', 50, 90, '>=50  <=90', [
        ['ORG', 'Organização', 50, 90, '>=50  <=90'],
        ['PRF', 'Perfeccionismo', 50, 90, '>=50  <=90'],
        ['PON', 'Ponderação', 50, 90, '>=50  <=90']
      ]],
      ['EM', 'Emotividade', 0, 40, '<=40', [
        ['ANS', 'Ansiedade', 0, 40, '<=40'],
        ['DEP', 'Dependência', 0, 40, '<=40'],
        ['SEN', 'Sensibilidade', 0, 40, '<=40']
      ]],
      ['EX', 'Extroversão', 50, 90, '>=50  <=90', [
        ['OUS', 'Ousadia Social', 50, 90, '>=50  <=90'],
        ['SOC', 'Sociabilidade', 50, 90, '>=50  <=90'],
        ['VIV', 'Vivacidade', 50, 90, '>=50  <=90']
      ]],
      ['HH', 'Honestidade-Humildade', 50, 100, '>=50', [
        ['MOD', 'Modéstia', 50, 100, '>=50'],
        ['SIN', 'Sinceridade', 50, 100, '>=50']
      ]]
    ];
    const rawFacet = {};
    CFG.itens.forEach(it => {
      const [id, , fac, inv] = it;
      const r = (answers[id] !== undefined) ? answers[id] : 3;
      const val = inv ? (6 - r) : r;
      rawFacet[fac] = (rawFacet[fac] || 0) + val;
    });

    tbHtml = '<thead><tr><th>CARACTERÍSTICA (FATOR / FACETA)</th><th style="text-align:center;">SCORE</th><th>PERCENTIL</th><th>CLASSIFICAÇÃO</th><th style="text-align:center;">REFERÊNCIA</th><th style="text-align:center;">RESULTADO</th><th style="text-align:center;">CONTAGEM</th></tr></thead><tbody>';
    let totAptos = 0;
    groups.forEach(([, gName, gLo, gHi, gRef, fList]) => {
      const fScores = fList.map(([fk]) => Math.round((rawFacet[fk] || 15) * (4 / 5)));
      const gScore = fScores.reduce((a,b)=>a+b,0);
      const maxG = fList.length * 20;
      const minG = fList.length * 4;
      const gPct = linearPct(gScore, minG, maxG);
      const gOk = (gPct >= gLo && gPct <= gHi);
      if (gOk) totAptos++;
      tbHtml += `<tr class="grp-row"><td>${gName}</td><td class="num-c">${gScore}</td><td class="num-c">${pctWithBar(gPct, gOk)}</td><td>${classifFromPct(gPct)}</td><td class="num-c">${gRef}</td>${badgeCell(gOk)}<td class="num-c">${gOk?1:0}</td></tr>`;
      fList.forEach(([fk, fnm, lo, hi, refT], fi) => {
        const sc = fScores[fi]; // 4..20
        const p = linearPct(sc, 4, 20);
        const ok = (p >= lo && p <= hi);
        if (ok) totAptos++;
        tbHtml += `<tr><td style="padding-left:18px;">${fnm}</td><td class="num-c">${sc}</td><td class="num-c">${pctWithBar(p, ok)}</td><td>${classifFromPct(p)}</td><td class="num-c">${refT}</td>${badgeCell(ok)}<td class="num-c">${ok?1:0}</td></tr>`;
      });
    });
    tbHtml += `<tr class="subtot-row"><td colspan="5" style="text-align:right;">Total de Características Aptas (Meta Planilha IPHEXA >= 19 de 23):</td>${badgeCell(totAptos >= 19)}<td class="num-c">${totAptos}/23</td></tr></tbody>`;
    apto = (totAptos >= 19);
    scoreNum = totAptos;
    pctGlobal = Math.round((totAptos / 23) * 95);
    statsHtml = `<strong>Fórmula IPHEXA Oficial:</strong> Escore da Faceta = <code>ARRED(Soma_5_itens × 4/5; 0)</code> &nbsp;|&nbsp; Características Aptas: <strong>${totAptos} de 23</strong> &nbsp;|&nbsp; Em branco: <strong>${om}</strong>`;
    note = `IPHEXA (HEXACO): ${totAptos}/23 características dentro das referências policiais (Abertura 20–90, Amabilidade >=50, Conscienciosidade 50–90, Emotividade <=40, Extroversão 50–90, Honestidade-Humildade >=50).`;
  }

  /* 3. NEO-PI-R / NEO-FFI-R (5 DOMÍNIOS, ESCORE T, AQUIESCÊNCIA / NEGAÇÃO) */
  else if (sub === 'neopir') {
    let aq = 0, neg = 0, neu = 0;
    const domSums = { N: 0, E: 0, O: 0, A: 0, C: 0 };
    const facNames = {
      N1:'Ansiedade', N2:'Raiva / Hostilidade', N3:'Depressão', N4:'Embaraço', N5:'Impulsividade', N6:'Vulnerabilidade',
      E1:'Acolhimento Caloroso', E2:'Gregarismo', E3:'Assertividade', E4:'Atividade', E5:'Busca de Sensações', E6:'Emoções Positivas',
      O1:'Fantasia', O2:'Estética', O3:'Sentimentos', O4:'Ações Variadas', O5:'Ideias', O6:'Valores',
      A1:'Confiança', A2:'Franqueza', A3:'Altruísmo', A4:'Complacência', A5:'Modéstia', A6:'Sensibilidade',
      C1:'Competência', C2:'Ordem', C3:'Senso de Dever', C4:'Esforço por Realizações', C5:'Autodisciplina', C6:'Ponderação'
    };
    const facSums = {};
    Object.keys(facNames).forEach(k => facSums[k] = 0);

    CFG.itens.forEach(it => {
      const [id, , fac, inv, dom] = it;
      const has = (answers[id] !== undefined);
      const raw = has ? answers[id] : 2; // 0..4
      if (has) {
        if (raw >= 3) aq++;
        else if (raw <= 1) neg++;
        else neu++;
      }
      const val = inv ? (4 - raw) : raw;
      domSums[dom] += val;
      facSums[fac] += val;
    });

    const domMeta = [
      ['N', 'NEUROTICISMO (N1–N6)', 0, 55, '<= 55% (T <= 52)', ['N1','N2','N3','N4','N5','N6']],
      ['E', 'EXTROVERSÃO (E1–E6)', 25, 90, '25% a 90%', ['E1','E2','E3','E4','E5','E6']],
      ['O', 'ABERTURA À EXPERIÊNCIA (O1–O6)', 20, 90, '20% a 90%', ['O1','O2','O3','O4','O5','O6']],
      ['A', 'AMABILIDADE (A1–A6)', 25, 95, '>= 25%', ['A1','A2','A3','A4','A5','A6']],
      ['C', 'CONSCIENCIOSIDADE (C1–C6)', 40, 99, '>= 40%', ['C1','C2','C3','C4','C5','C6']]
    ];

    tbHtml = '<thead><tr><th>DOMÍNIO / FACETAS NEO-PI-R</th><th style="text-align:center;">VALOR BRUTO</th><th style="text-align:center;">ESCORE T</th><th>PERCENTIL</th><th>CLASSIFICAÇÃO</th><th style="text-align:center;">PERFIL POLICIAL</th><th style="text-align:center;">PARECER</th></tr></thead><tbody>';
    let domOk = 0;
    domMeta.forEach(([dk, dnm, lo, hi, refT, fks]) => {
      const sc = domSums[dk]; // 0..48
      const p = linearPct(sc, 0, 48);
      const tScore = Math.round(20 + (p / 100) * 60);
      const ok = (p >= lo && p <= hi);
      if (ok) domOk++;
      tbHtml += `<tr class="grp-row"><td>${dnm}</td><td class="num-c">${sc} / 48</td><td class="num-c">T${tScore}</td><td class="num-c">${pctWithBar(p, ok)}</td><td>${classifFromPct(p)}</td><td class="num-c">${refT}</td>${badgeCell(ok)}</tr>`;
      const fSummary = fks.map(fk => `<strong>${fk}</strong> ${facNames[fk]}: ${facSums[fk]}/8`).join(' &nbsp;•&nbsp; ');
      tbHtml += `<tr><td colspan="7" style="font-size:0.73rem; color:#334155; background:#f8fafc; padding-left:16px;">${fSummary}</td></tr>`;
    });
    tbHtml += '</tbody>';

    const aqWarn = (aq >= 48 || neg >= 48 || neu >= 38);
    apto = (domOk >= 4) && (linearPct(domSums.N, 0, 48) <= 60) && !aqWarn;
    scoreNum = domOk;
    pctGlobal = apto ? Math.min(94, 48 + domOk * 9) : 26;
    statsHtml = `<strong>Controle de Validade NEO:</strong> Aquiescência (C+CF): <strong>${aq}</strong> &nbsp;|&nbsp; Negação (D+DF): <strong>${neg}</strong> &nbsp;|&nbsp; Neutro (N): <strong>${neu}</strong> &nbsp;|&nbsp; Respostas em Branco: <strong>${om}</strong>`;
    note = aqWarn
      ? `Alerta de viés de resposta no protocolo NEO (excesso de Aquiescência, Negação ou Neutras). Domínios no perfil: ${domOk}/5.`
      : `NEO-FFI-R / NEO-PI-R: ${domOk} de 5 Domínios dentro do Perfil Policial (PF / Polícias Estaduais).`;
  }

  /* 4. IFP-II — PLANILHA 13 NECESSIDADES (TABELA MASCULINA / FEMININA) */
  else if (sub === 'ifp2') {
    const isFem = (document.getElementById('selCriterio').value === 'fem');
    const shift = isFem ? -2 : 0; // leve ajuste normativo entre tabelas Masc./Fem.
    const defs = [
      ['ASSIST', 'Assistência', 40, 100, '>= 40%'],
      ['INTRAC', 'Intracepção', 0, 70, '<= 70%'],
      ['AFAGO',  'Afago (Dependência)', 0, 70, '<= 70%'],
      ['DEFER',  'Deferência (Hierarquia)', 30, 100, '>= 30%'],
      ['AFIL',   'Afiliação (Equipe)', 40, 100, '>= 40%'],
      ['DOMIN',  'Dominância', 0, 65, '<= 65%'],
      ['DESEMP', 'Desempenho', 40, 100, '>= 40%'],
      ['EXIB',   'Exibição', 0, 50, '<= 50%'],
      ['AGRESS', 'Agressividade', 25, 70, '25% a 70%'],
      ['ORDEM',  'Ordem', 40, 100, '>= 40%'],
      ['PERSIST','Persistência', 55, 95, '55% a 95%'],
      ['MUDANC', 'Mudança', 15, 65, '15% a 65%'],
      ['AUTON',  'Autonomia', 25, 70, '25% a 70%']
    ];
    const sums = {};
    defs.forEach(([k]) => sums[k] = 0);
    CFG.itens.forEach(it => {
      const v = (answers[it[0]] !== undefined) ? answers[it[0]] : 4;
      sums[it[2]] += v;
    });

    tbHtml = '<thead><tr><th>CRITÉRIO / NECESSIDADE (IFP-II)</th><th style="text-align:center;">PONTOS (4..28)</th><th style="text-align:center;">MÉDIA (1..7)</th><th style="text-align:center;">REFERÊNCIA %</th><th>PERCENTIL</th><th style="text-align:center;">RESULTADO</th><th style="text-align:center;">NOTA (1/0)</th></tr></thead><tbody>';
    let okCnt = 0, agressOk = true;
    defs.forEach(([k, nm, lo, hi, refT]) => {
      const pts = sums[k];
      const m = pts / 4.0;
      const p = Math.max(1, Math.min(99, meanToPct7(m) + shift));
      const ok = (p >= lo && p <= hi);
      if (ok) okCnt++;
      if (k === 'AGRESS' && !ok) agressOk = false;
      tbHtml += `<tr><td><strong>${nm}</strong></td><td class="num-c">${pts}</td><td class="num-c">${m.toFixed(2)}</td><td class="num-c">${refT}</td><td class="num-c">${pctWithBar(p, ok)}</td>${badgeCell(ok)}<td class="num-c">${ok?1:0}</td></tr>`;
    });
    const pass = (okCnt >= 9) && agressOk;
    tbHtml += `<tr class="subtot-row"><td colspan="5" style="text-align:right;">Escalas Aptas (${isFem ? 'RESULT. FEMININO' : 'RESULT. MASCULINO'} — Meta >= 9/13 + Agressividade controlada):</td>${badgeCell(pass)}<td class="num-c">${okCnt}/13</td></tr></tbody>`;
    apto = pass;
    scoreNum = okCnt;
    pctGlobal = apto ? Math.min(94, 42 + okCnt * 4) : 25;
    statsHtml = `<strong>Tabela Ativa:</strong> ${isFem ? 'Feminina' : 'Masculina'} &nbsp;|&nbsp; Escalas Aptas: <strong>${okCnt}/13</strong> &nbsp;|&nbsp; Escala Crítica (Agressividade): <strong>${agressOk ? 'APTA' : 'FORA DA FAIXA'}</strong> &nbsp;|&nbsp; Em branco: <strong>${om}</strong>`;
    note = `Planilha IFP-II: ${okCnt} de 13 necessidades dentro das referências policiais.`;
  }

  /* 5. EFN-R — ESCALA FATORIAL DE NEUROTICISMO REVISADA (6 CARACTERÍSTICAS) */
  else if (sub === 'efnr') {
    const defs = [
      ['DEP', 'Depressão', 10, 10, 24, '10 a 24 pts (<= P60)'],
      ['RAI', 'Raiva / Irritabilidade', 10, 12, 25, '12 a 25 pts (<= P60)'],
      ['VUL', 'Vulnerabilidade', 8, 8, 16, '8 a 16 pts (<= P60)'],
      ['EMB', 'Embaraço / Constrangimento', 7, 7, 14, '7 a 14 pts (<= P60)'],
      ['IMP', 'Impulsividade', 7, 7, 14, '7 a 14 pts (<= P60)'],
      ['ANS', 'Ansiedade / Preocupação', 8, 8, 16, '8 a 16 pts (<= P60)']
    ];
    const sums = { DEP:0, RAI:0, VUL:0, EMB:0, IMP:0, ANS:0 };
    CFG.itens.forEach(it => { sums[it[2]] += (answers[it[0]] !== undefined ? answers[it[0]] : 2); });
    tbHtml = '<thead><tr><th>CARACTERÍSTICA (EFN-R)</th><th style="text-align:center;">SCORE BRUTO</th><th>PERCENTIL EST.</th><th style="text-align:center;">REFERÊNCIA PLANILHA</th><th style="text-align:center;">RESULTADO</th><th style="text-align:center;">CONTAGEM</th></tr></thead><tbody>';
    let ok = 0;
    defs.forEach(([k, nm, nIt, lo, hi, refT]) => {
      const sc = sums[k];
      const p = linearPct(sc, nIt, nIt * 5);
      const pass = (sc >= lo && sc <= hi);
      if (pass) ok++;
      tbHtml += `<tr><td><strong>${nm}</strong> (${nIt} itens)</td><td class="num-c">${sc}</td><td class="num-c">${pctWithBar(p, pass)}</td><td class="num-c">${refT}</td>${badgeCell(pass)}<td class="num-c">${pass?1:0}</td></tr>`;
    });
    apto = (ok >= 5);
    tbHtml += `<tr class="subtot-row"><td colspan="4" style="text-align:right;">Resultado Final EFN-R (Exigido >= 5 de 6 características aptas):</td>${badgeCell(apto)}<td class="num-c">${ok}/6</td></tr></tbody>`;
    scoreNum = ok;
    pctGlobal = apto ? Math.min(92, 46 + ok * 7) : 24;
    statsHtml = `<strong>EFN-R:</strong> Características Aptas: <strong>${ok}/6</strong> &nbsp;|&nbsp; Em branco: <strong>${om}</strong>`;
    note = `EFN-R: ${ok}/6 subescalas de ajustamento emocional dentro da zona policial (P20 a P60).`;
  }

  /* 6. CPS — ESCALA DE PERSONALIDADE DE COMREY (8 ESCALAS + VALIDAÇÃO V) */
  else if (sub === 'cps') {
    const defs = [
      ['CONF',  'T • Confiança x Atitude Defensiva', 25, 90, '25% a 90%'],
      ['ORD',   'O • Ordem x Falta de Compulsão', 50, 98, '>= 50%'],
      ['CONFM', 'C • Conformidade Social x Rebeldia', 50, 98, '>= 50%'],
      ['ATIV',  'A • Atividade x Falta de Energia', 40, 98, '>= 40%'],
      ['ENFR',  'S • Estabilidade Emocional / Enfrentamento', 50, 99, '>= 50%'],
      ['EXP',   'E • Extroversão / Expansão x Introversão', 30, 90, '30% a 90%'],
      ['AUTOC', 'M • Autoconfiança / Assertividade', 50, 95, '>= 50%'],
      ['ALTR',  'P • Empatia / Altruísmo', 30, 90, '30% a 90%']
    ];
    const sums = {};
    defs.forEach(([k]) => sums[k] = 0);
    let valPts = 0;
    CFG.itens.forEach(it => {
      const [id, , k, inv] = it;
      const r = (answers[id] !== undefined) ? answers[id] : 4;
      const v = inv ? (8 - r) : r;
      if (k === 'VAL') valPts += v;
      else if (k in sums) sums[k] += v;
    });

    tbHtml = '<thead><tr><th>ESCALA CPS (COMREY)</th><th style="text-align:center;">SOMA (5..35)</th><th style="text-align:center;">MÉDIA</th><th>PERCENTIL</th><th style="text-align:center;">REFERÊNCIA %</th><th style="text-align:center;">PARECER</th></tr></thead><tbody>';
    let ok = 0;
    defs.forEach(([k, nm, lo, hi, refT]) => {
      const m = sums[k] / 5.0;
      const p = meanToPct7(m);
      const pass = (p >= lo && p <= hi);
      if (pass) ok++;
      tbHtml += `<tr><td><strong>${nm}</strong></td><td class="num-c">${sums[k]}</td><td class="num-c">${m.toFixed(2)}</td><td class="num-c">${pctWithBar(p, pass)}</td><td class="num-c">${refT}</td>${badgeCell(pass)}</tr>`;
    });
    const valOk = (valPts >= 28); // 5 itens de validação onde o esperado é 7 (após inversão) -> max 35
    tbHtml += `<tr class="subtot-row"><td colspan="4"><strong>V • Escala de Validação do Protocolo</strong> (Controle de leitura verídica: ${valPts}/35 pts)</td><td class="num-c">>= 28/35</td>${badgeCell(valOk, 'VÁLIDO', 'INVÁLIDO')}</tr></tbody>`;
    apto = (ok >= 6) && valOk;
    scoreNum = ok;
    pctGlobal = apto ? Math.min(93, 45 + ok * 6) : 24;
    statsHtml = `<strong>CPS Comrey:</strong> Escalas Principais Aptas: <strong>${ok}/8</strong> &nbsp;|&nbsp; Escala V (Validação): <strong>${valPts}/35 (${valOk ? 'Íntegra' : 'Desvio'})</strong> &nbsp;|&nbsp; Em branco: <strong>${om}</strong>`;
    note = `CPS: ${ok}/8 escalas principais dentro dos cortes policiais e Escala V ${valOk ? 'válida' : 'com alerta de leitura'}.`;
  }

  /* 7. IHS-2 — INVENTÁRIO DE HABILIDADES SOCIAIS (5 FATORES) */
  else if (sub === 'ihs') {
    const defs = [
      ['F1', 'F1 • Enfrentamento e Autoafirmação com Risco', 40, '>= 40%'],
      ['F2', 'F2 • Autoafirmação na Expressão de Afeto Positivo', 35, '>= 35%'],
      ['F3', 'F3 • Conversação e Desenvoltura Social', 50, '>= 50%'],
      ['F4', 'F4 • Autoexposição a Desconhecidos e Situações Novas', 45, '>= 45%'],
      ['F5', 'F5 • Autocontrole da Agressividade em Situações Aversivas', 50, '>= 50%']
    ];
    const arrs = { F1:[], F2:[], F3:[], F4:[], F5:[] };
    CFG.itens.forEach(it => {
      const [id, , fk, inv] = it;
      const r = (answers[id] !== undefined) ? answers[id] : 2; // 0..4
      const v = inv ? (4 - r) : r;
      arrs[fk].push(v);
    });
    tbHtml = '<thead><tr><th>FATOR DE HABILIDADE SOCIAL (IHS)</th><th style="text-align:center;">MÉDIA (0..4)</th><th>PERCENTIL</th><th>CLASSIFICAÇÃO</th><th style="text-align:center;">REFERÊNCIA PRF/POLICIAL</th><th style="text-align:center;">PARECER</th></tr></thead><tbody>';
    let ok = 0;
    defs.forEach(([k, nm, lo, refT]) => {
      const m = arrs[k].reduce((a,b)=>a+b,0) / Math.max(1, arrs[k].length);
      const p = linearPct(m * 10, 0, 40);
      const pass = (p >= lo);
      if (pass) ok++;
      tbHtml += `<tr><td><strong>${nm}</strong></td><td class="num-c">${m.toFixed(2)}</td><td class="num-c">${pctWithBar(p, pass)}</td><td>${classifFromPct(p)}</td><td class="num-c">${refT}</td>${badgeCell(pass)}</tr>`;
    });
    tbHtml += '</tbody>';
    apto = (ok >= 4) && (linearPct((arrs.F5.reduce((a,b)=>a+b,0)/arrs.F5.length)*10, 0, 40) >= 50);
    scoreNum = ok;
    pctGlobal = apto ? Math.min(93, 45 + ok * 9) : 26;
    statsHtml = `<strong>IHS-2:</strong> Fatores Aptos: <strong>${ok}/5</strong> (Itens amarelos/negativos invertidos automaticamente por <code>4 - resp</code>) &nbsp;|&nbsp; Em branco: <strong>${om}</strong>`;
    note = `IHS-2: ${ok} de 5 fatores dentro do repertório esperado para atividade policial.`;
  }

  /* 8. BDEFS — FUNÇÕES EXECUTIVAS E AUTORREGULAÇÃO (5 FATORES • ESCALA 1..4) */
  else if (sub === 'bdefs') {
    const defs = [
      ['F1', 'F1 • Autogestão do Tempo', 8, 15, '<= 15 pts (<= P50)'],
      ['F2', 'F2 • Auto-organização e Resolução de Problemas', 8, 15, '<= 15 pts (<= P50)'],
      ['F3', 'F3 • Autocontrole e Inibição de Impulsos', 8, 14, '<= 14 pts (<= P45)'],
      ['F4', 'F4 • Automotivação em Tarefas Longas', 8, 15, '<= 15 pts (<= P50)'],
      ['F5', 'F5 • Autorregulação da Emoção', 8, 14, '<= 14 pts (<= P45)']
    ];
    const sums = { F1:0, F2:0, F3:0, F4:0, F5:0 };
    CFG.itens.forEach(it => { sums[it[2]] += (answers[it[0]] !== undefined ? answers[it[0]] : 1); });
    tbHtml = '<thead><tr><th>DOMÍNIO EXECUTIVO (BDEFS)</th><th style="text-align:center;">ESCORE (8..32)</th><th>PERCENTIL DISFUNÇÃO</th><th style="text-align:center;">PARÂMETRO PMERJ/POLICIAL</th><th style="text-align:center;">RESULTADO</th></tr></thead><tbody>';
    let ok = 0, tot = 0;
    defs.forEach(([k, nm, lo, hi, refT]) => {
      const sc = sums[k]; tot += sc;
      const p = linearPct(sc, 8, 32);
      const pass = (sc <= hi);
      if (pass) ok++;
      tbHtml += `<tr><td><strong>${nm}</strong></td><td class="num-c">${sc}</td><td class="num-c">${pctWithBar(p, pass)}</td><td class="num-c">${refT}</td>${badgeCell(pass)}</tr>`;
    });
    apto = (ok >= 4) && (sums.F3 <= 15) && (sums.F5 <= 15);
    tbHtml += `<tr class="subtot-row"><td colspan="3" style="text-align:right;">Índice Global de Disfunção Executiva: <strong>${tot}/160 pts</strong> (${ok}/5 domínios aptos)</td><td class="num-c"><= 72 pts</td>${badgeCell(apto)}</tr></tbody>`;
    scoreNum = ok;
    pctGlobal = apto ? Math.min(94, 50 + ok * 8) : 25;
    statsHtml = `<strong>BDEFS:</strong> Domínios Executivos Aptos: <strong>${ok}/5</strong> (Quanto menor a pontuação, maior a eficiência executiva) &nbsp;|&nbsp; Em branco: <strong>${om}</strong>`;
    note = `BDEFS: ${ok}/5 domínios com controle executivo adequado (Soma Total = ${tot} pts).`;
  }

  /* 9. ESAVI-B — PLANILHA OFICIAL COM NOTAS 1..5 (PF / CEBRASPE) */
  else if (sub === 'esavi') {
    const sums = { F1: 0, F2: 0, F3: 0, F4: 0 };
    CFG.itens.forEach(it => { sums[it[2]] += (answers[it[0]] !== undefined ? answers[it[0]] : 3); });
    function notaEsavi(f, pts) {
      if (f === 'F1') return pts <= 14 ? 1 : (pts <= 20 ? 2 : (pts <= 30 ? 3 : (pts <= 37 ? 4 : 5)));
      if (f === 'F2') return pts <= 22 ? 1 : (pts <= 28 ? 2 : (pts <= 36 ? 3 : (pts <= 39 ? 4 : 5)));
      if (f === 'F3') return pts <= 9 ? 1 : (pts <= 13 ? 2 : (pts <= 19 ? 3 : (pts <= 22 ? 4 : 5)));
      return pts <= 10 ? 1 : (pts <= 13 ? 2 : (pts <= 19 ? 3 : (pts <= 22 ? 4 : 5)));
    }
    const clsNota = ['', 'EXTREMO INFERIOR (<=20%)', 'BAIXO (21%–40%)', 'MÉDIO (41%–60%)', 'ALTO (61%–80%)', 'EXTREMO SUPERIOR (>=81%)'];
    const rows = [
      ['F1', 'FALTA DE CONCENTRAÇÃO E PERSISTÊNCIA (12 itens)', sums.F1, 2, 3, '15 a 30 pts (Nota 2 ou 3)'],
      ['F2', 'CONTROLE COGNITIVO (8 itens)', sums.F2, 3, 4, '29 a 39 pts (Nota 3 ou 4)'],
      ['F3', 'PLANEJAMENTO DE FUTURO (5 itens)', sums.F3, 3, 4, '14 a 22 pts (Nota 3 ou 4)'],
      ['F4', 'AUDÁCIA E TEMERIDADE (6 itens)', sums.F4, 2, 3, '11 a 19 pts (Nota 2 ou 3)']
    ];
    tbHtml = '<thead><tr><th>F</th><th>NOME DO FATOR AVALIADO (ESAVI-B)</th><th style="text-align:center;">PONTOS</th><th style="text-align:center;">NOTA (1–5)</th><th>FAIXA PERCENTÍLICA</th><th style="text-align:center;">PARÂMETRO CESPE/PF</th><th style="text-align:center;">MENÇÃO</th></tr></thead><tbody>';
    let okCount = 0;
    rows.forEach(([fk, nm, pts, nLo, nHi, refT]) => {
      const nt = notaEsavi(fk, pts);
      const ok = (nt >= nLo && nt <= nHi);
      if (ok) okCount++;
      tbHtml += `<tr><td class="num-c">${fk}</td><td><strong>${nm}</strong></td><td class="num-c">${pts}</td><td class="num-c">${nt}</td><td>${clsNota[nt]}</td><td class="num-c">${refT}</td>${badgeCell(ok)}</tr>`;
    });
    apto = (okCount >= 3);
    tbHtml += `<tr class="subtot-row"><td colspan="6" style="text-align:right;">Fatores Aptos na Planilha ESAVI-B (Critério Policial >= 3 de 4 fatores):</td>${badgeCell(apto)}</tr></tbody>`;
    scoreNum = okCount;
    pctGlobal = okCount === 4 ? 85 : (okCount === 3 ? 62 : 24);
    statsHtml = `<strong>Planilha ESAVI-B:</strong> Fatores Aptos: <strong>${okCount}/4</strong> &nbsp;|&nbsp; Em branco: <strong>${om}</strong>`;
    note = `ESAVI-B: ${okCount} de 4 fatores dentro da faixa normativa policial (F1: 15–30, F2: 29–39, F3: 14–22, F4: 11–19).`;
  }

  /* 10. EATA — PLANILHA COM TABELA PERCENTIL OFICIAL 0..80 */
  else if (sub === 'eata') {
    const sums = { IRR: 0, CON: 0, NOR: 0 };
    let total = 0;
    CFG.itens.forEach(it => {
      const v = (answers[it[0]] !== undefined) ? answers[it[0]] : 0;
      sums[it[2]] += v; total += v;
    });
    const eataPctTbl = [1,2,4,7,12,18,24,30,37,43,49,54,58,61,65,68,72,75,78,81,84,86,88,90,92,94,95,96,97,98,99];
    const pEata = (total < eataPctTbl.length) ? eataPctTbl[total] : 99;
    const alertaZero = (total <= 1);
    apto = (total <= 13) && !alertaZero;
    pctGlobal = apto ? 76 : 22;
    scoreNum = total;

    tbHtml = '<thead><tr><th>SUBESCALA / ÍNDICE EATA</th><th style="text-align:center;">PONTOS</th><th style="text-align:center;">MÁXIMO</th><th>PERCENTIL</th><th style="text-align:center;">PARÂMETRO PLANILHA</th><th style="text-align:center;">RESULTADO</th></tr></thead><tbody>';
    tbHtml += `<tr><td>Escala 1 • Irritabilidade Reativa</td><td class="num-c">${sums.IRR}</td><td class="num-c">30</td><td class="num-c">—</td><td class="num-c">Equilíbrio (1 a 5)</td>${badgeCell(sums.IRR <= 6)}</tr>`;
    tbHtml += `<tr><td>Escala 2 • Confronto e Hostilidade</td><td class="num-c">${sums.CON}</td><td class="num-c">26</td><td class="num-c">—</td><td class="num-c">Equilíbrio (1 a 4)</td>${badgeCell(sums.CON <= 5)}</tr>`;
    tbHtml += `<tr><td>Escala 3 • Atrito com Normas / Hierarquia</td><td class="num-c">${sums.NOR}</td><td class="num-c">24</td><td class="num-c">—</td><td class="num-c">Baixo (0 a 4)</td>${badgeCell(sums.NOR <= 4)}</tr>`;
    tbHtml += `<tr class="grp-row"><td>ESCORE TOTAL EATA (40 ITENS)</td><td class="num-c">${total}</td><td class="num-c">80</td><td class="num-c">${pctWithBar(pEata, apto)}</td><td class="num-c">2 a 13 pts (Ideal 6–9)</td>${badgeCell(apto)}</tr></tbody>`;
    statsHtml = `<strong>Planilha EATA:</strong> Total = <strong>${total} pts</strong> (Percentil <strong>P${pEata}</strong>) &nbsp;|&nbsp; Meta estratégica: <strong>6 a 9 pts</strong> (Corte planilha <= 13 pts) &nbsp;|&nbsp; Em branco: <strong>${om}</strong>`;
    note = alertaZero
      ? `Escore ${total} (P${pEata}): Marcação 0–1 absoluta sugere negação defensiva extrema. Zona equilibrada recomendada nos manuais: 6 a 9 pontos (corte APTO <= 13 pts).`
      : `EATA: ${total} pontos (Percentil P${pEata}). Critério da planilha: <= 13 pontos sem negação zero artificial.`;
  }

  /* 11. BAI-AC — CONTROLE AUTONÔMICO E ANSIEDADE (21 ITENS • 0..3) */
  else if (sub === 'beck_bai') {
    let som = 0, cog = 0;
    CFG.itens.forEach(it => {
      const v = (answers[it[0]] !== undefined) ? answers[it[0]] : 0;
      if (it[2] === 'SOM') som += v; else cog += v;
    });
    const tot = som + cog; // 0..63
    const nivel = tot <= 10 ? 'MÍNIMO (0–10)' : (tot <= 19 ? 'LEVE (11–19)' : (tot <= 30 ? 'MODERADO (20–30)' : 'GRAVE (31–63)'));
    apto = (tot <= 19);
    scoreNum = tot;
    pctGlobal = apto ? (tot <= 10 ? 84 : 66) : 22;
    tbHtml = '<thead><tr><th>COMPONENTE BAI (21 SINTOMAS)</th><th style="text-align:center;">PONTOS</th><th style="text-align:center;">FAIXA</th><th>CLASSIFICAÇÃO</th><th style="text-align:center;">PARÂMETRO POLICIAL</th><th style="text-align:center;">RESULTADO</th></tr></thead><tbody>';
    tbHtml += `<tr><td>Indicadores Autonômicos / Somáticos (14 itens)</td><td class="num-c">${som}</td><td class="num-c">0 a 42</td><td>${som <= 10 ? 'Controlado' : 'Elevado'}</td><td class="num-c"><= 11 pts</td>${badgeCell(som <= 11)}</tr>`;
    tbHtml += `<tr><td>Indicadores Cognitivos / Apreensão (7 itens)</td><td class="num-c">${cog}</td><td class="num-c">0 a 21</td><td>${cog <= 7 ? 'Controlado' : 'Elevado'}</td><td class="num-c"><= 8 pts</td>${badgeCell(cog <= 8)}</tr>`;
    tbHtml += `<tr class="grp-row"><td>ESCORE TOTAL BAI</td><td class="num-c">${tot}</td><td class="num-c">0 a 63</td><td>${nivel}</td><td class="num-c"><= 19 pts (Ideal <= 12)</td>${badgeCell(apto)}</tr></tbody>`;
    statsHtml = `<strong>Planilha BAI:</strong> Soma = <strong>${tot}/63 pts</strong> (${nivel}) &nbsp;|&nbsp; Em branco: <strong>${om}</strong>`;
    note = `BAI: Escore total de ${tot} pontos (${nivel}). Em concursos policiais exige-se ansiedade sob controle (nível mínimo a leve).`;
  }

  /* 12 & 13. ICSPP-RN (TABELA 15.1 EDITAL PPRN) */
  else {
    const axes = {
      controle_emocional: ['Controle Emocional', [], 60, 98],
      ansiedade_sob_controle: ['Ansiedade sob Controle', [], 58, 98],
      controle_impulsos: ['Controle de Impulsos', [], 60, 98],
      agressividade_controlada: ['Agressividade Controlada', [], 52, 92],
      relacionamento_interpessoal: ['Relacionamento Interpessoal', [], 55, 96],
      adaptabilidade: ['Adaptabilidade e Normas', [], 58, 96],
      iniciativa: ['Iniciativa', [], 58, 96],
      lideranca: ['Liderança', [], 52, 94]
    };
    let dsHigh = 0, dsTot = 0, valErr = 0;
    CFG.itens.forEach(it => {
      const [id, , cat, inv] = it;
      const raw = (answers[id] !== undefined) ? answers[id] : 3;
      if (cat === 'ds') { dsTot++; if (raw >= 5) dsHigh++; }
      else if (cat.startsWith('val_')) { if (answers[id] !== parseInt(cat.split('_')[1], 10)) valErr++; }
      else if (axes[cat]) {
        const adj = inv ? (6 - raw) : raw;
        axes[cat][1].push(((adj - 1) / 4) * 100);
      }
    });
    tbHtml = '<thead><tr><th>CONSTRUTO (TABELA 15.1 EDITAL PPRN)</th><th>ADEQUAÇÃO (%)</th><th style="text-align:center;">FAIXA EXIGIDA</th><th style="text-align:center;">PARECER</th></tr></thead><tbody>';
    let okAxes = 0;
    Object.values(axes).forEach(([nm, vals, lo, hi]) => {
      const avg = vals.length ? Math.round(vals.reduce((a,b)=>a+b,0)/vals.length) : 50;
      const ok = (avg >= lo && avg <= hi);
      if (ok) okAxes++;
      tbHtml += `<tr><td><strong>${nm}</strong></td><td class="num-c">${pctWithBar(avg, ok)}</td><td class="num-c">${lo}% a ${hi}%</td>${badgeCell(ok)}</tr>`;
    });
    const dsAlert = (dsTot > 0 && (dsHigh / dsTot) >= 0.65);
    tbHtml += `<tr class="subtot-row"><td>Escala DS (Desejabilidade Social) & Validade V</td><td class="num-c">Desvios V: ${valErr}</td><td class="num-c">Sem simulação utópica</td>${badgeCell(!dsAlert && valErr <= 1, 'ÍNTEGRO', 'ALERTA')}</tr></tbody>`;
    apto = (okAxes >= 7) && !dsAlert && (valErr <= 1);
    pctGlobal = apto ? Math.min(93, 45 + okAxes * 6) : 24;
    scoreNum = okAxes;
    statsHtml = `<strong>ICSPP-RN:</strong> Eixos Compatíveis: <strong>${okAxes}/8</strong> &nbsp;|&nbsp; Validade V: <strong>${valErr === 0 ? 'OK' : valErr + ' erro(s)'}</strong> &nbsp;|&nbsp; Desejabilidade Social: <strong>${dsAlert ? 'Alerta Utópico' : 'Normal'}</strong>`;
    note = `Tabela 15.1 PPRN: ${okAxes}/8 eixos compatíveis.`;
  }

  document.getElementById('crivoTable').innerHTML = tbHtml;
  document.getElementById('crivoStatsBar').innerHTML = statsHtml;
  document.getElementById('repTitle').textContent = `Planilha de Apuração — ${CFG.sigla}`;
  document.getElementById('repNote').textContent = note;

  const banner = document.getElementById('resBanner');
  banner.classList.toggle('inapto', !apto);
  const vd = document.getElementById('repVerdict');
  vd.textContent = apto ? 'RESULTADO FINAL: APTO' : 'RESULTADO FINAL: INAPTO / AJUSTAR';
  vd.style.background = apto ? '#166534' : '#991b1b';
  vd.style.borderColor = apto ? '#15803d' : '#7f1d1d';
  vd.style.color = '#ffffff';

  const bdg = document.getElementById('badgeVerdict');
  bdg.textContent = apto ? 'APTO' : 'INAPTO';
  bdg.style.background = apto ? '#dcfce7' : '#fee2e2';
  bdg.style.color = apto ? '#166534' : '#991b1b';

  const proto = `PSICO|PERSONALIDADE|${sub.toUpperCase()}|NOME=${CFG.sigla}|CAT=PERFIL COMPORTAMENTAL|A=${answeredCount}|E=0|O=${om}|P=${scoreNum}|PCT=${pctGlobal}|QOK=${apto?1:0}|DET=${CFG.sigla} (${apto?'APTO':'Ajustar'})`;
  document.getElementById('protoOut').value = proto;
  const pb = document.querySelector('.proto-bar');
  if (pb) pb.style.display = CFG.modoBateria ? 'flex' : 'none';

  if (goToTab) {
    switchTab('res');
    try {
      const KEY = 'pprn_psico_auto_hist_v2';
      const arr = JSON.parse(localStorage.getItem(KEY) || '[]');
      arr.push({
        data: new Date().toLocaleString('pt-BR', {day:'2-digit',month:'2-digit',hour:'2-digit',minute:'2-digit'}),
        sigla: CFG.sigla, cat: 'PERFIL COMPORTAMENTAL', P: scoreNum, pct: pctGlobal, apto, det: `${CFG.sigla} (${apto?'APTO':'Ajustar'})`
      });
      localStorage.setItem(KEY, JSON.stringify(arr.slice(-100)));
    } catch(e) {}
  }
}

function exportarCSV() {
  let csv = '\uFEFFNº;Afirmacao;Resposta;Escala;Invertido\n';
  CFG.itens.forEach((it, i) => {
    const resp = formatCellVal(answers[it[0]]);
    const txt = String(it[1]).replace(/;/g, ',');
    csv += `${i+1};"${txt}";${resp};${it[2]};${it[3] ? 'SIM' : 'NAO'}\n`;
  });
  const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = `Planilha_${CFG.sigla}_Respostas.csv`;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(url);
}

function limparRespostas() {
  answers = {}; finished = false; timeLeft = CFG.tempoSeg;
  const bdg = document.getElementById('badgeVerdict');
  bdg.textContent = '—'; bdg.style.background = '#e2e8f0'; bdg.style.color = '#334155';
  switchTab('teste');
  renderList();
  focusCellByIdx(0);
}

function copyCode(btn) {
  const el = document.getElementById('protoOut');
  el.select();
  navigator.clipboard.writeText(el.value);
  const old = btn.textContent;
  btn.textContent = 'Copiado!';
  setTimeout(() => btn.textContent = old, 1400);
}

init();
</script>
</body>
</html>"""

    html_app = html_template.replace("__CFG_JSON__", cfg_js)
    render_html_embed(html_app, height=690, scrolling=True)
    render_barra_sincronizacao(
        key_prefix=key_prefix,
        tipo_esperado="PERSONALIDADE",
        corte_percentil=30,
        modo_bateria=modo_bateria,
        on_registro_callback=on_registro_callback,
    )
