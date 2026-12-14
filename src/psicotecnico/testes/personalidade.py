"""
Motor Autoral de Avaliação Comportamental & Autoconhecimento Profissiográfico:
Inventário Comportamental Situacional Policial Penal (ICSPP-RN — 100% Autoral).

Mapeado diretamente nos 8 construtos comportamentais da Tabela 15.1 e nos
9 indicadores restritivos do Item 15.10.1 do Edital nº 002/2026 (PPRN),
incluindo 3 Escalas Psicométricas Internas de Controle de Protocolo:
  1. Escala V (Validade / Leitura Atenta)
  2. Escala DS (Desejabilidade Social / Tendenciosidade Utópica)
  3. Índice IC (Consistência Interna entre Pares Diretos e Invertidos)
"""

import time
import plotly.graph_objects as go
import streamlit as st


ESCALA_LIKERT = {
    1: "1 • Discordo Totalmente",
    2: "2 • Discordo em Parte",
    3: "3 • Neutro / Depende",
    4: "4 • Concordo em Parte",
    5: "5 • Concordo Totalmente",
}

# Faixas ideais (em escala percentual 0..100 do construto) segundo Tabela 15.1 e Item 15.10.1
CONSTRUTOS_META = {
    "controle_emocional": {
        "nome": "Controle Emocional",
        "min_ideal": 60,
        "max_ideal": 96,
        "dica_baixo": "Risco no Item 15.10.1-I: treine regulação emocional e distanciamento técnico diante de provocações.",
        "dica_alto": "Excelente estabilidade emocional diante de tensão e conflito.",
    },
    "ansiedade_sob_controle": {
        "nome": "Ansiedade sob Controle",
        "min_ideal": 58,
        "max_ideal": 96,
        "dica_baixo": "Risco no Item 15.10.1-IV: ansiedade elevada pode gerar bloqueio ou precipitação sob urgência.",
        "dica_alto": "Boa tolerância à pressão e manutenção do foco sob estresse.",
    },
    "controle_impulsos": {
        "nome": "Controle de Impulsos",
        "min_ideal": 62,
        "max_ideal": 96,
        "dica_baixo": "Risco no Item 15.10.1-II: impulsividade alta compromete a prudência no uso legal da força.",
        "dica_alto": "Ótima ponderação, reflexão prévia e inibição de reações precipitadas.",
    },
    "agressividade_controlada": {
        "nome": "Agressividade Controlada",
        "min_ideal": 52,
        "max_ideal": 84,  # Atenção ao Item 15.10.1-III: nem muito baixa (passivo), nem exacerbada (explosivo)!
        "dica_baixo": "Risco no Item 15.10.1-III (diminuída): excesso de passividade/submissão dificulta impor limites legais.",
        "dica_alto": "Atenção ao Item 15.10.1-III (exacerbada): evite confundir firmeza institucional com rispidez ou confronto pessoal!",
    },
    "relacionamento_interpessoal": {
        "nome": "Relacionamento Interpessoal",
        "min_ideal": 55,
        "max_ideal": 94,
        "dica_baixo": "Risco no Item 15.10.1-V: isolamento ou rispidez prejudicam a atuação integrada em plantão.",
        "dica_alto": "Boa cooperação, comunicação clara e espírito de equipe.",
    },
    "adaptabilidade": {
        "nome": "Adaptabilidade & Normas",
        "min_ideal": 58,
        "max_ideal": 95,
        "dica_baixo": "Risco no Item 15.10.1-VII: rigidez ou resistência a normas/hierarquia são incompatíveis com a rotina penal.",
        "dica_alto": "Boa flexibilidade operacional aliada ao respeito a protocolos e hierarquia.",
    },
    "iniciativa": {
        "nome": "Iniciativa",
        "min_ideal": 58,
        "max_ideal": 95,
        "dica_baixo": "Baixa proatividade; o cargo exige antecipar riscos operacionais sem esperar que problemas escalem.",
        "dica_alto": "Postura resolutiva, alerta e proativa diante de demandas do serviço.",
    },
    "lideranca": {
        "nome": "Liderança",
        "min_ideal": 52,
        "max_ideal": 92,
        "dica_baixo": "Insegurança para coordenar ações em situações críticas; desenvolva comunicação assertiva.",
        "dica_alto": "Boa capacidade de coordenação e influência positiva sem autoritarismo.",
    },
}

