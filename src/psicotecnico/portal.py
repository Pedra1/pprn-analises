"""
Portal Principal do Módulo Psicotécnico PPRN (Avaliação Psicológica — Policial Penal RN).
Funciona como um "site à parte" dentro do ecossistema PPRN (?modulo=psicotecnico),
com identidade visual própria, carregamento leve (0ms de Parquet), conformidade ética
SATEPSI/CFP e retorno em 1 clique ao Painel de Resultados & TAF.
"""

import datetime
import streamlit as st

from src.psicotecnico.bateria_engine import (
    render_aba_bateria_padrao,
    render_aba_simulado_personalizado,
)
from src.psicotecnico.config_psico import DATA_APLICACAO_PSICO, DATA_CONVOCACAO_PSICO
from src.psicotecnico.desempenho import render_aba_desempenho
from src.psicotecnico.dialogs_psico import modal_aviso_psicotecnico
from src.psicotecnico.enciclopedia import render_aba_enciclopedia
from src.psicotecnico.guia_edital import render_aba_guia_edital
from src.psicotecnico.testes.palografico_html import render_fiscal_palografico


def render_meta_tags_psico():
    """Injeta Meta Tags Open Graph específicas para compartilhamento direto do Portal Psicotécnico."""
    st.markdown("""
    <meta property="og:type" content="website" />
    <meta property="og:title" content="🧠 Central Psicotécnico PPRN • Simulados Rigorosos & Perfil Oficial" />
    <meta property="og:description" content="Treine para a Avaliação Psicológica de Policial Penal RN (17/01/2027): Bateria Padrão Instituto Avalia, Atenção, Memória, Matrizes Lógicas, Fiscal Sonoro Palográfico e Perfil Tabela 15.1!" />
    <meta name="theme-color" content="#5f3dc4" />
    """, unsafe_allow_html=True)


def render_header_psicotecnico():
    """Renderiza o cabeçalho exclusivo da Central Psicotécnica com navegação de retorno ao Painel de Resultados."""
    hoje = datetime.date.today()
    dias_prova = (DATA_APLICACAO_PSICO - hoje).days
    dias_conv = (DATA_CONVOCACAO_PSICO - hoje).days

    # Barra de topo de navegação entre os dois módulos ("sites")
    col_back, col_term = st.columns([3.2, 1.3])
    with col_back:
        if st.button("⬅️ Voltar ao Painel Principal de Resultados & TAF", key="btn_back_to_resultados"):
            st.query_params["modulo"] = "resultados"
            st.rerun()
    with col_term:
        if st.button("⚖️ Termo CFP & Autoria", key="btn_open_psico_legal", width="stretch"):
            modal_aviso_psicotecnico()

    badge_dias = (
        f"⏳ FALTAM {dias_prova} DIAS PARA A AVALIAÇÃO PSICOLÓGICA (17/01/2027)"
        if dias_prova > 0
        else "📅 AVALIAÇÃO PSICOLÓGICA OFICIAL: 17/01/2027"
    )

    st.markdown(f"""
    <div class="hero-container psico-hero">
        <div class="d-flex flex-wrap align-items-center gap-2 mb-2">
            <span class="badge-pill-purple">
                <i class="bi bi-cpu-fill me-1"></i> MÓDULO DEDICADO • CENTRAL DE TREINAMENTO PSICOTÉCNICO PPRN
            </span>
            <span class="badge bg-danger text-white px-2 py-1 rounded-pill fw-bold" style="font-size: 0.78rem;">
                <i class="bi bi-alarm-fill me-1"></i> {badge_dias}
            </span>
            <span class="badge bg-success-subtle text-success-emphasis border border-success-subtle px-2 py-1 rounded-pill fw-bold" style="font-size: 0.78rem;">
                <i class="bi bi-shield-lock-fill me-1"></i> 100% Autoral & Conforme CFP/SATEPSI
            </span>
        </div>
        <h1 class="hero-title">
            <i class="bi bi-person-check-fill me-2" style="color:#6f42c1;"></i>Central Psicotécnico • Policial Penal RN
        </h1>
        <p class="hero-subtitle mb-0">
            Ambiente rigoroso de simulação cronometrada alinhado ao <strong>Item 15 e Tabela 15.1 do Edital nº 002/2026 (Instituto Avalia)</strong>.
            Treine com a <strong>Bateria Padrão Mais Provável</strong>, monte <strong>Simulados Personalizados</strong>, utilize o
            <strong>Fiscal Virtual com Voz para o Palográfico</strong> e confira o checklist obrigatório do dia <strong>17/01/2027</strong>
            (incluindo <strong>Lápis Preto nº 2</strong> e entrega conjunta do <strong>Exame Toxicológico</strong>).
        </p>
    </div>
    """, unsafe_allow_html=True)

    # 4 Cards de resumo rápido do Módulo Psicotécnico
    s1, s2, s3, s4 = st.columns(4)
    with s1:
        txt_conv = f"Em {dias_conv} dias" if dias_conv > 0 else "Verifique no site da banca"
        st.markdown(f"""<div class="stat-card" style="border-top: 3px solid #6f42c1;">
            <div class="stat-label"><i class="bi bi-calendar-check-fill me-1" style="color:#6f42c1;"></i> Convocação & Prova</div>
            <div class="stat-value" style="color:#6f42c1; font-size:1.38rem;">08/01 → 17/01</div>
            <div class="stat-sub text-secondary fw-bold">Convocação: {txt_conv}</div>
        </div>""", unsafe_allow_html=True)
    with s2:
        st.markdown("""<div class="stat-card" style="border-top: 3px solid #0d6efd;">
            <div class="stat-label"><i class="bi bi-list-check text-primary me-1"></i> Perfil Edital (Tabela 15.1)</div>
            <div class="stat-value text-primary" style="font-size:1.38rem;">11 Eixos</div>
            <div class="stat-sub text-secondary fw-bold">3 Cognitivos + 8 Comportamentais</div>
        </div>""", unsafe_allow_html=True)
    with s3:
        st.markdown("""<div class="stat-card" style="border-top: 3px solid #198754;">
            <div class="stat-label"><i class="bi bi-stopwatch-fill text-success me-1"></i> Motores de Simulado</div>
            <div class="stat-value text-success" style="font-size:1.38rem;">8 Exames</div>
            <div class="stat-sub text-success fw-bold">Atenção • Memória • Lógica • Ritmo • Perfil</div>
        </div>""", unsafe_allow_html=True)
    with s4:
        st.markdown("""<div class="stat-card" style="border-top: 3px solid #dc3545;">
            <div class="stat-label"><i class="bi bi-exclamation-octagon-fill text-danger me-1"></i> Entrega no Mesmo Dia</div>
            <div class="stat-value text-danger" style="font-size:1.38rem;">Toxicológico</div>
            <div class="stat-sub text-danger fw-bold">Item 16.2: Envelope lacrado em 17/01!</div>
        </div>""", unsafe_allow_html=True)

    st.write("")


