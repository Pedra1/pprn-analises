"""
Componente de Cabeçalho (Hero Banner e Métricas Oficiais de 04/11/2026).
"""

import streamlit as st
from src.config import (
    TOTAL_CANDIDATOS,
    TOTAL_CANDIDATOS_FMT,
    TOTAL_AMPLA_FMT,
    TOTAL_AMPLA_PURA,
    TOTAL_ETNICO_APTOS,
    TOTAL_ETNICO_INAPTOS,
    PCT_ETNICO_APTOS,
    PCT_ETNICO_INAPTOS,
    TOTAL_PCD_APTOS,
    TOTAL_PCD_INAPTOS,
    PCT_PCD_APTOS,
    PCT_PCD_INAPTOS,
    TOTAL_CONVOCADOS_TAF_OFICIAL,
    TOTAL_CONVOCADOS_AMPLA_OFICIAL,
    TOTAL_CONVOCADOS_ETNICO_OFICIAL,
    TOTAL_CONVOCADOS_PCD_OFICIAL,
    TOTAL_CONVOCADOS_SUB_JUDICE,
    CORTE_TAF_AMPLA,
    CORTE_TAF_ETNICO,
    CORTE_TAF_PCD,
    ACURACIA_GLOBAL_OFICIAL,
    TOTAL_ACERTOS_OFICIAL,
    RECURSOS_ETNICO_PROVIDOS,
    RECURSOS_PCD_PROVIDOS
)


def render_header():
    """Renderiza o Hero Banner institucional e os cartões com métricas oficiais atualizadas (20/12/2026)."""
    etnico_fmt = f"{TOTAL_ETNICO_APTOS:,}".replace(",", ".")
    taf_fmt = f"{TOTAL_CONVOCADOS_TAF_OFICIAL:,}".replace(",", ".")

    st.markdown(f"""<div class="hero-container">
    <div class="hero-badges">
        <span class="badge-pill-amber">
            <i class="bi bi-patch-check-fill"></i> Atualização Oficial • 20/12/2026 • {TOTAL_CONVOCADOS_SUB_JUDICE} Liminares Sub Judice
        </span>
        <span class="badge-pill">
            <i class="bi bi-shield-check"></i> Acurácia Comprovada: 99,1%
        </span>
    </div>
    <h1 class="hero-title"><i class="bi bi-shield-fill-check hero-title-icon"></i>Portal de Resultados • Polícia Penal RN</h1>
    <p class="hero-subtitle">
        Boletim individual sincronizado com os <strong>Editais de Cumprimento Liminar até 20/12/2026 ({TOTAL_CONVOCADOS_SUB_JUDICE} Sub Judice)</strong>, <strong>Nota Técnica dos Locais do TAF (11/12)</strong>, <strong>Adaptações Pós-Recursos (14/12)</strong> e <strong>Republicação Oficial do TAF (19 e 20/12/2026)</strong>.
    </p>
</div>

<div class="kpi-grid-4 header-stat-card">
    <div class="stat-card kpi-accent-blue">
        <div class="stat-label"><i class="bi bi-people-fill"></i> Total Aprovados</div>
        <div class="stat-value">{TOTAL_CANDIDATOS_FMT}</div>
        <div class="stat-sub">100% da lista objetiva homologada</div>
    </div>
    <div class="stat-card kpi-accent-purple">
        <div class="stat-label"><i class="bi bi-person-fill-check"></i> Heteroidentificação Étnica</div>
        <div class="stat-value" style="color: #6d28d9 !important;">{etnico_fmt}</div>
        <div class="stat-sub stat-sub-ok">+{RECURSOS_ETNICO_PROVIDOS} recursos deferidos em 04/11</div>
    </div>
    <div class="stat-card kpi-accent-emerald">
        <div class="stat-label"><i class="bi bi-universal-access"></i> Perícia Médica PCD</div>
        <div class="stat-value" style="color: #047857 !important;">{TOTAL_PCD_APTOS}</div>
        <div class="stat-sub stat-sub-ok">+{RECURSOS_PCD_PROVIDOS} recursos deferidos em 04/11</div>
    </div>
    <div class="stat-card kpi-accent-amber">
        <div class="stat-label"><i class="bi bi-award-fill"></i> Convocados TAF (Oficial)</div>
        <div class="stat-value" style="color: #0f172a !important;">{taf_fmt} <span class="kpi-inline-pill">+{TOTAL_CONVOCADOS_SUB_JUDICE} SJ</span></div>
        <div class="stat-sub">1.074 Ampla • 276 Cota • 534 PCD</div>
    </div>
</div>

<div class="cutoff-strip header-stat-card">
    <div class="cutoff-pill-card cutoff-blue">
        <div class="cutoff-info">
            <span class="cutoff-label">Corte TAF • Ampla Concorrência</span>
            <span class="cutoff-sub">1.074 convocados oficiais (Top 960 + empates)</span>
        </div>
        <div class="cutoff-score">{CORTE_TAF_AMPLA} <small>pts</small></div>
    </div>
    <div class="cutoff-pill-card cutoff-purple">
        <div class="cutoff-info">
            <span class="cutoff-label">Corte TAF • Cota Étnica (PPP)</span>
            <span class="cutoff-sub">276 convocados oficiais na reserva de cota</span>
        </div>
        <div class="cutoff-score">{CORTE_TAF_ETNICO} <small>pts</small></div>
    </div>
    <div class="cutoff-pill-card cutoff-emerald">
        <div class="cutoff-info">
            <span class="cutoff-label">Corte TAF • Cota PCD</span>
            <span class="cutoff-sub">100% dos laudos deferidos vão ao TAF (534)</span>
        </div>
        <div class="cutoff-score">{CORTE_TAF_PCD} <small>pts</small></div>
    </div>
</div>""", unsafe_allow_html=True)