# Banco Autoral de 66 Afirmações Situacionais (id, texto, construto, invertido, essencial_36, par_id)
ITENS_INVENTARIO_PPRN = [
    # 1. CONTROLE EMOCIONAL (7 itens)
    (1, "Consigo manter o tom de voz firme e equilibrado mesmo quando alguém tenta me provocar deliberadamente.", "controle_emocional", False, True, "CE1"),
    (2, "Quando sou alvo de críticas injustas em ambiente tenso, perco a paciência com facilidade.", "controle_emocional", True, True, "CE1"),
    (3, "Após passar por um imprevisto estressante, recupero rapidamente minha clareza mental para continuar o trabalho.", "controle_emocional", False, True, "CE2"),
    (4, "Discussões acaloradas costumam me deixar abalado pelo restante inteiro do dia.", "controle_emocional", True, True, "CE2"),
    (5, "Em situações de conflito entre terceiros, consigo intervir sem absorver a irritação das partes.", "controle_emocional", False, False, None),
    (6, "Mudanças bruscas no humor das pessoas ao meu redor afetam imediatamente o meu equilíbrio.", "controle_emocional", True, False, None),
    (7, "Mesmo diante de hostilidade verbal, separo o papel profissional de ofensas pessoais.", "controle_emocional", False, False, None),

    # 2. ANSIEDADE SOB CONTROLE (7 itens)
    (8, "Sob prazos curtos e cobrança intensa, mantenho a organização mental sem entrar em pânico.", "ansiedade_sob_controle", False, True, "AN1"),
    (9, "Quando preciso tomar uma decisão urgente, sinto uma tensão tão forte que tenho dificuldade de raciocinar.", "ansiedade_sob_controle", True, True, "AN1"),
    (10, "Consigo aguardar desdobramentos importantes mantendo o foco nas tarefas imediatas do momento.", "ansiedade_sob_controle", False, True, None),
    (11, "Costumo sofrer por antecipação imaginando cenários catastróficos antes de eventos importantes.", "ansiedade_sob_controle", True, True, None),
    (12, "Em ambientes barulhentos ou com múltiplas demandas simultâneas, preservo minha concentração operacional.", "ansiedade_sob_controle", False, False, None),
    (13, "Pequenos imprevistos na rotina já são suficientes para me deixar inquieto e acelerado.", "ansiedade_sob_controle", True, False, None),
    (14, "Mesmo sob observação rigorosa de superiores, executo procedimentos técnicos com naturalidade.", "ansiedade_sob_controle", False, False, None),

    # 3. CONTROLE DE IMPULSOS (7 itens)
    (15, "Antes de reagir a uma situação suspeita ou confusa, avalio rapidamente os riscos e as normas aplicáveis.", "controle_impulsos", False, True, "CI1"),
    (16, "Já agi por impulso no calor do momento e me arrependi logo em seguida das consequências.", "controle_impulsos", True, True, "CI1"),
    (17, "Mesmo quando estou cansado ao final de uma jornada longa, mantenho o cuidado com detalhes de segurança.", "controle_impulsos", False, True, None),
    (18, "Tenho tendência a interromper os outros ou responder de forma precipitada antes de ouvir toda a informação.", "controle_impulsos", True, True, None),
    (19, "Prefiro seguir protocolos verificados a improvisar atalhos arriscados para terminar mais rápido.", "controle_impulsos", False, False, None),
    (20, "Quando algo me frustra repetidamente, sinto forte impulso de abandonar o procedimento padrão.", "controle_impulsos", True, False, None),
    (21, "Penso nas implicações legais e institucionais antes de adotar qualquer medida restritiva.", "controle_impulsos", False, False, None),

    # 4. AGRESSIVIDADE CONTROLADA & ASSERTIVIDADE (7 itens — calibrados: firmeza legal = 4, hostilidade/submissão = extremos)
    (22, "Quando é necessário fazer cumprir uma regra legítima, posiciono-me com firmeza e respeito, sem hesitar.", "agressividade_controlada", False, True, "AG1"),
    (23, "Prefiro ceder a pedidos indevidos ou desrespeitosos apenas para evitar qualquer desconforto ou confronto.", "agressividade_controlada", True, True, "AG1"),
    (24, "Acredito que para impor respeito em ambientes difíceis é preciso intimidar as pessoas pelo medo.", "agressividade_hostil", True, True, "AG2"),
    (25, "Consigo negar solicitações irregulares com autoridade serena, sem precisar elevar a agressividade.", "agressividade_controlada", False, True, "AG2"),
    (26, "Tenho muita dificuldade em dar ordens diretas ou estabelecer limites claros quando alguém testa minha autoridade.", "agressividade_controlada", True, False, None),
    (27, "Quando alguém desafia uma orientação minha, minha vontade imediata é revidar na mesma moeda ou pior.", "agressividade_hostil", True, False, None),
    (28, "Sustento decisões técnicas necessárias mesmo diante de pressão ou descontentamento de grupos.", "agressividade_controlada", False, False, None),

    # 5. RELACIONAMENTO INTERPESSOAL (7 itens)
    (29, "Trabalho bem em equipe e compartilho informações relevantes para a segurança e o bom andamento do grupo.", "relacionamento_interpessoal", False, True, "RI1"),
    (30, "Prefiro trabalhar completamente isolado porque quase sempre entro em atrito com colegas.", "relacionamento_interpessoal", True, True, "RI1"),
    (31, "Comunico orientações de maneira objetiva e cordial, facilitando o entendimento com diferentes perfis de pessoas.", "relacionamento_interpessoal", False, True, None),
    (32, "Tenho pouca paciência para ouvir pontos de vista de colegas que pensam diferente de mim.", "relacionamento_interpessoal", True, True, None),
    (33, "Quando um colega de turno está sobrecarregado em uma tarefa crítica, ofereço suporte dentro das minhas atribuições.", "relacionamento_interpessoal", False, False, None),
    (34, "Costumo guardar ressentimentos prolongados e evitar comunicação profissional com quem já discordou de mim.", "relacionamento_interpessoal", True, False, None),
    (35, "Mantenho postura profissional e respeitosa no trato com cidadãos, familiares e autoridades externas.", "relacionamento_interpessoal", False, False, None),

    # 6. ADAPTABILIDADE & HIERARQUIA (7 itens)
    (36, "Adapto-me com rapidez quando sou realocado de posto, escala ou rotina operacional por necessidade do serviço.", "adaptabilidade", False, True, "AD1"),
    (37, "Sinto grande irritação e resistência sempre que preciso cumprir normas hierárquicas com as quais não concordo plenamente.", "adaptabilidade", True, True, "AD1"),
    (38, "Compreendo que a disciplina institucional e a cadeia de comando são indispensáveis em atividades de segurança.", "adaptabilidade", False, True, None),
    (39, "Quando uma norma interna muda, demoro muito tempo para aceitar o novo procedimento.", "adaptabilidade", True, True, None),
    (40, "Consigo manter bom rendimento tanto em rotinas repetitivas de vigilância quanto em dias dinâmicos.", "adaptabilidade", False, False, None),
    (41, "Tenho dificuldade em atuar em ambientes regidos por regulamentos formais estritos.", "adaptabilidade", True, False, None),
    (42, "Diante de condições logísticas adversas, ajusto minha atuação dentro da legalidade para cumprir a missão.", "adaptabilidade", False, False, None),

    # 7. INICIATIVA (7 itens)
    (43, "Ao identificar uma falha preventiva ou risco potencial no ambiente, comunico e adoto as providências cabíveis prontamente.", "iniciativa", False, True, "IN1"),
    (44, "Costumo fazer apenas o mínimo indispensável e aguardar que outra pessoa resolva problemas fora do óbvio.", "iniciativa", True, True, "IN1"),
    (45, "Organizo antecipadamente meus materiais e verificações antes do início de atividades importantes.", "iniciativa", False, True, None),
    (46, "Diante de um obstáculo inesperado, tendo a paralisar até que alguém me diga exatamente cada passo.", "iniciativa", True, True, None),
    (47, "Busco aprimorar continuamente meu preparo técnico e físico para desempenhar bem minhas funções.", "iniciativa", False, False, None),
    (48, "Evito assumir tarefas que exijam esforço concentrado ou atenção prolongada.", "iniciativa", True, False, None),
    (49, "Persisto na conclusão cuidadosa de relatórios e procedimentos mesmo quando a tarefa é trabalhosa.", "iniciativa", False, False, None),

    # 8. LIDERANÇA (7 itens)
    (50, "Em situações que exigem coordenação rápida de equipe, consigo organizar papéis com clareza e serenidade.", "lideranca", False, True, "LI1"),
    (51, "Sinto forte insegurança sempre que preciso orientar um grupo ou assumir a frente de uma atividade.", "lideranca", True, True, "LI1"),
    (52, "Procuro liderar pelo exemplo de conduta ética, responsabilidade e equilíbrio sob pressão.", "lideranca", False, True, None),
    (53, "Quando coordeno outras pessoas, tendo a centralizar tudo por não confiar em ninguém da equipe.", "lideranca", True, True, None),
    (54, "Sei ouvir sugestões técnicas da equipe antes de consolidar um encaminhamento operacional.", "lideranca", False, False, None),
    (55, "Evito qualquer função em que eu precise orientar colegas ou responder pela organização de uma tarefa.", "lideranca", True, False, None),
    (56, "Consigo motivar colegas a manterem o padrão técnico mesmo em turnos desgastantes.", "lideranca", False, False, None),

    # 9. ESCALA DE CONTROLE V — VALIDADE & LEITURA ATENTA (4 itens)
    (57, "Conferir equipamentos básicos de trabalho antes de iniciar um plantão é totalmente inútil em qualquer profissão.", "escala_validade", True, True, None),
    (58, "Estou lendo cada afirmação deste questionário com atenção para responder de modo coerente.", "escala_validade", False, True, None),
    (59, "Os dias da semana possuem cinquenta horas cada um no calendário oficial brasileiro.", "escala_validade", True, False, None),
    (60, "Cumprir horários combinados é relevante para o funcionamento de serviços públicos essenciais.", "escala_validade", False, False, None),

    # 10. ESCALA DE CONTROLE DS — DESEJABILIDADE SOCIAL / PERFEIÇÃO UTÓPICA (6 itens)
    # Nota: Respostas extremas negando pequenas falhas humanas universais somam pontos de artificialidade!
    (61, "Em toda a minha vida, jamais deixei uma tarefa doméstica ou pessoal para o dia seguinte por estar cansado.", "escala_ds_direta", False, True, None),
    (62, "Já houve momentos pontuais na vida em que fiquei chateado por algo não ter saído como planejei.", "escala_ds_sincera", True, True, None),
    (63, "Minha memória é 100% infalível: nunca esqueci um único compromisso, objeto ou detalhe desde a infância.", "escala_ds_direta", False, False, None),
    (64, "Em algumas ocasiões cotidianas já precisei pedir desculpas por algum pequeno mal-entendido.", "escala_ds_sincera", True, False, None),
    (65, "Gosto igualmente e sem nenhuma exceção de absolutamente todas as pessoas que já conheci na vida.", "escala_ds_direta", False, False, None),
    (66, "Nunca senti sequer um minuto de cansaço físico após um dia inteiro de atividades intensas.", "escala_ds_direta", False, False, None),
]