def render_footer_psicotecnico():
    """Rodapé institucional específico do Portal Psicotécnico com selo de conformidade CFP/PI."""
    st.markdown("""
    <div class="footer-container mt-4">
        <div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-2 pb-2 border-bottom">
            <div>
                <i class="bi bi-shield-lock-fill me-1" style="color:#6f42c1;"></i>
                <strong>Central Psicotécnico PPRN</strong> • Simuladores cognitivos autorais & Guia Oficial do Edital nº 002/2026.
            </div>
            <div>
                <span class="badge bg-light text-dark border px-2 py-1 rounded-pill" style="font-size: 0.8rem;">
                    ⚖️ Conformidade CFP/SATEPSI & Lei nº 9.610/98 (Sem reprodução de testes comerciais restritos)
                </span>
            </div>
        </div>
        <div class="text-secondary" style="font-size: 0.86rem; line-height: 1.5;">
            <strong>Aviso Técnico:</strong> Este módulo tem finalidade estritamente educativa e preparatória, não substituindo avaliação
            psicológica clínica/seletiva realizada por psicólogo inscrito no CRP, nem publicações oficiais em
            <a href="https://www.avalia.org.br" target="_blank" class="text-primary text-decoration-none fw-bold">avalia.org.br</a>.<br>
            Desenvolvido com dedicação por <strong class="text-dark">Pedro Nildo</strong> •
            Instagram: <a href="https://instagram.com/pedronildu" target="_blank" class="fw-bold text-primary text-decoration-none"><i class="bi bi-instagram text-danger me-1"></i>@pedronildu</a>
            • Link direto deste módulo: <code>?modulo=psicotecnico</code>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_portal_psicotecnico():
    """Função principal que renderiza toda a experiência do Portal Psicotécnico PPRN."""
    render_meta_tags_psico()

    if "psico_disclaimer_visto" not in st.session_state:
        st.session_state["psico_disclaimer_visto"] = True
        modal_aviso_psicotecnico()

    render_header_psicotecnico()

    t_padrao, t_custom, t_palo, t_hist, t_edital, t_enciclo = st.tabs([
        "🎯 Simulado Oficial (Padrão)",
        "⚙️ Personalizar & Treino Isolado",
        "📏 Fiscal Palográfico & NOR",
        "📊 Meu Desempenho",
        "📋 Edital PPRN & Checklist 17/01",
        "📚 Enciclopédia & SATEPSI",
    ])

    with t_padrao:
        render_aba_bateria_padrao()

    with t_custom:
        render_aba_simulado_personalizado()

    with t_palo:
        st.subheader("📏 Estação do Teste Expressivo • Fiscal Virtual com Voz & Calculadora NOR")
        render_fiscal_palografico(modo_bateria=False, key_prefix="aba_palo_main")

    with t_hist:
        render_aba_desempenho()

    with t_edital:
        render_aba_guia_edital()

    with t_enciclo:
        render_aba_enciclopedia()

    render_footer_psicotecnico()
