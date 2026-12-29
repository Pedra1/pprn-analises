"""
Estação Principal do Módulo de Avaliação Psicológica PPRN (?modulo=psicotecnico).
Arquitetura utilitária, enxuta e focada na folha de simulado, controlada pela
navbar lateral retrátil à esquerda da tela.
"""

import datetime
import streamlit as st

from src.config import VISITANTES_UNICOS_TEXTO
from src.psicotecnico.bateria_engine import render_secao_baterias, render_secao_catalogo
from src.psicotecnico.config_psico import DATA_APLICACAO_PSICO
from src.psicotecnico.desempenho import render_aba_desempenho
from src.psicotecnico.enciclopedia import render_aba_enciclopedia
from src.psicotecnico.guia_edital import render_aba_guia_edital
from src.psicotecnico.planilhas_bancas import render_secao_planilhas_bancas
from src.psicotecnico.testes.palografico_html import render_fiscal_palografico
from src.psicotecnico.wordwall_hub import render_secao_wordwall


TITULOS_SECAO = {
    "baterias": ("Baterias de Simulado", "Simulações completas encadeadas e construtor sob medida (59 modalidades)"),
    "catalogo": ("Catálogo de Testes e Planilhas", "Execução direta de 58 instrumentos interativos: Planilhas BFP/IPHEXA/NEO/IFP-II/EFN-R/CPS/IHS/BDEFS/ESAVI/EATA, Atenção/d2-R/TECON/FDT, Matrizes, BPR-5 Completa/TSP-Blocos e Memória/TEM-R-2"),
    "planilhas": ("Planilhas de Apuração, Médias e Bancas", "Planilha estilo Excel para treino em papel, tabela de tempos/médias de aprovação e baterias históricas por banca"),
    "palografico": ("Estação Palográfica e NOR", "Fiscal sonoro, prancha digital de desenho (mouse/stylus), folha A4 imprimível e análise NOR"),
    "wordwall": ("Prática Wordwall", "15 atividades oficiais embutidas (/embed/) + simuladores nativos cronometrados"),
    "historico": ("Histórico da Sessão", "Registro automático de todos os testes no navegador, curva de evolução e backup JSON"),
    "edital": ("Edital PPRN e Referência Técnica", "Regras oficiais de 17/01/2027, toxicológico, Tabela 15.1 e paradigmas SATEPSI"),
}


def render_meta_tags_psico():
    """Meta tags para compartilhamento direto do módulo de Avaliação Psicológica."""
    st.markdown(
        """
        <meta property="og:type" content="website" />
        <meta property="og:title" content="PPRN • Estação de Simulados da Avaliação Psicológica" />
        <meta property="og:description" content="Baterias cronometradas, Rotas de Atenção, G-38, Raven, WMT-2, D-70, Relógios, BPR-5, TSP, Memória de Faces, Palográfico e Escalas ESAVI/EATA para Policial Penal RN." />
        <meta name="theme-color" content="#0f172a" />
        """,
        unsafe_allow_html=True,
    )


def render_portal_psicotecnico(secao_ativa: str = "baterias"):
    """Renderiza a estação de treino psicotécnico conforme a seção selecionada na sidebar."""
    render_meta_tags_psico()

    hoje = datetime.date.today()
    dias_prova = (DATA_APLICACAO_PSICO - hoje).days
    tag_prova = f"PROVA 17/01/2027 ({dias_prova} DIAS)" if dias_prova > 0 else "PROVA OFICIAL 17/01/2027"

    titulo, subtitulo = TITULOS_SECAO.get(secao_ativa, TITULOS_SECAO["baterias"])

    st.markdown(
        f"""
        <div class="ws-topbar">
            <div class="ws-topbar-left">
                <h1 class="ws-topbar-title">{titulo}</h1>
                <span class="ws-topbar-sub">{subtitulo}</span>
            </div>
            <div class="ws-topbar-meta">
                <span class="ws-tag ws-tag-dark">{tag_prova}</span>
                <span class="ws-tag ws-tag-alert">TOXICOLÓGICO + LÁPIS Nº 2 OBRIGATÓRIOS</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if secao_ativa == "baterias":
        render_secao_baterias()
    elif secao_ativa == "catalogo":
        render_secao_catalogo()
    elif secao_ativa == "planilhas":
        render_secao_planilhas_bancas()
    elif secao_ativa == "palografico":
        render_fiscal_palografico(modo_bateria=False, key_prefix="palo_sec_main")
    elif secao_ativa == "wordwall":
        render_secao_wordwall()
    elif secao_ativa == "historico":
        render_aba_desempenho()
    elif secao_ativa == "edital":
        t_ed, t_ref = st.tabs(["Edital PPRN, Checklist e Tabela 15.1", "Fichas Técnicas dos Testes e Nota Legal"])
        with t_ed:
            render_aba_guia_edital()
        with t_ref:
            render_aba_enciclopedia()
    else:
        render_secao_baterias()

    st.markdown(
        f"""
        <div class="ws-footer">
            <span><strong>PPRN • Estação de Avaliação Psicológica</strong> — Plataforma gratuita e sem fins comerciais de apoio ao candidato.</span>
            <span>{VISITANTES_UNICOS_TEXTO} • Execução vetorial própria baseada nos paradigmas públicos da psicometria (Art. 8º, I e II, Lei nº 9.610/98).</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
