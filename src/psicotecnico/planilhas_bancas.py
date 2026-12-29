"""
Central de Planilhas de Apuração Automática, Parâmetros de Tempo/Médias de Aprovação
e Mapeamento de Testes por Banca Examinadora:
1. Planilha Interativa Estilo Excel para Apuração Rápida (para quem também treina em folhas impressas no papel:
   digita Acertos, Erros e Omissões e obtém Pontos Líquidos pela fórmula exata do teste, Percentil e APTO/INAPTO).
2. Tabela Consolidada de Tempos Oficiais e Parâmetros Práticos para Passar (70+ instrumentos).
3. Mapeamento Histórico de Baterias por Banca Examinadora (Instituto Avalia/AOCP, FGV, CEBRASPE, IADES, VUNESP,
   IBFC, IDECAN, FUMARC, PMSP, PMMG, PMERJ, PMCE) com disparo em 1 clique de bateria simulada da banca.
"""

import random
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components


PARAMETROS_TEMPOS_MEDIAS = [
    # Atenção e Velocidade
    ("TEACO-FF (Atenção Concentrada)", "Atenção", "4 minutos", "Pontos = A - (E + O) • Meta >= 115 pts (~P50–P60)", ("atencao", "teaco_ff")),
    ("TEADI (Atenção Dividida)", "Atenção", "5 minutos", "Pontos = A - (E + O) • Meta >= 120 pts (~P50–P60)", ("atencao", "teadi")),
    ("TEALT (Atenção Alternada)", "Atenção", "2 min 30 seg", "Pontos = A - (E + O) • Meta >= 100 pts (~P60)", ("atencao", "tealt")),
    ("BPA-2 • Atenção Concentrada (AC)", "Atenção", "2 minutos", "Pontos = A - (E + O) • Meta >= 94 pts (60%)", ("atencao", "concentrada")),
    ("BPA-2 • Atenção Dividida (AD)", "Atenção", "4 minutos", "Pontos = A - (E + O) • Meta >= 78 pts (60%)", ("atencao", "dividida")),
    ("BPA-2 • Atenção Alternada (AA)", "Atenção", "2 min 30 seg", "Pontos = A - (E + O) • Meta >= 96 pts (60%)", ("atencao", "alternada")),
    ("AC Vetor (Setas 21×21)", "Atenção", "5 minutos", "Pontos = A - (E + O) • Meta > 98 a 103 pts (Médio-Sup.)", ("atencao", "ac_vetor")),
    ("Teste d2-R (Letra 'd' c/ 2 traços)", "Atenção", "20 seg/linha (~4m40s)", "RL = RB - (E + O) • Alta precisão (%E < 5%)", ("atencao", "d2_r")),
    ("Rotas de Atenção (C / A / D)", "Atenção", "2m / 2m30s / 3m30s", "Pontos = A - (E + O) • Seguir fluxo serpenteado s/ pular", ("atencao", "rota_a")),
    ("TECON 1 / 2 / 3 (Atenção Complexa)", "Atenção", "3 min 30 seg", "Meta > 79 pts (TECON 1), > 84 (TECON 2), > 89 (TECON 3)", ("atencao", "tecon")),
    ("FDT / TEDIF (Cinco Dígitos / Difusa)", "Atenção", "2m a 4×1 min", "Baixo índice de interferência inibitória (<= 4 erros)", ("atencao", "fdt_flex")),
    ("BETA-III • Códigos", "Atenção", "2 minutos", "Ao menos 70 marcações corretas (>= P50)", ("atencao", "beta3_cod")),
    ("Toulouse-Piéron (Quadrados 8 dir.)", "Atenção", "5 minutos", "Pontos = A - (E + O) • Meta >= 100 pts c/ erros < 5%", ("atencao", "toulouse")),
    ("TAC / K-2 TES / TDO (Pares = ou ≠)", "Atenção", "2 a 3 minutos", "Alta velocidade mantendo no máximo 4 erros", ("atencao", "diferenciacao")),
    # Memória
    ("MVR — Memória Visual de Rostos", "Memória", "3–4m estudo + 4–6m teste", "Pontos = A - (E/2 ou E/3) • Evitar chute em rostos incertos", ("memoria", "mvr_faces")),
    ("TSP — Memória (Rostos e Nomes)", "Memória", "2–3m estudo + 3–5m teste", "Meta >= 22/36 acertos (opção '5. Não foi mostrado' frequente)", ("memoria", "tsp_rostos")),
    ("BGFM-4 TMR (Reconhecimento Colorido)", "Memória", "1m estudo + 2m teste", "Acertar > 8 figuras e manter Erros < Acertos", ("memoria", "bgfm_tmr")),
    ("TEM-R-2 (Reconhecimento Ponderado)", "Memória", "1m estudo + 1m teste", "Figuras +1/+2 pts; CADA ERRO desconta 3 pts • Meta >= 50%", ("memoria", "tem_r2")),
    ("Memória F / TMV (Objetos e Detalhes)", "Memória", "2–3m estudo + 2–5m teste", "Atenção máxima a espelhamentos e detalhes • Meta > 60%", ("memoria", "memoria_f")),
    ("TEPIC-M (Memória Pictórica Ar/Solo/Água)", "Memória", "1m estudo + 2m teste", "Meta >= 18 elementos corretos nos 3 setores", ("memoria", "pictorica")),
    # Raciocínio e Inteligência
    ("G-36 (Matrizes Não-Verbais)", "Raciocínio", "30 minutos", "Meta policial > 25 de 36 acertos (>= P50)", ("raciocinio_nv", "g36")),
    ("G-38 (Matrizes Não-Verbais)", "Raciocínio", "30 minutos", "Meta policial >= 26 de 38 acertos (>= P50)", ("raciocinio_nv", "g38")),
    ("Raven — Matrizes Progressivas", "Raciocínio", "30 minutos", "Meta policial >= 26 de 36 acertos (Séries A–E)", ("raciocinio_nv", "raven")),
    ("WMT-2 — Matrizes de Viena", "Raciocínio", "25 a 30 minutos", "Meta policial >= 9 a 11 de 18 acertos", ("raciocinio_nv", "wmt2")),
    ("BETA-III • Matricial", "Raciocínio", "5 minutos", "Acertar mais de 17 de 25 itens sob velocidade", ("raciocinio_nv", "beta3")),
    ("R-1 (Forma B)", "Raciocínio", "30 minutos", "Meta policial > 30 de 40 acertos", ("raciocinio_nv", "r1_b")),
    ("TIG-NV (Tríades de Classificação)", "Raciocínio", "30 minutos", "Meta policial >= 21 de 30 acertos", ("raciocinio_nv", "tig_nv")),
    ("D-70 (Teste dos Dominós)", "Raciocínio", "25 minutos", "Meta policial > 28 a 31 de 44 pedras (topo e base exatos)", ("raciocinio_nv", "d70")),
    ("Relógios (Forma C — BGFM-4)", "Raciocínio", "20 minutos", "Meta policial >= 22 de 35 itens", ("raciocinio_nv", "relogios_c")),
    ("MIG (Medida de Inteligência Geral)", "Raciocínio", "15 minutos", "Meta policial >= 18 de 28 itens", ("raciocinio_nv", "mig")),
    ("TRI — Teste Rápido de Inteligência", "Raciocínio", "5 minutos", "Meta >= 10 de 15 matrizes rápidas", ("raciocinio_nv", "tri_visual")),
    ("TRL — Teste de Raciocínio Lógico", "Raciocínio", "10 minutos", "Meta >= 9 de 15 tarefas visuais", ("raciocinio_nv", "trl")),
    ("BPR-5 • RA (Raciocínio Abstrato)", "Raciocínio", "12 minutos", "Meta >= 18 a 20 de 25 acertos", ("bpr_tsp", "bpr5_ra")),
    ("BPR-5 • RE (Raciocínio Espacial 3D)", "Raciocínio", "18 minutos", "Meta >= 15 a 16 de 20 cubos planificados", ("bpr_tsp", "bpr5_re")),
    ("BPR-5 • RM (Raciocínio Mecânico)", "Raciocínio", "15 minutos", "Meta >= 14 a 16 de 20 problemas físicos", ("bpr_tsp", "bpr5_rm")),
    ("BPR-5 • RN (Raciocínio Numérico)", "Raciocínio", "18 minutos", "Meta >= 14 a 15 de 20 séries duplas (ambos os termos)", ("bpr_tsp", "bpr5_rn")),
    ("BPR-5 • RV (Raciocínio Verbal)", "Raciocínio", "10 minutos", "Meta >= 18 a 19 de 25 analogias", ("bpr_tsp", "bpr5_rv")),
    ("TSP — Blocos (Contagem 3D)", "Raciocínio", "5 minutos", "Meta 75% = >= 18 de 24 pilhas isométricas", ("bpr_tsp", "tsp_blocos")),
    ("TSP — Julgamento Rápido", "Raciocínio", "5 minutos", "Meta >= 26 a 30 de 54 séries sob velocidade", ("bpr_tsp", "tsp_julgamento")),
    ("TSP — Fluência Verbal", "Raciocínio", "2 a 4 minutos", "Meta >= 36 a 48 palavras válidas distintas", ("bpr_tsp", "tsp_fluencia")),
    ("V-47 / TIV (Compreensão Verbal)", "Raciocínio", "10 minutos", "Meta >= 19 de 25 itens (~75%)", ("bpr_tsp", "v47")),
    # Personalidade e Expressivos
    ("Palográfico (5 Tempos × 1 min)", "Expressivo", "2m30s treino + 5m teste", "520 a 680 traços • NOR 0,9 a 8,5 • Margens, pressão e base retas", ("palografico", "palo")),
    ("BFP (Bateria Fatorial Big Five)", "Personalidade", "~35 a 40 minutos", "Passar em >= 2 subescalas em ao menos 3 a 4 das 5 escalas gerais", ("personalidade", "bfp")),
    ("IPHEXA (Inventário HEXACO)", "Personalidade", "~30 minutos", "Abertura 20–90 | Amab. >=50 | Consc. 50–90 | Emot. <=40 | Extr. 50–90 | Hon. >=50", ("personalidade", "iphexa")),
    ("NEO-PI-R / NEO-FFI-R", "Personalidade", "~25 a 40 minutos", "Neuroticismo <= P55, Conscienciosidade >= P40, Extrov./Amab. equilibradas", ("personalidade", "neopir")),
    ("IFP-II (13 Necessidades)", "Personalidade", "~35 a 45 minutos", "Passar nas escalas cobradas (Ordem/Persist./Defer. altas; Agress. P25–P70)", ("personalidade", "ifp2")),
    ("EFN-R (Neuroticismo Revisado)", "Personalidade", "~25 minutos", "Todas as subescalas equilibradas até P60 (>= 5 de 6 aptas)", ("personalidade", "efnr")),
    ("CPS (Escala de Comrey)", "Personalidade", "~35 a 45 minutos", "Conformidade/Ordem/Enfrentamento >= P50 + Escala V íntegra", ("personalidade", "cps")),
    ("IHS-2 (Habilidades Sociais)", "Personalidade", "~25 minutos", "Desenvoltura F3 >= P50, Autoexposição F4 >= P45, Autocontrole F5 >= P50", ("personalidade", "ihs")),
    ("BDEFS (Funções Executivas)", "Personalidade", "~20 minutos", "Baixa disfunção executiva (<= P50 nos 5 fatores de autorregulação)", ("personalidade", "bdefs")),
    ("ESAVI-B (Impulsividade)", "Personalidade", "~20 minutos", "F1: 15–30 | F2: 29–39 | F3: 14–22 | F4: 11–19 (>= 3 de 4 fatores)", ("personalidade", "esavi")),
    ("EATA (Tendência à Agressividade)", "Personalidade", "~20 minutos", "Pontuação <= 13 pts (zona estratégica calibrada: 6 a 9 pts)", ("personalidade", "eata")),
    ("BAI-AC (Controle de Ansiedade)", "Personalidade", "~10 minutos", "Pontuação <= 19 pts (ideal mínimo/leve <= 12 pts)", ("personalidade", "beck_bai")),
]


