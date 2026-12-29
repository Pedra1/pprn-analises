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
    RECURSOS_PCD_PROVIDOS,
    TAF_TOTAL_AVALIADOS,
    TAF_TOTAL_ELIMINADOS,
    TAF_REG_ATIVOS,
    TAF_REG_APTOS,
    TAF_REG_GESTANTES,
    TAF_REG_ELIMINADOS,
    TAF_REG_AC_ATIVOS,
    TAF_REG_ETN_RESERVA_ATIVOS,
    TAF_REG_ETN_TOTAL_ATIVOS,
    TAF_REG_PCD_ATIVOS,
    TAF_SJ_AVALIADOS,
    TAF_SJ_APTOS,
)


def render_header():
    """Renderiza o Hero Banner institucional e os cartões com métricas oficiais atualizadas (29/12/2026)."""
    aval_fmt = f"{TAF_TOTAL_AVALIADOS:,}".replace(",", ".")
    reg_ativos_fmt = f"{TAF_REG_ATIVOS:,}".replace(",", ".")
    reg_aptos_fmt = f"{TAF_REG_APTOS:,}".replace(",", ".")
    pct_elim = f"{(TAF_TOTAL_ELIMINADOS / TAF_TOTAL_AVALIADOS) * 100:.1f}%".replace(".", ",")

    st.markdown(f"""<div class="hero-container">
    <div class="hero-badges">
        <span class="badge-pill-amber">
            <i class="bi bi-patch-check-fill"></i> Atualização Oficial • 29/12/2026 • Resultado Preliminar do TAF ({aval_fmt} avaliados)
        </span>
        <span class="badge-pill">
            <i class="bi bi-clock-history"></i> Recursos do TAF: 30 e 31/12/2026 (23h59)
        </span>
    </div>
    <h1 class="hero-title"><i class="bi bi-shield-fill-check hero-title-icon"></i>Portal de Resultados • Polícia Penal RN</h1>
    <p class="hero-subtitle">
        Boletim individual e novas classificações sincronizados com o <strong>Edital de Resultado Preliminar do TAF (29/12/2026)</strong>. Regulares ativos recalculados separadamente; <strong>{TAF_SJ_AVALIADOS} Sub Judice liminares</strong> mantidos em painel próprio.
    </p>
</div>

<div class="kpi-grid-4 header-stat-card">
    <div class="stat-card kpi-accent-blue">
        <div class="stat-label"><i class="bi bi-people-fill"></i> Aprovados Objetiva</div>
        <div class="stat-value">{TOTAL_CANDIDATOS_FMT}</div>
        <div class="stat-sub">Lista objetiva homologada (1.884 regulares TAF)</div>
    </div>
    <div class="stat-card kpi-accent-emerald">
        <div class="stat-label"><i class="bi bi-person-check-fill"></i> Regulares Ativos Pós-TAF</div>
        <div class="stat-value" style="color: #047857 !important;">{reg_ativos_fmt}</div>
        <div class="stat-sub stat-sub-ok">{reg_aptos_fmt} aptos + {TAF_REG_GESTANTES} gestantes • {TAF_REG_ELIMINADOS} inaptos/ausentes</div>
    </div>
    <div class="stat-card kpi-accent-purple">
        <div class="stat-label"><i class="bi bi-bank"></i> Sub Judice Pós-TAF</div>
        <div class="stat-value" style="color: #4338ca !important;">{TAF_SJ_APTOS} <span class="kpi-inline-pill" style="background:#e0e7ff !important; color:#3730a3 !important; border-color:#c7d2fe !important;">de {TAF_SJ_AVALIADOS}</span></div>
        <div class="stat-sub">Tratamento separado (não desloca fila regular)</div>
    </div>
    <div class="stat-card kpi-accent-amber">
        <div class="stat-label"><i class="bi bi-activity"></i> Eliminação Preliminar TAF</div>
        <div class="stat-value" style="color: #0f172a !important;">{pct_elim}</div>
        <div class="stat-sub">{TAF_TOTAL_ELIMINADOS} inaptos/ausentes • vídeos p/ recurso no Avalia</div>
    </div>
</div>

<div class="cutoff-strip header-stat-card">
    <div class="cutoff-pill-card cutoff-blue">
        <div class="cutoff-info">
            <span class="cutoff-label">Ampla (AC) • Ativos Pós-TAF</span>
            <span class="cutoff-sub">Corte inicial {CORTE_TAF_AMPLA} pts (1.074 → {TAF_REG_AC_ATIVOS} ativos)</span>
        </div>
        <div class="cutoff-score">{TAF_REG_AC_ATIVOS} <small>ativos</small></div>
    </div>
    <div class="cutoff-pill-card cutoff-purple">
        <div class="cutoff-info">
            <span class="cutoff-label">Cota Étnica • Ativos Pós-TAF</span>
            <span class="cutoff-sub">Reserva {TAF_REG_ETN_RESERVA_ATIVOS} • Total cota &ge;{CORTE_TAF_ETNICO} pts: {TAF_REG_ETN_TOTAL_ATIVOS}</span>
        </div>
        <div class="cutoff-score">{TAF_REG_ETN_TOTAL_ATIVOS} <small>ativos</small></div>
    </div>
    <div class="cutoff-pill-card cutoff-emerald">
        <div class="cutoff-info">
            <span class="cutoff-label">Cota PCD • Ativos Pós-TAF</span>
            <span class="cutoff-sub">Corte inicial {CORTE_TAF_PCD} pts (534 → {TAF_REG_PCD_ATIVOS} ativos)</span>
        </div>
        <div class="cutoff-score">{TAF_REG_PCD_ATIVOS} <small>ativos</small></div>
    </div>
</div>""", unsafe_allow_html=True)