def apurar_inventario_pprn(respostas: dict[int, int], itens_usados: list[tuple]):
    """
    Apura os 8 construtos da Tabela 15.1 + 3 Escalas de Controle (Validade, Desejabilidade Social e Consistência).
    """
    somas = {k: [] for k in CONSTRUTOS_META}
    hostilidade_pts = []
    val_ok = []
    ds_utopico = []
    pares = {}

    for item_id, _, construto, invertido, _, par_id in itens_usados:
        raw = int(respostas.get(item_id, 3))
        val_ajustado = (6 - raw) if invertido else raw  # 1..5

        if par_id:
            pares.setdefault(par_id, []).append(val_ajustado)

        if construto in somas:
            somas[construto].append(val_ajustado)
        elif construto == "agressividade_hostil":
            # invertido=True => se concordou com intimidação/revide (raw 4 ou 5), val_ajustado é baixo (1 ou 2)
            # Se marcou 5 em hostilidade, isso eleva artificialmente a agressividade para a zona exacerbada!
            hostilidade_pts.append(raw)  # 1..5 de hostilidade bruta
            somas["agressividade_controlada"].append(val_ajustado)
        elif construto == "escala_validade":
            val_ok.append(1.0 if val_ajustado >= 4 else (0.5 if val_ajustado == 3 else 0.0))
        elif construto == "escala_ds_direta":
            # Concordar (4 ou 5) com perfeição sobre-humana aumenta DS utópica
            ds_utopico.append((raw - 1) / 4.0)
        elif construto == "escala_ds_sincera":
            # Discordar totalmente (raw 1 ou 2) de falhas humanas normais aumenta DS utópica
            ds_utopico.append(((6 - raw) - 1) / 4.0)

    escores_pct = {}
    for k, lista in somas.items():
        if not lista:
            escores_pct[k] = 50.0
        else:
            media_1_5 = sum(lista) / len(lista)
            pct = round(((media_1_5 - 1.0) / 4.0) * 100.0, 1)
            escores_pct[k] = pct

    # Ajuste fino de Agressividade Exacerbada: se hostilidade_pts média >= 3.5, empurra indicador acima de 86%
    media_hostil = (sum(hostilidade_pts) / len(hostilidade_pts)) if hostilidade_pts else 1.5
    if media_hostil >= 3.5:
        escores_pct["agressividade_controlada"] = round(min(98.0, 82.0 + (media_hostil - 3.0) * 8.0), 1)

    # Cálculo das 3 Escalas de Controle
    indice_validade = round((sum(val_ok) / max(1, len(val_ok))) * 100.0, 1)
    indice_ds = round((sum(ds_utopico) / max(1, len(ds_utopico))) * 100.0, 1)

    # Consistência entre pares espelhados (diferença máxima por par = 4)
    diffs_pares = [abs(v[0] - v[1]) for v in pares.values() if len(v) == 2]
    if diffs_pares:
        media_diff = sum(diffs_pares) / len(diffs_pares)
        indice_consistencia = round(max(0.0, (1.0 - (media_diff / 4.0)) * 100.0), 1)
    else:
        indice_consistencia = 90.0

    protocolo_valido = (indice_validade >= 70.0) and (indice_ds <= 80.0) and (indice_consistencia >= 62.0)

    # Verificação de adequação nos 8 construtos
    alertas = []
    adequados_count = 0
    for k, meta in CONSTRUTOS_META.items():
        val = escores_pct[k]
        if val < meta["min_ideal"]:
            alertas.append(f"⚠️ **{meta['nome']} ({val:.0f}% — Abaixo do perfil ≥ {meta['min_ideal']}%):** {meta['dica_baixo']}")
        elif val > meta["max_ideal"]:
            alertas.append(f"⚠️ **{meta['nome']} ({val:.0f}% — Acima do teto ≤ {meta['max_ideal']}%):** {meta['dica_alto']}")
        else:
            adequados_count += 1

    if indice_validade < 70.0:
        alertas.insert(0, "❌ **Escala de Validade Comprometida:** Respostas incoerentes em itens básicos de verificação de leitura.")
    if indice_ds > 80.0:
        alertas.insert(0, "⚠️ **Alerta de Desejabilidade Social Elevada (Simulação Utópica):** Você negou pequenas imperfeições humanas universais. Em testes reais (como CPS/IFP/BFP), tentar parecer '100% perfeito' invalida o protocolo na escala de Tendenciosidade!")
    if indice_consistencia < 62.0:
        alertas.insert(0, "⚠️ **Baixa Consistência Interna:** Contradições detectadas entre perguntas diretas e invertidas sobre a mesma característica.")

    apto = protocolo_valido and (adequados_count >= 7) and (escores_pct["controle_emocional"] >= 58) and (escores_pct["controle_impulsos"] >= 58)
    media_geral = round(sum(escores_pct.values()) / len(escores_pct), 1)

    return {
        "escores": escores_pct,
        "validade": indice_validade,
        "desejabilidade_social": indice_ds,
        "consistencia": indice_consistencia,
        "protocolo_valido": protocolo_valido,
        "adequados_count": adequados_count,
        "alertas": alertas,
        "apto": apto,
        "media_geral": media_geral,
    }


