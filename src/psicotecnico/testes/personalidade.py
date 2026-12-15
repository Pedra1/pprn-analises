"""
Estação HTML5 / JS para Escalas Comportamentais, Impulsividade, Agressividade e Perfil:
1. ESAVI-B — Avaliação de Impulsividade (31 itens, Likert 1..5, 4 fatores:
   Concentração e Persistência, Controle Cognitivo, Planejamento de Futuro, Audácia e Temeridade)
2. EATA — Avaliação de Tendência à Agressividade e Conduta (40 itens, Escala 0..2,
   3 subescalas + percentil normativo com corte policial < P60 e alerta de negação extrema)
3. ICSPP-RN — Inventário Multiparamétrico Policial Penal (66 ou 36 itens cobrindo os
   8 construtos comportamentais da Tabela 15.1 + Escalas de Validade, Desejabilidade Social e Consistência).
"""

import json
import streamlit.components.v1 as components

from src.psicotecnico.testes.atencao_html import render_barra_sincronizacao


SUBTIPOS_PERSONALIDADE = {
    "esavi": {
        "nome": "ESAVI-B — Escala de Avaliação de Impulsividade (4 Fatores)",
        "sigla": "ESAVI-B",
        "qtd_padrao": 31,
        "tempo_padrao": 900,
        "descricao": (
            "31 afirmações avaliadas de 1 (Nunca) a 5 (Sempre) distribuídas nos 4 fatores de "
            "regulação comportamental: Concentração/Persistência, Controle Cognitivo, Planejamento "
            "de Futuro e Audácia/Temeridade."
        ),
    },
    "eata": {
        "nome": "EATA — Escala de Tendência à Agressividade e Autocontrole",
        "sigla": "EATA",
        "qtd_padrao": 40,
        "tempo_padrao": 900,
        "descricao": (
            "40 itens pontuados em 0 (Nunca ou raramente), 1 (Às vezes) e 2 (Muito frequentemente), "
            "aferindo Irritabilidade, Confronto Reativo e Acatamento de Normas (Item 15.10.1-III)."
        ),
    },
    "completo_66": {
        "nome": "ICSPP-RN — Inventário Multiparamétrico Policial Penal (Completo)",
        "sigla": "ICSPP-66",
        "qtd_padrao": 66,
        "tempo_padrao": 1200,
        "descricao": (
            "66 afirmações cobrindo integralmente os 8 eixos de personalidade da Tabela 15.1 do Edital "
            "PPRN, acrescido de Escalas de Validade (V), Desejabilidade Social (DS) e Consistência (IC)."
        ),
    },
    "compacto_36": {
        "nome": "ICSPP-RN — Inventário Policial Penal (Versão Compacta)",
        "sigla": "ICSPP-36",
        "qtd_padrao": 36,
        "tempo_padrao": 720,
        "descricao": (
            "36 itens essenciais mapeados na Tabela 15.1 do Edital PPRN com verificação de "
            "Desejabilidade Social e Consistência Interna."
        ),
    },
}