MAPEAMENTO_BANCAS = [
    {
        "id": "avalia_aocp",
        "banca": "Instituto Avalia / Perfil AOCP (PPRN, PPDF, PMDF, PCGO, PMGO, PCES)",
        "concursos": "PPRN 2026/2027 (Edital 002/2026), PPDF 2023/2024, PCGO 2023, PMGO 2023, PMDF 2024",
        "personalidade": "BFP, IFP-II, NEO-PI-R / NEO-FFI-R, Palográfico e ICSPP-RN (Tabela 15.1)",
        "raciocinio": "R-1, BPR-5 RV, V-47, BETA-III Matricial, G-38, TSP (Julgamento e Fluência)",
        "atencao_memoria": "BPA-2 (AC, AD e AA), TEACO-FF, AC Vetor, Rotas (AC/AD/AA), TEPIC-M e TSP-Memória",
        "etapas_preset": [
            ("atencao", "concentrada", "01 • BPA-2 Atenção Concentrada (2m)", 120, 400, "CAPACIDADE ATENCIONAL"),
            ("atencao", "teaco_ff", "02 • TEACO-FF Atenção Vertical (4m)", 240, 360, "CAPACIDADE ATENCIONAL"),
            ("memoria", "pictorica", "03 • TEPIC-M Memória Pictórica (1m + 2m)", 180, 36, "MEMÓRIA"),
            ("raciocinio", "r1_b", "04 • R-1 Forma B Não-Verbal (20 itens • 15m)", 900, 20, "INTELIGÊNCIA GERAL"),
            ("bpr_tsp", "bpr5_rv", "05 • BPR-5 RV Analogias Verbais (20 itens • 8m)", 480, 20, "INTELIGÊNCIA GERAL"),
            ("personalidade", "bfp", "06 • Planilha BFP Big Five (102 itens • 17 Facetas)", 1800, 102, "PERFIL COMPORTAMENTAL"),
        ],
    },
    {
        "id": "fgv_pcrn",
        "banca": "FGV (PCRN, PMCE, PCERJ, PCAM)",
        "concursos": "Polícia Civil RN (PCRN), PMCE, PCERJ (Inspetor/Investigador), PCAM",
        "personalidade": "BFP, Palográfico e NEO-PI Reduzido (NEO-FFI-R)",
        "raciocinio": "BETA-III Matricial, G-36 e Relógios",
        "atencao_memoria": "AC Vetor, TEADI, TEALT, TECON e TSP-Memória",
        "etapas_preset": [
            ("atencao", "ac_vetor", "01 • AC Vetor Setas 21×21 (5m)", 300, 441, "CAPACIDADE ATENCIONAL"),
            ("atencao", "teadi", "02 • TEADI Atenção Dividida (5m)", 300, 450, "CAPACIDADE ATENCIONAL"),
            ("raciocinio", "beta3", "03 • BETA-III Matricial Rápido (25 itens • 5m)", 300, 25, "INTELIGÊNCIA GERAL"),
            ("memoria", "tsp_rostos", "04 • TSP Memória Rostos e Nomes (2m + 3m)", 300, 36, "MEMÓRIA"),
            ("palografico", "padrao_5min", "05 • Palográfico (5×1 min)", 300, 5, "CONTROLE EMOCIONAL"),
            ("personalidade", "bfp", "06 • Planilha BFP Big Five (102 itens)", 1800, 102, "PERFIL COMPORTAMENTAL"),
        ],
    },
    {
        "id": "cebraspe_pf",
        "banca": "CEBRASPE / CESPE (PF, PRF, DEPEN/PPF, PCPE, PCGO, PCSE)",
        "concursos": "Polícia Federal, Polícia Penal Federal (DEPEN), PCPE, PCGO, PCMA, PCSE",
        "personalidade": "BFP, IFP-II, ESAVI-B, EATA, NEO-PI-R e BAI",
        "raciocinio": "WMT-2, BPR-5 (RA, RE, RV), BETA-III Matricial e V-47/TIV",
        "atencao_memoria": "BPA-2 (AC/AD), Rotas/CTA (AC/AD/AA), TEACO-FF, TEADI, TEALT, MVR, Memória F e TMR",
        "etapas_preset": [
            ("atencao", "teaco_ff", "01 • TEACO-FF Atenção Concentrada (4m)", 240, 360, "CAPACIDADE ATENCIONAL"),
            ("atencao", "teadi", "02 • TEADI Atenção Dividida (5m)", 300, 450, "CAPACIDADE ATENCIONAL"),
            ("memoria", "bgfm_tmr", "03 • BGFM-4 TMR Reconhecimento (1m + 2m)", 180, 12, "MEMÓRIA"),
            ("raciocinio", "wmt2", "04 • WMT-2 Matrizes de Viena (18 itens • 25m)", 1500, 18, "INTELIGÊNCIA GERAL"),
            ("personalidade", "esavi", "05 • Planilha ESAVI-B Impulsividade (31 itens)", 720, 31, "CONTROLE DE IMPULSOS"),
            ("personalidade", "eata", "06 • Planilha EATA Agressividade (40 itens)", 720, 40, "AGRESSIVIDADE CONTROLADA"),
        ],
    },
    {
        "id": "iades_pmdf",
        "banca": "IADES (PMDF, PCDF, PMPA, SPTC-GO)",
        "concursos": "PMDF (Soldado e CFO), PCDF (Perito), PMPA, Polícia Científica GO 2023/2024",
        "personalidade": "IPHEXA, IFP-II, BFP, NEO-PI-R e Palográfico",
        "raciocinio": "BPR-5 Completa (RA, RE, RM, RN, RV), TSP-Blocos, D-70, WMT-2 e MIG",
        "atencao_memoria": "TEADI, TEACO-FF, TEALT, TECON 1, AC Vetor, BETA-III Códigos, Memória de Faces e TSP-Memória",
        "etapas_preset": [
            ("atencao", "beta3_cod", "01 • BETA-III Códigos (2m)", 120, 120, "CAPACIDADE ATENCIONAL"),
            ("atencao", "tecon", "02 • TECON Atenção Complexa (3m30s)", 210, 360, "CAPACIDADE ATENCIONAL"),
            ("bpr_tsp", "tsp_blocos", "03 • TSP Blocos 3D (24 pilhas • 5m)", 300, 24, "INTELIGÊNCIA GERAL"),
            ("bpr_tsp", "bpr5_rm", "04 • BPR-5 RM Raciocínio Mecânico (20 itens • 15m)", 900, 20, "INTELIGÊNCIA GERAL"),
            ("memoria", "mvr_faces", "05 • Memória de Faces MVR (3m + 4m)", 420, 36, "MEMÓRIA"),
            ("personalidade", "iphexa", "06 • Planilha IPHEXA HEXACO (85 itens)", 1500, 85, "PERFIL COMPORTAMENTAL"),
        ],
    },
    {
        "id": "ibfc_ppmg",
        "banca": "IBFC & VUNESP (Polícia Penal MG, PCPI, PCSP, PMSP)",
        "concursos": "Polícia Penal MG (AGEPEN-MG), PCPI, PMSP, TJ/Polícias Estaduais",
        "personalidade": "Palográfico, IFP-II, BFP, NEO-PI-R, IPHEXA (PMSP) e ESAVI-B",
        "raciocinio": "BETA-III Matricial, BPR-5 RE, G-36, G-38, R-1 e Relógios",
        "atencao_memoria": "TEACO-FF, TEADI, TEALT, AC Vetor, MVR e Memória F",
        "etapas_preset": [
            ("atencao", "tealt", "01 • TEALT Atenção Alternada (2m30s)", 150, 352, "CAPACIDADE ATENCIONAL"),
            ("raciocinio", "g36", "02 • G-36 Matrizes Não-Verbais (20 itens • 15m)", 900, 20, "INTELIGÊNCIA GERAL"),
            ("bpr_tsp", "bpr5_re", "03 • BPR-5 RE Cubos Espaciais 3D (15 itens • 14m)", 840, 15, "INTELIGÊNCIA GERAL"),
            ("memoria", "memoria_f", "04 • Memória F Objetos e Detalhes (2m + 2m)", 240, 20, "MEMÓRIA"),
            ("personalidade", "ifp2", "05 • Planilha IFP-II 13 Necessidades (52 itens)", 1200, 52, "PERFIL COMPORTAMENTAL"),
        ],
    },
    {
        "id": "idecan_fumarc_pmerj",
        "banca": "IDECAN, FUMARC, PMMG e PMERJ",
        "concursos": "PMMG (2024/2025), PMERJ, PC/PP Bancas IDECAN e FUMARC",
        "personalidade": "IPHEXA, EFN-R, BDEFS (PMERJ), IFP-II e BFP",
        "raciocinio": "TRL, WMT-2, G-36, BETA-III e R-1",
        "atencao_memoria": "Teste d2-R, Rotas de Atenção, FDT/TEDIF, AC Vetor e TEM-R-2",
        "etapas_preset": [
            ("atencao", "d2_r", "01 • Teste d2-R Letra 'd' c/ 2 Traços (4m)", 240, 420, "CAPACIDADE ATENCIONAL"),
            ("atencao", "fdt_flex", "02 • FDT / TEDIF Flexibilidade Inibitória (2m)", 120, 100, "CAPACIDADE ATENCIONAL"),
            ("memoria", "tem_r2", "03 • TEM-R-2 Reconhecimento Ponderado (1m + 1m)", 120, 16, "MEMÓRIA"),
            ("raciocinio", "trl", "04 • TRL Raciocínio Lógico (15 tarefas • 10m)", 600, 15, "INTELIGÊNCIA GERAL"),
            ("personalidade", "bdefs", "05 • Planilha BDEFS Funções Executivas (40 itens)", 900, 40, "CONTROLE DE IMPULSOS"),
        ],
    },
]