def render_simulador_personalidade(
    qtd_itens: int = 66,
    tempo_seg: int = 1200,
    key_prefix: str = "pers_solo",
    modo_bateria: bool = False,
    on_registro_callback=None,
):
    """Renderiza o Inventário de Perfil Profissiográfico PPRN paginado e cronometrado."""
    itens_selecionados = (
        [it for it in ITENS_INVENTARIO_PPRN if it[4]]
        if qtd_itens <= 36
        else list(ITENS_INVENTARIO_PPRN)
    )
    total_q = len(itens_selecionados)
    por_pagina = 12
    total_paginas = (total_q + por_pagina - 1) // por_pagina

    st_key = f"{key_prefix}_state"
    if st_key not in st.session_state:
        st.session_state[st_key] = {
            "status": "setup",
            "pagina": 0,
            "start_ts": 0.0,
            "respostas": {},
            "registrado": False,
        }
    st_data = st.session_state[st_key]

    if st_data["status"] == "setup":
        st.markdown(f"""
        <div class="card bg-light border-start border-4 border-success p-3 rounded-3 mb-3">
            <div class="fw-bold text-success mb-1">
                <i class="bi bi-person-vcard-fill me-1"></i> Inventário Autoral de Perfil Profissiográfico Policial Penal ({total_q} Afirmações)
            </div>
            <div style="font-size:0.9rem; line-height:1.55;">
                • <strong>Mapeamento Oficial:</strong> Avalia os <strong>8 construtos comportamentais da Tabela 15.1</strong> e verifica os <strong>indicadores restritivos do Item 15.10.1</strong> do Edital PPRN.<br>
                • <strong>Escalas Internas de Controle Ativas:</strong> Inclui verificação de <strong>Validade (V)</strong>, <strong>Desejabilidade Social / Tendenciosidade (DS)</strong> e <strong>Consistência Interna entre Pares</strong>.<br>
                • <strong>Tempo estimado:</strong> <strong>{tempo_seg // 60} minutos</strong>. Responda com autenticidade profissional e coerência — evite marcar extremos utópicos irreais!
            </div>
        </div>
        """, unsafe_allow_html=True)

        if st.button(f"▶️ INICIAR INVENTÁRIO DE PERFIL ({total_q} ITENS)", type="primary", width="stretch", key=f"{key_prefix}_start"):
            st_data["respostas"] = {it[0]: 3 for it in itens_selecionados}
            st_data["pagina"] = 0
            st_data["start_ts"] = time.time()
            st_data["status"] = "running"
            st_data["registrado"] = False
            st.rerun()
        return

    if st_data["status"] == "running":
        elapsed = int(time.time() - st_data["start_ts"])
        rem = max(0, tempo_seg - elapsed)
        if rem <= 0:
            st_data["status"] = "finished"
            st_data["elapsed_final"] = tempo_seg
            st.rerun()

        pg = st_data["pagina"]
        ini = pg * por_pagina
        fim = min(total_q, ini + por_pagina)
        progresso = fim / total_q

        st.progress(progresso, text=f"Caderno de Afirmações: Página {pg + 1} de {total_paginas} (Itens {ini + 1} a {fim} de {total_q}) • Tempo restante: {rem // 60:02d}:{rem % 60:02d}")

        with st.form(key=f"{key_prefix}_form_pg_{pg}"):
            st.caption("Escala: **1** = Discordo Totalmente | **2** = Discordo em Parte | **3** = Neutro | **4** = Concordo em Parte | **5** = Concordo Totalmente")
            valores_pagina = {}
            for idx_local, item in enumerate(itens_selecionados[ini:fim], start=ini + 1):
                item_id, texto = item[0], item[1]
                atual = st_data["respostas"].get(item_id, 3)
                valores_pagina[item_id] = st.radio(
                    f"**{idx_local}.** {texto}",
                    options=[1, 2, 3, 4, 5],
                    index=atual - 1,
                    format_func=lambda x: ESCALA_LIKERT[x],
                    horizontal=True,
                    key=f"{key_prefix}_rad_{item_id}",
                )

            c_prev, c_next = st.columns(2)
            with c_prev:
                sub_prev = st.form_submit_button("⬅️ Página Anterior", disabled=(pg == 0), width="stretch")
            with c_next:
                lbl_next = "✅ Concluir e Gerar Laudo Profissiográfico" if pg == total_paginas - 1 else "Salvar e Ir para Próxima Página ➡️"
                sub_next = st.form_submit_button(lbl_next, type="primary", width="stretch")

            if sub_prev or sub_next:
                st_data["respostas"].update(valores_pagina)
                if sub_prev and pg > 0:
                    st_data["pagina"] -= 1
                elif sub_next:
                    if pg < total_paginas - 1:
                        st_data["pagina"] += 1
                    else:
                        st_data["elapsed_final"] = int(min(tempo_seg, time.time() - st_data["start_ts"]))
                        st_data["status"] = "finished"
                st.rerun()
        return

    # STATUS == FINISHED
    resultado = apurar_inventario_pprn(st_data["respostas"], itens_selecionados)
    if not st_data.get("registrado"):
        st_data["registrado"] = True
        reg = {
            "categoria": "Perfil de Personalidade (Tabela 15.1)",
            "exame": f"Inventário Situacional PPRN ({total_q} itens)",
            "subtipo": "personalidade",
            "acertos": resultado["adequados_count"],
            "erros": 8 - resultado["adequados_count"],
            "omissoes": 0 if resultado["protocolo_valido"] else 1,
            "pontos": int(round(resultado["media_geral"])),
            "percentil": int(round(min(95, max(10, resultado["media_geral"] * 0.9)))),
            "tempo_seg": st_data.get("elapsed_final", 0),
            "apto": resultado["apto"],
            "corte_percentil": 30,
            "escores_radar": resultado["escores"],
            "detalhe_extra": f"Adequados: {resultado['adequados_count']}/8 | Validade: {resultado['validade']:.0f}% | DS: {resultado['desejabilidade_social']:.0f}% | Consistência: {resultado['consistencia']:.0f}%",
        }
        st.session_state.setdefault("psico_historico", []).append(reg)
        st_data["last_reg"] = reg

    cor = "success" if resultado["apto"] else "warning"
    titulo_res = "✅ PERFIL COMPATÍVEL NO SIMULADO (Protocolo Válido)" if resultado["apto"] else "⚠️ AJUSTES RECOMENDADOS NO PERFIL / ESCALAS DE CONTROLE"

    st.markdown(f"""
    <div class="card border-start border-4 border-{cor} p-3 rounded-3 mb-3 bg-white">
        <div class="d-flex flex-wrap justify-content-between align-items-center gap-2">
            <strong style="font-size:1.08rem;">📊 Diagnóstico • Perfil Profissiográfico Policial Penal (Tabela 15.1)</strong>
            <span class="badge bg-{cor} px-3 py-2 rounded-pill">{titulo_res}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Eixos Compatíveis", f"{resultado['adequados_count']} de 8", "Tabela 15.1 PPRN")
    m2.metric("Escala V (Validade)", f"{resultado['validade']:.0f}%", "Válido ≥ 70%")
    m3.metric("Desejabilidade Social", f"{resultado['desejabilidade_social']:.0f}%", "Seguro ≤ 80%" if resultado["desejabilidade_social"] <= 80 else "Alerta Utópico!")
    m4.metric("Consistência Interna", f"{resultado['consistencia']:.0f}%", "Coerente ≥ 62%")

    # Gráfico Radar Plotly comparando Candidato vs Faixa Ideal do Edital PPRN
    nomes_eixos = [CONSTRUTOS_META[k]["nome"] for k in CONSTRUTOS_META]
    vals_cand = [resultado["escores"][k] for k in CONSTRUTOS_META]
    vals_min = [CONSTRUTOS_META[k]["min_ideal"] for k in CONSTRUTOS_META]
    vals_max = [CONSTRUTOS_META[k]["max_ideal"] for k in CONSTRUTOS_META]

    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=vals_max + [vals_max[0]],
        theta=nomes_eixos + [nomes_eixos[0]],
        name="Teto Recomendado (Sem Excesso)",
        line=dict(color="#adb5bd", dash="dot", width=1.5),
    ))
    fig.add_trace(go.Scatterpolar(
        r=vals_min + [vals_min[0]],
        theta=nomes_eixos + [nomes_eixos[0]],
        name="Mínimo Exigido (Perfil PPRN)",
        line=dict(color="#198754", dash="dash", width=2),
    ))
    fig.add_trace(go.Scatterpolar(
        r=vals_cand + [vals_cand[0]],
        theta=nomes_eixos + [nomes_eixos[0]],
        fill="toself",
        fillcolor="rgba(13, 110, 253, 0.20)",
        line=dict(color="#0d6efd", width=3),
        name="Seu Perfil Atual",
    ))
    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 100], tickfont=dict(size=10, color="#6c757d"))),
        template="plotly_white",
        height=390,
        margin=dict(l=40, r=40, t=35, b=30),
        legend=dict(orientation="h", yanchor="bottom", y=1.04, xanchor="center", x=0.5),
    )
    st.plotly_chart(fig, width="stretch")

    if resultado["alertas"]:
        st.markdown("##### 🔍 Pontos de Atenção & Recomendações Técnicas")
        for al in resultado["alertas"]:
            st.markdown(al)
    else:
        st.success(
            "🏆 Parabéns! Todos os 8 construtos comportamentais situaram-se dentro da faixa de adequação "
            "da Tabela 15.1 do Edital PPRN, com excelente autenticidade e consistência nas escalas de controle."
        )

    st.write("")
    if modo_bateria and on_registro_callback:
        if st.button("🏁 Concluir Bateria e Ver Laudo Final Integrado →", type="primary", width="stretch", key=f"{key_prefix}_end_bat"):
            on_registro_callback(st_data["last_reg"])
    else:
        if st.button("🔁 Refazer Inventário", type="primary", width="stretch", key=f"{key_prefix}_redo"):
            st_data["status"] = "setup"
            st_data["registrado"] = False
            st.rerun()