# 1. ESAVI-B (31 itens: [id, texto, fator])
# F1: Falta de Concentração e Persistência (12 itens — meta adequada: 15 a 30)
# F2: Controle Cognitivo (8 itens — meta adequada: 29 a 39)
# F3: Planejamento de Futuro (5 itens — meta adequada: 14 a 22)
# F4: Audácia e Temeridade (6 itens — meta adequada: 11 a 19)
ITENS_ESAVI = [
    [1, "Tenho dificuldade de manter a atenção até o fim em leituras longas e técnicas.", "F1"],
    [2, "Analiso cuidadosamente os prós e contras antes de tomar uma decisão importante.", "F2"],
    [3, "Costumo organizar minhas metas financeiras e profissionais com anos de antecedência.", "F3"],
    [4, "Sinto atração por atividades de alto risco físico mesmo sem treinamento específico.", "F4"],
    [5, "Deixo tarefas repetitivas pela metade quando perco o entusiasmo inicial.", "F1"],
    [6, "Penso nas consequências futuras antes de emitir uma opinião em momento tenso.", "F2"],
    [7, "Distraio-me com facilidade quando há conversas paralelas ao meu redor.", "F1"],
    [8, "Prefiro planejar cada etapa de uma viagem ou projeto a decidir tudo na hora.", "F3"],
    [9, "Aceito desafios perigosos no calor do momento apenas pela adrenalina.", "F4"],
    [10, "Mesmo sob pressão, reviso detalhes técnicos antes de concluir um procedimento.", "F2"],
    [11, "Mudo de atividade várias vezes ao dia sem concluir o que havia começado.", "F1"],
    [12, "Avalio se minhas escolhas de hoje sustentam minha estabilidade daqui a cinco anos.", "F3"],
    [13, "Esqueço compromissos rotineiros quando não anoto imediatamente.", "F1"],
    [14, "Consigo frear uma resposta ríspida e escolher palavras técnicas adequadas.", "F2"],
    [15, "Gosto de testar meus limites assumindo riscos que a maioria das pessoas evita.", "F4"],
    [16, "Canso-me rapidamente de procedimentos que exigem conferência minuciosa.", "F1"],
    [17, "Verifico todas as informações disponíveis antes de formar um juízo definitivo.", "F2"],
    [18, "Reservo parte do meu tempo atual para preparar etapas futuras da carreira.", "F3"],
    [19, "Perco o fio do raciocínio quando preciso aguardar em ambientes monótonos.", "F1"],
    [20, "Em situações incertas, costumo agir primeiro e avaliar os riscos depois.", "F4"],
    [21, "Reflito com calma sobre alternativas possíveis diante de um problema inesperado.", "F2"],
    [22, "Procrastino obrigações burocráticas até o último prazo disponível.", "F1"],
    [23, "Tenho clareza sobre os passos necessários para alcançar meus objetivos de longo prazo.", "F3"],
    [24, "Assumo manobras ou atalhos arriscados quando estou com pressa.", "F4"],
    [25, "Tenho dificuldade de retomar a concentração após uma interrupção breve.", "F1"],
    [26, "Pondero o impacto institucional de cada atitude antes de executá-la.", "F2"],
    [27, "Abandono planos pessoais assim que surgem os primeiros obstáculos demorados.", "F1"],
    [28, "Exponho-me a situações fisicamente imprevisíveis sem receio das consequências.", "F4"],
    [29, "Mantenho o autocontrole cognitivo mesmo quando tentam apressar minha decisão.", "F2"],
    [30, "Erros por desatenção acontecem comigo quando realizo tarefas padronizadas.", "F1"],
    [31, "Cometo falhas simples por querer terminar uma tarefa rápido demais.", "F1"],
]