def _render_planilha_apuracao_html():
    """Planilha HTML5/JS estilo Excel para apurar baterias resolvidas no papel (TEACO, TEADI, BPA, G-38, BPR-5 etc.)."""
    html_code = r"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<style>
  * { box-sizing: border-box; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }
  body { margin: 0; padding: 2px; background: #f8fafc; color: #0f172a; }
  .wb { background: #ffffff; border: 1px solid #94a3b8; border-radius: 6px; overflow: hidden; }
  .hdr {
    background: #14532d; color: #ffffff; padding: 9px 14px;
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 8px;
  }
  .btn {
    cursor: pointer; border-radius: 4px; font-weight: 700; font-size: 0.76rem;
    padding: 5px 10px; border: 1px solid rgba(255,255,255,0.25); background: #166534; color: #fff;
  }
  .btn:hover { background: #15803d; }
  .wrap { max-height: 530px; overflow-y: auto; }
  table { width: 100%; border-collapse: collapse; font-size: 0.79rem; }
  thead th {
    position: sticky; top: 0; z-index: 4; background: #e2e8f0; color: #0f172a;
    border: 1px solid #94a3b8; padding: 6px 6px; font-size: 0.71rem; text-transform: uppercase;
  }
  tbody td { border: 1px solid #cbd5e1; padding: 4px 7px; vertical-align: middle; }
  tbody tr:hover { background: #f8fafc; }
  .rn { background: #f1f5f9; text-align: center; font-family: ui-monospace, monospace; font-weight: 700; color: #475569; width: 36px; }
  .in-cell {
    width: 68px; height: 26px; border: 1px solid #94a3b8; border-radius: 3px;
    text-align: center; font-family: ui-monospace, Consolas, monospace; font-weight: 800;
    font-size: 0.84rem; background: #fffbeb; color: #0f172a; outline: none;
  }
  .in-cell:focus { border: 2px solid #2563eb; background: #eff6ff; }
  .num { font-family: ui-monospace, Consolas, monospace; font-weight: 800; text-align: center; }
  .apto { background: #dcfce7; color: #166534; font-weight: 800; text-align: center; font-family: ui-monospace, monospace; }
  .inapto { background: #fee2e2; color: #991b1b; font-weight: 800; text-align: center; font-family: ui-monospace, monospace; }
  .pend { background: #f1f5f9; color: #64748b; text-align: center; font-family: ui-monospace, monospace; font-size: 0.73rem; }
</style>
</head>
<body>
<div class="wb">
  <div class="hdr">
    <div>
      <strong style="font-size:0.9rem;">PLANILHA DE APURAÇÃO AUTOMÁTICA (TREINO EM FOLHA IMPRESSA / PAPEL)</strong>
      <div style="font-size:0.74rem; color:#dcfce7;">Digite Acertos (Col. C), Erros (Col. D) e Omissões (Col. E) — cálculo instantâneo estilo PROCV/VLOOKUP salvo no navegador.</div>
    </div>
    <div style="display:flex; gap:6px; flex-wrap:wrap;">
      <button class="btn" onclick="exportCsv()">Exportar .CSV (Excel)</button>
      <button class="btn" style="background:#7f1d1d;" onclick="clearAll()">Zerar Células</button>
    </div>
  </div>
  <div class="wrap">
    <table>
      <thead>
        <tr>
          <th class="rn">#</th>
          <th>A • TESTE / FOLHA IMPRESSA</th>
          <th style="width:92px;">B • FÓRMULA</th>
          <th style="width:76px;">C • ACERTOS</th>
          <th style="width:76px;">D • ERROS</th>
          <th style="width:76px;">E • OMISSÕES</th>
          <th style="width:82px;">F • PONTOS</th>
          <th style="width:82px;">G • PERCENTIL</th>
          <th style="width:128px;">H • REFERÊNCIA</th>
          <th style="width:92px;">I • RESULTADO</th>
        </tr>
      </thead>
      <tbody id="tbBody"></tbody>
    </table>
  </div>
</div>

<script>
const KEY = 'pprn_psico_planilha_apuracao_v1';
// [id, nome, formulaType, metaPts, maxRef, refLabel]
// formulaType: 'att' => A-(E+O) | 'sub' => A-E | 'mvr' => A-floor(E/2) | 'temr2' => A-3*E | 'raw' => A
const ROWS = [
  ['teaco', 'TEACO-FF (Atenção Concentrada • 4 min)', 'att', 105, 180, '>= 105 pts (P50+)'],
  ['teadi', 'TEADI (Atenção Dividida • 5 min)', 'att', 110, 180, '>= 110 pts (P50+)'],
  ['tealt', 'TEALT (Atenção Alternada • 2m30s)', 'att', 95, 160, '>= 95 pts (P50+)'],
  ['bpa_ac', 'BPA-2 • Atenção Concentrada (2 min)', 'att', 90, 140, '>= 90 a 94 pts'],
  ['bpa_ad', 'BPA-2 • Atenção Dividida (4 min)', 'att', 75, 140, '>= 75 a 78 pts'],
  ['bpa_aa', 'BPA-2 • Atenção Alternada (2m30s)', 'att', 90, 140, '>= 90 a 96 pts'],
  ['ac_vet', 'AC Vetor (Setas • 5 min)', 'att', 98, 145, '>= 98 pts'],
  ['d2_r', 'Teste d2-R (Letra d c/ 2 traços)', 'att', 135, 220, '>= 135 pts líquidos'],
  ['rotas', 'Rotas de Atenção (C / A / D)', 'att', 52, 90, '>= 52 pts líquidos'],
  ['tecon', 'TECON 1 / 2 / 3 (3m30s)', 'att', 80, 130, '>= 80 pts'],
  ['beta_cod', 'BETA-III • Códigos (2 min)', 'sub', 70, 120, '>= 70 marcações'],
  ['mvr', 'MVR / Memória de Faces (Pares)', 'mvr', 18, 36, '>= 18 líq. (A - E/2)'],
  ['tsp_mem', 'TSP — Memória (Rostos e Nomes)', 'raw', 22, 36, '>= 22 acertos'],
  ['tmr', 'BGFM-4 TMR (12 figuras • 1m+2m)', 'sub', 8, 12, '>= 8 líq. (E < A)'],
  ['tem_r2', 'TEM-R-2 (Pontos ganhos em C, Erros em D)', 'temr2', 11, 22, '>= 11 pts (C - 3×D)'],
  ['g36', 'G-36 (Matrizes • 36 itens / 30 min)', 'raw', 25, 36, '>= 25 acertos'],
  ['g38', 'G-38 (Matrizes • 38 itens / 30 min)', 'raw', 26, 38, '>= 26 acertos'],
  ['raven', 'Raven Geral (36 itens / 30 min)', 'raw', 26, 36, '>= 26 acertos'],
  ['wmt2', 'WMT-2 Matrizes de Viena (18 itens)', 'raw', 9, 18, '>= 9 acertos'],
  ['beta_mat', 'BETA-III • Matricial (25 itens / 5 min)', 'raw', 17, 25, '>= 17 acertos'],
  ['r1', 'R-1 Forma B (40 itens / 30 min)', 'raw', 30, 40, '>= 30 acertos'],
  ['tig', 'TIG-NV (30 itens / 30 min)', 'raw', 21, 30, '>= 21 acertos'],
  ['d70', 'D-70 Dominós (44 itens / 25 min)', 'raw', 29, 44, '>= 29 acertos'],
  ['bpr_ra', 'BPR-5 • RA Abstrato (25 itens / 12m)', 'raw', 19, 25, '>= 19 acertos'],
  ['bpr_re', 'BPR-5 • RE Espacial 3D (20 itens / 18m)', 'raw', 15, 20, '>= 15 acertos'],
  ['bpr_rm', 'BPR-5 • RM Mecânico (25 itens / 15m)', 'raw', 15, 25, '>= 15 acertos'],
  ['bpr_rn', 'BPR-5 • RN Numérico (20 itens / 18m)', 'raw', 14, 20, '>= 14 acertos'],
  ['bpr_rv', 'BPR-5 • RV Verbal (25 itens / 10m)', 'raw', 18, 25, '>= 18 acertos'],
  ['tsp_bl', 'TSP — Blocos 3D (24 itens / 5m)', 'raw', 18, 24, '>= 18 acertos'],
  ['v47', 'V-47 Verbal (47 itens / 10m)', 'raw', 35, 47, '>= 35 acertos']
];

let saved = {};
try { saved = JSON.parse(localStorage.getItem(KEY) || '{}'); } catch(e) { saved = {}; }

function fLabel(ft) {
  if (ft === 'att') return 'C - (D+E)';
  if (ft === 'sub') return 'C - D';
  if (ft === 'mvr') return 'C - INT(D/2)';
  if (ft === 'temr2') return 'C - 3×D';
  return '= C';
}

function calcRow(ft, c, d, e, meta, maxR) {
  let pts = c;
  if (ft === 'att') pts = c - (d + e);
  else if (ft === 'sub') pts = c - d;
  else if (ft === 'mvr') pts = c - Math.floor(d / 2);
  else if (ft === 'temr2') pts = c - 3 * d;

  // Percentil estimado ancorado em meta -> P50 e maxR -> P98
  let pct = 1;
  if (pts <= 0) pct = 1;
  else if (pts < meta) pct = Math.max(5, Math.round((pts / Math.max(1, meta)) * 45));
  else {
    const span = Math.max(1, maxR - meta);
    pct = Math.min(99, 50 + Math.round(((pts - meta) / span) * 48));
  }
  return { pts, pct, ok: pts >= meta };
}

function buildTable() {
  let h = '';
  ROWS.forEach((r, idx) => {
    const [id, nm, ft, meta, maxR, refT] = r;
    const st = saved[id] || { c: '', d: '', e: '' };
    h += `<tr>
      <td class="rn">${idx + 1}</td>
      <td><strong>${nm}</strong></td>
      <td class="num" style="font-size:0.72rem;color:#475569;">${fLabel(ft)}</td>
      <td style="text-align:center;"><input type="number" class="in-cell" id="c_${idx}" value="${st.c}" oninput="upd(${idx})" onkeydown="nav(event,${idx},'c')" /></td>
      <td style="text-align:center;"><input type="number" class="in-cell" id="d_${idx}" value="${st.d}" oninput="upd(${idx})" onkeydown="nav(event,${idx},'d')" /></td>
      <td style="text-align:center;"><input type="number" class="in-cell" id="e_${idx}" value="${st.e}" oninput="upd(${idx})" onkeydown="nav(event,${idx},'e')" /></td>
      <td class="num" id="pts_${idx}">—</td>
      <td class="num" id="pct_${idx}">—</td>
      <td class="num" style="font-size:0.74rem;color:#334155;">${refT}</td>
      <td class="pend" id="res_${idx}">EM BRANCO</td>
    </tr>`;
  });
  document.getElementById('tbBody').innerHTML = h;
  ROWS.forEach((_, idx) => renderCalc(idx));
}

function upd(idx) {
  const id = ROWS[idx][0];
  const c = document.getElementById('c_' + idx).value;
  const d = document.getElementById('d_' + idx).value;
  const e = document.getElementById('e_' + idx).value;
  saved[id] = { c, d, e };
  try { localStorage.setItem(KEY, JSON.stringify(saved)); } catch(err) {}
  renderCalc(idx);
}

function renderCalc(idx) {
  const [id, , ft, meta, maxR] = ROWS[idx];
  const st = saved[id] || { c: '', d: '', e: '' };
  const ptsEl = document.getElementById('pts_' + idx);
  const pctEl = document.getElementById('pct_' + idx);
  const resEl = document.getElementById('res_' + idx);
  if (String(st.c).trim() === '') {
    ptsEl.textContent = '—'; pctEl.textContent = '—';
    resEl.className = 'pend'; resEl.textContent = 'EM BRANCO';
    return;
  }
  const c = parseInt(st.c || '0', 10) || 0;
  const d = parseInt(st.d || '0', 10) || 0;
  const e = parseInt(st.e || '0', 10) || 0;
  const out = calcRow(ft, c, d, e, meta, maxR);
  ptsEl.textContent = out.pts;
  pctEl.textContent = 'P' + out.pct;
  resEl.className = out.ok ? 'apto' : 'inapto';
  resEl.textContent = out.ok ? 'APTO' : 'INAPTO';
}

function nav(ev, idx, col) {
  if (ev.key === 'ArrowDown' || ev.key === 'Enter') {
    ev.preventDefault();
    const n = document.getElementById(col + '_' + (idx + 1));
    if (n) { n.focus(); n.select(); }
  } else if (ev.key === 'ArrowUp') {
    ev.preventDefault();
    const p = document.getElementById(col + '_' + (idx - 1));
    if (p) { p.focus(); p.select(); }
  }
}

function clearAll() {
  saved = {};
  try { localStorage.removeItem(KEY); } catch(e) {}
  buildTable();
}

function exportCsv() {
  let csv = '\uFEFF#;Teste;Formula;Acertos;Erros;Omissoes;Pontos;Percentil;Referencia;Resultado\n';
  ROWS.forEach((r, idx) => {
    const [id, nm, ft, meta, maxR, refT] = r;
    const st = saved[id] || { c: '', d: '', e: '' };
    const pts = document.getElementById('pts_' + idx).textContent;
    const pct = document.getElementById('pct_' + idx).textContent;
    const res = document.getElementById('res_' + idx).textContent;
    csv += `${idx+1};"${nm}";"${fLabel(ft)}";${st.c};${st.d};${st.e};${pts};${pct};"${refT}";${res}\n`;
  });
  const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url; a.download = 'Planilha_Apuracao_Psicotecnico_PPRN.csv';
  document.body.appendChild(a); a.click(); document.body.removeChild(a);
  URL.revokeObjectURL(url);
}

buildTable();
</script>
</body>
</html>"""
    components.html(html_code, height=620, scrolling=False)


def render_secao_planilhas_bancas():
    """Renderiza a central de Planilhas de Apuração, Tempos/Médias e Mapeamento de Bancas."""
    t_ap, t_med, t_ban = st.tabs([
        "Planilha de Apuração Automática (Papel ➔ Excel)",
        "Tempos Oficiais e Médias para Passar (53 Testes)",
        "Testes por Banca Examinadora (Simular Banca)",
    ])

    with t_ap:
        st.markdown(
            """
            <div class="ws-panel" style="padding:0.75rem 1rem; margin-bottom:0.5rem;">
                <div style="font-size:0.83rem; color:#334155; line-height:1.45;">
                    <strong>Treinou em folha impressa com lápis/caneta?</strong> Lance seus números de <strong>Acertos</strong>,
                    <strong>Erros</strong> e <strong>Omissões</strong> diretamente nas células amarelas abaixo para apurar sua nota líquida,
                    percentil estimado e parecer <strong>APTO / INAPTO</strong> (salvo automaticamente no seu navegador).
                    Para inventários de personalidade (<strong>BFP, IPHEXA, NEO-PI-R, IFP-II, EFN-R, CPS, IHS, BDEFS, ESAVI, EATA, BAI</strong>),
                    abra o <strong>Catálogo de Testes</strong> para usar a planilha completa item a item com opção de <em>Colar Coluna</em>.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        _render_planilha_apuracao_html()

    with t_med:
        c_f1, c_f2 = st.columns([1.2, 2.2])
        with c_f1:
            cat_sel = st.selectbox(
                "Filtrar por Área:",
                options=["Todas as Áreas", "Atenção", "Memória", "Raciocínio", "Personalidade", "Expressivo"],
                key="flt_med_cat",
            )
        with c_f2:
            q_txt = st.text_input(
                "Buscar instrumento (ex.: TEACO, BFP, IPHEXA, WMT-2, BPR-5, D2...):",
                placeholder="Digite sigla ou nome do teste...",
                key="flt_med_q",
            ).strip().lower()

        filtrados = [
            row for row in PARAMETROS_TEMPOS_MEDIAS
            if (cat_sel == "Todas as Áreas" or row[1] == cat_sel)
            and (not q_txt or q_txt in row[0].lower() or q_txt in row[3].lower())
        ]

        df_med = pd.DataFrame([
            {
                "Instrumento / Paradigma": r[0],
                "Família": r[1],
                "Tempo Oficial": r[2],
                "Fórmula e Parâmetro Prático de Aprovação": r[3],
            }
            for r in filtrados
        ])
        st.dataframe(df_med, width="stretch", hide_index=True)

        st.markdown("##### Abrir Simulador Direto a partir desta Lista")
        c_sel, c_btn = st.columns([2.8, 1.2])
        with c_sel:
            escolha = st.selectbox(
                "Escolha o instrumento para abrir na estação:",
                options=list(range(len(filtrados))) if filtrados else [0],
                format_func=lambda i: f"[{filtrados[i][1]}] {filtrados[i][0]} — {filtrados[i][2]}" if filtrados else "Nenhum item",
                key="sel_launch_from_med",
                label_visibility="collapsed",
            )
        with c_btn:
            if filtrados and st.button("Abrir Simulador Online ➔", type="primary", width="stretch", key="btn_go_med_sim"):
                fam_dst, sub_dst = filtrados[escolha][4]
                if fam_dst == "palografico":
                    st.session_state["psico_secao_ativa"] = "palografico"
                else:
                    st.session_state["psico_catalogo_preset"] = (fam_dst, sub_dst)
                    st.session_state["psico_secao_ativa"] = "catalogo"
                st.rerun()

    with t_ban:
        st.markdown(
            """
            <div class="ws-panel" style="padding:0.75rem 1rem;">
                <div class="ws-panel-header">
                    <span class="ws-panel-title">Histórico Real de Baterias por Banca Examinadora</span>
                    <span class="ws-code">ESTUDO DE CONCURSOS</span>
                </div>
                <div style="font-size:0.83rem; color:#334155;">
                    Levantamento consolidado das baterias aplicadas pelas principais bancas policiais do país.
                    Clique em <strong>Simular Bateria desta Banca</strong> para iniciar imediatamente a sequência cronometrada correspondente.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        for row_start in range(0, len(MAPEAMENTO_BANCAS), 2):
            row_items = MAPEAMENTO_BANCAS[row_start:row_start + 2]
            cols_b = st.columns(2, gap="medium")
            for col_idx, b in enumerate(row_items):
                idx = row_start + col_idx
                with cols_b[col_idx]:
                    with st.container(border=True):
                        st.markdown(
                            f"""
                            <div class="eq-card-body">
                                <div class="ws-panel-header">
                                    <span class="ws-panel-title">{b['banca']}</span>
                                </div>
                                <div style="font-size:0.76rem; color:#64748b; margin-bottom:8px;">
                                    <strong>Certames mapeados:</strong> {b['concursos']}
                                </div>
                                <div class="eq-card-list" style="font-size:0.8rem; color:#1e293b; line-height:1.5;">
                                    <div><strong>Personalidade:</strong> {b['personalidade']}</div>
                                    <div style="margin-top:4px;"><strong>Raciocínio:</strong> {b['raciocinio']}</div>
                                    <div style="margin-top:4px;"><strong>Atenção & Memória:</strong> {b['atencao_memoria']}</div>
                                </div>
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )
                        if st.button(
                            f"Simular Bateria • {b['banca'].split('(')[0].strip()} ({len(b['etapas_preset'])} provas)",
                            key=f"btn_sim_banca_{b['id']}",
                            type="primary" if idx == 0 else "secondary",
                            width="stretch",
                        ):
                            etapas = []
                            for ordem, (tp, sub, tit, t_seg, q_it, comp) in enumerate(b["etapas_preset"], start=1):
                                et = {
                                    "ordem": ordem,
                                    "tipo": tp,
                                    "subtipo": sub,
                                    "titulo": tit,
                                    "tempo_seg": t_seg,
                                    "qtd_itens": q_it,
                                    "permitir_anulacao": True,
                                    "competencia_edital": comp,
                                }
                                if tp == "memoria":
                                    tm = 60 if t_seg <= 180 else 120
                                    et["tempo_memo_seg"] = tm
                                    et["tempo_evoc_seg"] = max(60, t_seg - tm)
                                etapas.append(et)
                            st.session_state["psico_bateria_padrao_ativa"] = {
                                "nome": b["banca"].split("(")[0].strip(),
                                "corte_percentil": 30,
                                "etapas": etapas,
                                "etapa_idx": 0,
                                "resultados": [],
                                "seed_base": random.randint(100000, 9999999),
                            }
                            st.session_state["psico_secao_ativa"] = "baterias"
                            st.rerun()