# 2. EATA (40 itens pontuados 0, 1 ou 2: [id, texto, subescala])
# Subescalas: IRR (Irritabilidade Reativa), CON (Confronto / Domínio Hostil), NOR (Atrito c/ Normas)
ITENS_EATA = [
    [1, "Fico irritado quando alguém demora demais para entender uma explicação simples.", "IRR"],
    [2, "Quando sou contrariado injustamente, elevo o tom de voz para impor respeito.", "CON"],
    [3, "Considero algumas regras formais excessivas e prefiro resolvê-las do meu jeito.", "NOR"],
    [4, "Sinto impaciência intensa em filas ou esperas prolongadas.", "IRR"],
    [5, "Se alguém fala comigo de modo áspero, respondo na mesma moeda imediatamente.", "CON"],
    [6, "Tenho dificuldade em aceitar ordens de superiores com os quais não concordo.", "NOR"],
    [7, "Pequenos barulhos repetitivos ao meu redor me tiram do sério.", "IRR"],
    [8, "Em discussões de grupo, busco vencer o argumento custe o que custar.", "CON"],
    [9, "Já ignorei protocolos secundários quando achei que atrasavam o serviço.", "NOR"],
    [10, "Fico mal-humorado pelo resto do dia quando meus planos sofrem atraso.", "IRR"],
    [11, "Acredito que demonstrar dureza intimidadora evita que abusem da minha boa vontade.", "CON"],
    [12, "Questiono abertamente instruções hierárquicas na frente de colegas.", "NOR"],
    [13, "Sinto tensão muscular ou vontade de bater na mesa quando algo dá errado.", "IRR"],
    [14, "Tenho facilidade de entrar em atrito verbal com pessoas teimosas.", "CON"],
    [15, "Cumprir horários rígidos todos os dias me causa forte desconforto.", "NOR"],
    [16, "Perco a calma quando preciso repetir a mesma orientação várias vezes.", "IRR"],
    [17, "Guardo ressentimento de pessoas que já me prejudicaram no trabalho.", "CON"],
    [18, "Acho aceitável flexibilizar normas internas para ajudar um colega próximo.", "NOR"],
    [19, "Reajo com ironia ou sarcasmo quando escuto comentários sem sentido.", "CON"],
    [20, "Mudanças repentinas na rotina despertam irritação imediata em mim.", "IRR"],
    [21, "Prefiro intimidar um oponente logo no início a tentar negociar com calma.", "CON"],
    [22, "Sinto-me incomodado quando fiscalizam detalhadamente o meu trabalho.", "NOR"],
    [23, "Explodo verbalmente após acumular pequenas frustrações seguidas.", "IRR"],
    [24, "Costumo interromper de forma firme quem está falando devagar demais.", "IRR"],
    [25, "Quando percebo má-fé em alguém, faço questão de confrontar na hora.", "CON"],
    [26, "Considero a disciplina institucional rígida um obstáculo à iniciativa pessoal.", "NOR"],
    [27, "Fico impaciente com colegas que seguem cada detalhe do manual ao pé da letra.", "NOR"],
    [28, "Sinto raiva intensa no trânsito quando outro motorista comete uma imprudência.", "IRR"],
    [29, "Uso postura física intimidadora para encerrar discussões rapidamente.", "CON"],
    [30, "Tenho dificuldade de perdoar falhas operacionais de integrantes da equipe.", "IRR"],
    [31, "Discuto com facilidade quando tentam corrigir minha forma de trabalhar.", "NOR"],
    [32, "Em momentos de estresse, acabo descontando a tensão nas pessoas próximas.", "IRR"],
    [33, "Penso que quem cede em uma negociação demonstra fraqueza.", "CON"],
    [34, "Desrespeito limites burocráticos quando tenho certeza de estar com a razão.", "NOR"],
    [35, "Fico profundamente irritado quando interrompem meu descanso.", "IRR"],
    [36, "Sinto impulso de revidar imediatamente qualquer provocação verbal.", "CON"],
    [37, "Costumo criticar decisões da chefia nos bastidores da equipe.", "NOR"],
    [38, "Perco a tolerância rapidamente com pessoas indecisas.", "IRR"],
    [39, "Prefiro impor minha decisão a buscar consenso demorado no grupo.", "CON"],
    [40, "Sinto desconforto ao ter que prestar contas formais de cada etapa executada.", "NOR"],
]

# 3. ICSPP-RN (Importa a matriz de itens situacionais já mapeados na Tabela 15.1)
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
    # Escala DS (Desejabilidade Social — 6 itens: marcar 5 em todos acusa simulação utópica)
    [57, "Jamais, em toda a minha vida, senti qualquer cansaço ou leve irritação.", "ds", 0, 1],
    [58, "Nunca cometi sequer um pequeno erro ou esquecimento desde a infância.", "ds", 0, 1],
    [59, "Gosto profundamente e na mesma medida de absolutamente todas as pessoas que conheci.", "ds", 0, 1],
    [60, "Nunca deixei para o dia seguinte uma tarefa doméstica simples.", "ds", 0, 1],
    [61, "Em nenhuma ocasião da vida tive qualquer dúvida antes de escolher algo.", "ds", 0, 0],
    [62, "Jamais fiquei levemente chateado com um atraso no trânsito.", "ds", 0, 0],
    # Escala V (Validade de Leitura — 4 itens)
    [63, "Para confirmar leitura atenta deste protocolo, assinale a opção 2 neste item.", "val_2", 0, 1],
    [64, "Item de verificação técnica: marque exatamente a opção 4 nesta linha.", "val_4", 0, 1],
    [65, "Controle de atenção: selecione a opção 1 para prosseguir regularmente.", "val_1", 0, 0],
    [66, "Verificação final de leitura: assinale a opção 5 neste item.", "val_5", 0, 0],
]


def render_simulador_personalidade(
    subtipo: str = "completo_66",
    qtd_itens: int = 66,
    tempo_seg: int = 1200,
    key_prefix: str = "pers_solo",
    modo_bateria: bool = False,
    on_registro_callback=None,
):
    """Renderiza a estação HTML5/JS para ESAVI-B, EATA ou ICSPP-RN."""
    if subtipo == "custom":
        subtipo = "compacto_36" if qtd_itens <= 36 else "completo_66"
    if subtipo not in SUBTIPOS_PERSONALIDADE:
        subtipo = "compacto_36" if qtd_itens == 36 else "completo_66"

    info = SUBTIPOS_PERSONALIDADE[subtipo]
    if subtipo == "esavi":
        itens_payload = ITENS_ESAVI
    elif subtipo == "eata":
        itens_payload = ITENS_EATA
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
    }, ensure_ascii=False)

    html_template = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<style>
  * { box-sizing: border-box; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }
  body { margin: 0; padding: 4px; background: #f8fafc; color: #0f172a; }
  .ws { background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; overflow: hidden; }
  .cmd-bar {
    background: #0f172a; color: #f8fafc; padding: 10px 14px;
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px;
  }
  .code-pill {
    background: #1e293b; color: #93c5fd; border: 1px solid #334155;
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-size: 0.74rem; font-weight: 700; padding: 3px 8px; border-radius: 4px;
  }
  .clock {
    font-family: ui-monospace, monospace; font-variant-numeric: tabular-nums;
    font-size: 1.15rem; font-weight: 800; background: #1e293b; color: #f8fafc;
    border: 1px solid #475569; padding: 4px 12px; border-radius: 4px;
  }
  .btn {
    cursor: pointer; border-radius: 4px; font-weight: 600; font-size: 0.81rem;
    padding: 6px 13px; border: 1px solid transparent;
  }
  .btn-primary { background: #2563eb; color: #fff; }
  .btn-danger { background: #dc2626; color: #fff; }
  .btn-ghost { background: #1e293b; color: #cbd5e1; border-color: #334155; }

  .legend-bar {
    background: #f1f5f9; border-bottom: 1px solid #cbd5e1; padding: 7px 14px;
    font-size: 0.78rem; color: #334155; display: flex; justify-content: space-between; flex-wrap: wrap; gap: 8px;
  }
  .list-area { max-height: 490px; overflow-y: auto; padding: 8px 14px; }
  .item-row {
    display: grid; grid-template-columns: 1fr auto; align-items: center; gap: 12px;
    padding: 8px 6px; border-bottom: 1px solid #e2e8f0;
  }
  @media (max-width: 680px) { .item-row { grid-template-columns: 1fr; } }
  .item-txt { font-size: 0.85rem; color: #0f172a; line-height: 1.45; }
  .item-num { font-family: ui-monospace, monospace; font-weight: 800; color: #64748b; margin-right: 6px; }
  .scale-btns { display: flex; gap: 4px; }
  .sc-b {
    min-width: 34px; height: 30px; border: 1px solid #cbd5e1; border-radius: 4px;
    background: #f8fafc; font-family: ui-monospace, monospace; font-weight: 700;
    font-size: 0.8rem; cursor: pointer; color: #334155; padding: 0 7px;
  }
  .sc-b:hover { border-color: #64748b; background: #e2e8f0; }
  .sc-b.sel { background: #0f172a; color: #ffffff; border-color: #0f172a; }

  .report-area { display: none; padding: 14px; background: #f8fafc; border-top: 2px solid #0f172a; }
  .fac-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 8px; margin: 10px 0; }
  .fac-card { background: #ffffff; border: 1px solid #cbd5e1; border-radius: 5px; padding: 9px 11px; }
  .fac-name { font-size: 0.75rem; font-weight: 800; text-transform: uppercase; color: #334155; }
  .fac-val { font-family: ui-monospace, monospace; font-size: 1.05rem; font-weight: 800; margin: 3px 0; }
  .bar-bg { height: 6px; background: #e2e8f0; border-radius: 3px; overflow: hidden; }
  .bar-fg { height: 100%; background: #2563eb; }
  .proto-bar { display: flex; gap: 6px; margin-top: 8px; }
  .proto-in { flex: 1; font-family: ui-monospace, monospace; font-size: 0.76rem; padding: 5px 8px; border: 1px solid #cbd5e1; border-radius: 4px; background: #fff; }
</style>
</head>
<body>
<div class="ws">
  <div class="cmd-bar">
    <div style="display:flex; align-items:center; gap:10px; flex-wrap:wrap;">
      <span class="code-pill" id="uiSigla"></span>
      <span style="font-size:0.92rem; font-weight:700;" id="uiNome"></span>
    </div>
    <div style="display:flex; align-items:center; gap:8px;">
      <span id="progTag" style="font-size:0.76rem; font-family:ui-monospace,monospace; color:#cbd5e1;"></span>
      <div class="clock" id="uiClock">00:00</div>
      <button class="btn btn-primary" onclick="avaliarProtocolo()" id="btnEval">Apurar Perfil</button>
      <button class="btn btn-ghost" onclick="limparRespostas()">Limpar</button>
    </div>
  </div>

  <div class="legend-bar">
    <span id="legendScale"></span>
    <span>Responda com autenticidade e consistência (escalas de validade ativas).</span>
  </div>

  <div class="list-area" id="listArea"></div>

  <div class="report-area" id="repArea">
    <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
      <strong id="repTitle" style="font-size:0.92rem;"></strong>
      <span class="code-pill" id="repVerdict"></span>
    </div>
    <div class="fac-grid" id="facGrid"></div>
    <div id="repNote" style="font-size:0.79rem; color:#334155; margin-top:4px;"></div>
    <div class="proto-bar">
      <input type="text" class="proto-in" id="protoOut" readonly />
      <button class="btn btn-primary" onclick="copyCode(this)">Copiar Código</button>
    </div>
  </div>
</div>

<script>
const CFG = __CFG_JSON__;
let answers = {};
let timeLeft = CFG.tempoSeg;
let timerId = null;
let finished = false;

function fmt(s) {
  return String(Math.floor(Math.max(0,s)/60)).padStart(2,'0') + ':' + String(Math.max(0,s)%60).padStart(2,'0');
}

function init() {
  document.getElementById('uiSigla').textContent = CFG.sigla;
  document.getElementById('uiNome').textContent = CFG.nome;
  document.getElementById('uiClock').textContent = fmt(timeLeft);

  if (CFG.subtipo === 'eata') {
    document.getElementById('legendScale').innerHTML = '<strong>Escala:</strong> 0 = Nunca ou raramente &nbsp;|&nbsp; 1 = Às vezes &nbsp;|&nbsp; 2 = Muito frequentemente';
  } else if (CFG.subtipo === 'esavi') {
    document.getElementById('legendScale').innerHTML = '<strong>Escala:</strong> 1 = Nunca &nbsp;|&nbsp; 2 = Poucas vezes &nbsp;|&nbsp; 3 = Às vezes &nbsp;|&nbsp; 4 = Muitas vezes &nbsp;|&nbsp; 5 = Sempre';
  } else {
    document.getElementById('legendScale').innerHTML = '<strong>Escala:</strong> 1 = Discordo Totalmente &nbsp;|&nbsp; 2 = Discordo &nbsp;|&nbsp; 3 = Neutro &nbsp;|&nbsp; 4 = Concordo &nbsp;|&nbsp; 5 = Concordo Totalmente';
  }

  renderList();
  timerId = setInterval(() => {
    if (finished) return;
    timeLeft--;
    document.getElementById('uiClock').textContent = fmt(timeLeft);
    if (timeLeft <= 0) avaliarProtocolo();
  }, 1000);
}

function renderList() {
  const box = document.getElementById('listArea');
  const scaleVals = (CFG.subtipo === 'eata') ? [0, 1, 2] : [1, 2, 3, 4, 5];
  let h = '';
  CFG.itens.forEach((it, idx) => {
    const id = it[0];
    const cur = answers[id];
    h += `<div class="item-row"><div class="item-txt"><span class="item-num">${String(idx+1).padStart(2,'0')}.</span>${it[1]}</div><div class="scale-btns">`;
    scaleVals.forEach(v => {
      const cls = (cur === v) ? 'sc-b sel' : 'sc-b';
      h += `<button class="${cls}" onclick="setAns(${id}, ${v})">${v}</button>`;
    });
    h += '</div></div>';
  });
  box.innerHTML = h;
  document.getElementById('progTag').textContent = `${Object.keys(answers).length}/${CFG.itens.length}`;
}

function setAns(id, val) {
  if (finished) return;
  answers[id] = val;
  renderList();
}

function avaliarProtocolo() {
  finished = true;
  clearInterval(timerId);
  const sub = CFG.subtipo;
  let cardsHtml = '';
  let apto = true;
  let pctGlobal = 70;
  let note = '';
  let scoreNum = 0;

  if (sub === 'esavi') {
    const sums = { F1: 0, F2: 0, F3: 0, F4: 0 };
    CFG.itens.forEach(it => {
      const v = (answers[it[0]] !== undefined) ? answers[it[0]] : 3;
      sums[it[2]] += v;
    });
    const meta = [
      ['F1 • Falta de Concentração/Persistência', sums.F1, 12, 60, 12, 30, 'Ideal ≤ 30 (persistência e foco sustentado)'],
      ['F2 • Controle Cognitivo', sums.F2, 8, 40, 28, 40, 'Ideal 28–40 (reflexão prévia e autocontrole)'],
      ['F3 • Planejamento de Futuro', sums.F3, 5, 25, 14, 25, 'Ideal 14–25 (organização consequencial)'],
      ['F4 • Audácia e Temeridade', sums.F4, 6, 30, 10, 19, 'Ideal 10–19 (coragem sem imprudência temerária)']
    ];
    let okCount = 0;
    meta.forEach(([nm, val, mn, mx, lo, hi, tip]) => {
      const inside = (val >= lo && val <= hi);
      if (inside) okCount++;
      const w = Math.round(((val - mn) / Math.max(1, mx - mn)) * 100);
      cardsHtml += `<div class="fac-card">
        <div class="fac-name">${nm}</div>
        <div class="fac-val" style="color:${inside ? '#065f46' : '#991b1b'};">${val} pts <span style="font-size:0.74rem;">(${inside ? 'Adequado' : 'Ajustar'})</span></div>
        <div class="bar-bg"><div class="bar-fg" style="width:${w}%;background:${inside?'#16a34a':'#dc2626'};"></div></div>
        <div style="font-size:0.72rem;color:#64748b;margin-top:4px;">${tip}</div>
      </div>`;
    });
    apto = (okCount === 4);
    pctGlobal = okCount === 4 ? 76 : (okCount === 3 ? 45 : 22);
    scoreNum = okCount;
    note = `Fatores dentro da faixa de referência policial: ${okCount} de 4.`;
  } else if (sub === 'eata') {
    const sums = { IRR: 0, CON: 0, NOR: 0 };
    let total = 0;
    CFG.itens.forEach(it => {
      const v = (answers[it[0]] !== undefined) ? answers[it[0]] : 0;
      sums[it[2]] += v;
      total += v;
    });
    // Tabela normativa de referência EATA (0..80 -> Percentil)
    let pEata = 1;
    if (total === 0) pEata = 1;
    else if (total <= 3) pEata = 10;
    else if (total <= 7) pEata = 25;
    else if (total <= 11) pEata = 40;
    else if (total <= 15) pEata = 55;
    else if (total <= 20) pEata = 70;
    else if (total <= 28) pEata = 85;
    else pEata = 96;

    const alertaZero = (total <= 1);
    apto = (pEata < 60) && !alertaZero;
    pctGlobal = apto ? 75 : 20;
    scoreNum = total;

    const subs = [
      ['Irritabilidade Reativa', sums.IRR, 30],
      ['Confronto e Hostilidade', sums.CON, 26],
      ['Atrito com Normas/Hierarquia', sums.NOR, 24],
      ['Escore Bruto Total EATA', total, 80]
    ];
    subs.forEach(([nm, val, mx]) => {
      const w = Math.min(100, Math.round((val / mx) * 100));
      cardsHtml += `<div class="fac-card">
        <div class="fac-name">${nm}</div>
        <div class="fac-val">${val} / ${mx}</div>
        <div class="bar-bg"><div class="bar-fg" style="width:${w}%;"></div></div>
      </div>`;
    });
    note = alertaZero
      ? `Escore ${total} (P${pEata}): Atenção — marcação zero absoluta pode sugerir defensividade/negação extrema ou passividade excessiva (Item 15.10.1-III). Faixa equilibrada recomendada: 3 a 12 pontos (< P60).`
      : `Escore Total = ${total} pts (Percentil de Agressividade P${pEata}). Critério de aptidão: abaixo de P60 sem negação extrema.`;
  } else {
    // ICSPP-RN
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
      const [id, txt, cat, inv] = it;
      const raw = (answers[id] !== undefined) ? answers[id] : 3;
      if (cat === 'ds') {
        dsTot++;
        if (raw >= 5) dsHigh++;
      } else if (cat.startsWith('val_')) {
        const expVal = parseInt(cat.split('_')[1], 10);
        if (answers[id] !== expVal) valErr++;
      } else if (axes[cat]) {
        const adj = inv ? (6 - raw) : raw; // 1..5
        axes[cat][1].push(((adj - 1) / 4) * 100);
      }
    });

    let okAxes = 0;
    Object.values(axes).forEach(([nm, vals, lo, hi]) => {
      const avg = vals.length ? Math.round(vals.reduce((a,b)=>a+b,0)/vals.length) : 50;
      const ok = (avg >= lo && avg <= hi);
      if (ok) okAxes++;
      cardsHtml += `<div class="fac-card">
        <div class="fac-name">${nm}</div>
        <div class="fac-val" style="color:${ok?'#065f46':'#991b1b'};">${avg}%</div>
        <div class="bar-bg"><div class="bar-fg" style="width:${avg}%;background:${ok?'#16a34a':'#dc2626'};"></div></div>
        <div style="font-size:0.7rem;color:#64748b;margin-top:3px;">Faixa esperada: ${lo}% a ${hi}%</div>
      </div>`;
    });

    const dsAlert = (dsTot > 0 && (dsHigh / dsTot) >= 0.65);
    apto = (okAxes >= 7) && !dsAlert && (valErr <= 1);
    pctGlobal = apto ? Math.min(92, 45 + okAxes * 6) : 24;
    scoreNum = okAxes;
    note = `Eixos compatíveis (Tabela 15.1): ${okAxes}/8 | Escala Validade: ${valErr === 0 ? 'Íntegra' : valErr + ' desvio(s)'} | Desejabilidade Social: ${dsAlert ? 'ALERTA DE SIMULAÇÃO UTÓPICA (excesso de nota 5 absoluta)' : 'Autêntica'}.`;
  }

  document.getElementById('repArea').style.display = 'block';
  document.getElementById('repTitle').textContent = `Síntese Técnica — ${CFG.sigla}`;
  const vd = document.getElementById('repVerdict');
  vd.textContent = apto ? 'PERFIL COMPATÍVEL' : 'REQUER AJUSTE';
  vd.style.background = apto ? '#065f46' : '#991b1b';
  vd.style.color = '#ffffff';
  document.getElementById('facGrid').innerHTML = cardsHtml;
  document.getElementById('repNote').textContent = note;

  const answeredCount = Object.keys(answers).length;
  const om = Math.max(0, CFG.itens.length - answeredCount);
  const proto = `PSICO|PERSONALIDADE|${sub.toUpperCase()}|NOME=${CFG.sigla}|CAT=PERFIL COMPORTAMENTAL|A=${answeredCount}|E=0|O=${om}|P=${scoreNum}|PCT=${pctGlobal}|QOK=${apto?1:0}|DET=${CFG.sigla} (${apto?'Compativel':'Ajustar'})`;
  document.getElementById('protoOut').value = proto;
}

function limparRespostas() {
  answers = {}; finished = false; timeLeft = CFG.tempoSeg;
  document.getElementById('repArea').style.display = 'none';
  renderList();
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
    components.html(html_app, height=660, scrolling=True)
    render_barra_sincronizacao(
        key_prefix=key_prefix,
        tipo_esperado="PERSONALIDADE",
        corte_percentil=30,
        modo_bateria=modo_bateria,
        on_registro_callback=on_registro_callback,
    )
