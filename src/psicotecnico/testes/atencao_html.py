"""
Estação HTML5 / SVG / JS de Baixa Latência para Testes Cronometrados de Atenção:
- AC Clássico (Setas/Vetores 21x21 = 441 estímulos, 5m00s, 3 alvos fixos)
- BPA-2 AC (Concentrada: 400 estímulos, 2m00s, 1 alvo fixo)
- BPA-2 AD (Dividida: 400 estímulos, 4m00s, 3 alvos simultâneos)
- BPA-2 AA (Alternada: 400 estímulos, 2m30s, alvo variável por linha)
- Rotas de Atenção — Rota C (Concentrada em rota serpenteada de 240 itens / 30x8, 2m00s)
- Rotas de Atenção — Rota D (Dividida em rota serpenteada de 240 itens / 30x8, 3m30s)
- Rotas de Atenção — Rota A (Alternada por gatilho azul na rota serpenteada de 240 itens, 2m30s)
- TAC / TES / TDO — Diferenciação Perceptual Rápida de Pares (80 pares, 2m00s, alerta rigoroso E > 4)

Fórmula padrão: P = A - (E + O), contabilizando omissões apenas até o último estímulo
efetivamente percorrido na ordem real de varredura (linear ou serpenteada).
"""

import json
import streamlit as st
import streamlit.components.v1 as components


SUBTIPOS_ATENCAO_INFO = {
    "ac_vetor": {
        "nome": "AC Clássico — Setas e Vetores (21×21)",
        "sigla": "AC-VET",
        "tempo_padrao": 300,
        "itens_padrao": 441,
        "cols": 21,
        "familia": "Paradigma Cambraia (AC)",
        "descricao": (
            "Grade 21×21 de pontas de seta orientadas. Risque da esquerda para a direita, "
            "linha por linha, todas as ocorrências idênticas aos 3 modelos do topo."
        ),
    },
    "concentrada": {
        "nome": "BPA-2 • Atenção Concentrada (1 Alvo Fixo)",
        "sigla": "BPA-AC",
        "tempo_padrao": 120,
        "itens_padrao": 400,
        "cols": 20,
        "familia": "Paradigma Rueda (BPA-2)",
        "descricao": (
            "Varredura contínua linha a linha (20×20). Risque todas as figuras idênticas "
            "ao único modelo-alvo destacado no cabeçalho em 2 minutos."
        ),
    },
    "dividida": {
        "nome": "BPA-2 • Atenção Dividida (3 Alvos Simultâneos)",
        "sigla": "BPA-AD",
        "tempo_padrao": 240,
        "itens_padrao": 400,
        "cols": 20,
        "familia": "Paradigma Rueda (BPA-2)",
        "descricao": (
            "Busque e risque simultaneamente qualquer ocorrência dos 3 modelos-alvo "
            "distintos apresentados no quadro superior (4 minutos)."
        ),
    },
    "alternada": {
        "nome": "BPA-2 • Atenção Alternada (Alvo por Linha)",
        "sigla": "BPA-AA",
        "tempo_padrao": 150,
        "itens_padrao": 400,
        "cols": 20,
        "familia": "Paradigma Rueda (BPA-2)",
        "descricao": (
            "A cada nova linha horizontal, observe o modelo-alvo exclusivo impresso na margem "
            "esquerda e risque todas as ocorrências iguais a ele naquela linha (2m30s)."
        ),
    },
    "rota_c": {
        "nome": "Rotas de Atenção — Rota C (Concentrada Serpenteada)",
        "sigla": "ROTA-C",
        "tempo_padrao": 120,
        "itens_padrao": 240,
        "cols": 8,
        "familia": "Paradigma Rotas de Atenção",
        "descricao": (
            "Siga rigorosamente o trajeto contínuo em zigue-zague (linha ímpar da esquerda p/ direita, "
            "curva e linha par da direita p/ esquerda, de INÍCIO até PARE) riscando o símbolo-alvo fixo."
        ),
    },
    "rota_d": {
        "nome": "Rotas de Atenção — Rota D (Dividida Serpenteada)",
        "sigla": "ROTA-D",
        "tempo_padrao": 210,
        "itens_padrao": 240,
        "cols": 8,
        "familia": "Paradigma Rotas de Atenção",
        "descricao": (
            "Percorra o trajeto serpenteado contínuo de 240 posições cancelando simultaneamente "
            "os 2 símbolos-alvo indicados no cabeçalho."
        ),
    },
    "rota_a": {
        "nome": "Rotas de Atenção — Rota A (Alternada por Gatilho na Rota)",
        "sigla": "ROTA-A",
        "tempo_padrao": 150,
        "itens_padrao": 240,
        "cols": 8,
        "familia": "Paradigma Rotas de Atenção",
        "descricao": (
            "Siga a rota serpenteada. Sempre que encontrar um símbolo destacado com ANEL AZUL (gatilho), "
            "ele passa a ser o novo alvo que você deve riscar até o próximo gatilho azul!"
        ),
    },
    "diferenciacao": {
        "nome": "TAC / TES / TDO — Diferenciação Rápida de Pares",
        "sigla": "TAC-TDO",
        "tempo_padrao": 120,
        "itens_padrao": 80,
        "cols": 2,
        "familia": "Paradigma Velocidade Perceptual",
        "descricao": (
            "Compare os dois códigos/conjuntos de cada par e assinale '=' (idênticos) ou '≠' (diferentes). "
            "Critério policial de qualidade: mantenha no máximo 4 erros."
        ),
    },
}


def parse_protocolo_psico(codigo: str):
    """Decodifica string compacta PSICO|TIPO|SUBTIPO|k=v|... emitida pelos simuladores HTML5."""
    if not codigo or not isinstance(codigo, str):
        return None
    codigo = codigo.strip()
    if not codigo.startswith("PSICO|"):
        return None
    try:
        partes = codigo.split("|")
        dados = {"tipo": partes[1].lower(), "subtipo": partes[2].lower()}
        for p in partes[3:]:
            if "=" in p:
                k, v = p.split("=", 1)
                try:
                    dados[k] = int(v) if v.lstrip("-").isdigit() else float(v)
                except ValueError:
                    dados[k] = v
        return dados
    except Exception:
        return None


def estimar_percentil_atencao(pontos: int, max_alvos_esperados: int, erros_omissoes: int) -> int:
    """Converte pontuação líquida em percentil normativo estimado (1 a 99)."""
    if max_alvos_esperados <= 0:
        return 1
    razao = pontos / max(1.0, float(max_alvos_esperados))
    tabela = [
        (0.15, 5),
        (0.24, 15),
        (0.32, 25),
        (0.37, 30),
        (0.43, 40),
        (0.50, 50),
        (0.57, 60),
        (0.64, 70),
        (0.70, 75),
        (0.76, 85),
        (0.83, 90),
        (0.90, 95),
        (0.96, 99),
    ]
    pct = 1
    for limiar, p_val in tabela:
        if razao >= limiar:
            pct = p_val
    if erros_omissoes >= 12:
        pct = max(1, pct - 15)
    elif erros_omissoes >= 7:
        pct = max(1, pct - 7)
    return pct


def registrar_resultado_simulado(
    dados: dict,
    corte_percentil: int = 30,
    on_registro_callback=None,
):
    """Salva o resultado decodificado no histórico da sessão e dispara callback de bateria se ativo."""
    hist = st.session_state.setdefault("psico_historico", [])
    pct = int(dados.get("PCT", 1))
    qual_ok = int(dados.get("QOK", 1)) == 1
    apto = (pct >= corte_percentil) and qual_ok
    registro = {
        "categoria": str(dados.get("CAT", "CAPACIDADE ATENCIONAL")),
        "exame": str(dados.get("NOME", dados.get("subtipo", "Exame").upper())),
        "subtipo": dados.get("subtipo", ""),
        "acertos": int(dados.get("A", 0)),
        "erros": int(dados.get("E", 0)),
        "omissoes": int(dados.get("O", 0)),
        "pontos": dados.get("P", 0),
        "percentil": pct,
        "corte": corte_percentil,
        "apto": apto,
        "detalhe_extra": str(dados.get("DET", "")),
    }
    hist.append(registro)
    if on_registro_callback is not None:
        on_registro_callback(registro)
    return registro


def render_barra_sincronizacao(
    key_prefix: str,
    tipo_esperado: str,
    corte_percentil: int = 30,
    modo_bateria: bool = False,
    on_registro_callback=None,
):
    """Barra enxuta de 1 linha para gravar o resultado HTML5 na sessão/bateria do Streamlit."""
    with st.container():
        c_in, c_btn = st.columns([3.4, 1.2])
        with c_in:
            cod = st.text_input(
                "Código de resultado (clique em 'Copiar Código' ao concluir a folha acima e cole aqui):",
                placeholder=f"PSICO|{tipo_esperado.upper()}|...",
                key=f"{key_prefix}_sync_input",
                label_visibility="collapsed",
            )
        with c_btn:
            rotulo = "Confirmar e Avançar" if modo_bateria else "Salvar no Histórico"
            if st.button(rotulo, key=f"{key_prefix}_sync_btn", type="primary", width="stretch"):
                parsed = parse_protocolo_psico(cod)
                if not parsed:
                    st.error("Cole um código válido iniciado por PSICO| gerado ao encerrar o teste.")
                else:
                    reg = registrar_resultado_simulado(
                        parsed,
                        corte_percentil=corte_percentil,
                        on_registro_callback=on_registro_callback,
                    )
                    if not modo_bateria:
                        status_str = "APTO" if reg["apto"] else "ABAIXO DO CORTE"
                        st.success(
                            f"Registrado: {reg['exame']} — Escore {reg['pontos']} | "
                            f"Percentil P{reg['percentil']} ({status_str})."
                        )


def render_simulador_atencao(
    subtipo: str = "concentrada",
    tempo_seg: int = 120,
    qtd_itens: int = 400,
    permitir_anulacao: bool = True,
    corte_percentil: int = 30,
    seed: int = 20270117,
    key_prefix: str = "att_solo",
    modo_bateria: bool = False,
    on_registro_callback=None,
):
    """Renderiza a folha interativa HTML5/SVG de Atenção."""
    info = SUBTIPOS_ATENCAO_INFO.get(subtipo, SUBTIPOS_ATENCAO_INFO["concentrada"])
    if subtipo in ("rota_c", "rota_d", "rota_a"):
        # Mantém múltiplo de 8 colunas na rota serpenteada
        qtd_itens = max(80, min(320, (int(qtd_itens) // 8) * 8))
        if qtd_itens > 240 and qtd_itens == 400:
            qtd_itens = 240

    config_js = json.dumps({
        "subtipo": subtipo,
        "nome": info["nome"],
        "sigla": info["sigla"],
        "familia": info["familia"],
        "descricao": info["descricao"],
        "tempoSeg": int(tempo_seg),
        "qtdItens": int(qtd_itens),
        "cols": int(info["cols"]),
        "permitirAnulacao": bool(permitir_anulacao),
        "cortePercentil": int(corte_percentil),
        "seed": int(seed),
    })

    html_app = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<style>
  * {{ box-sizing: border-box; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }}
  body {{ margin: 0; padding: 4px; background: #f8fafc; color: #0f172a; user-select: none; }}
  .ws {{ background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; overflow: hidden; }}
  .cmd-bar {{
    background: #0f172a; color: #f8fafc; padding: 10px 14px;
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px;
  }}
  .cmd-left {{ display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }}
  .code-pill {{
    background: #1e293b; color: #93c5fd; border: 1px solid #334155;
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-size: 0.74rem; font-weight: 700; padding: 3px 8px; border-radius: 4px;
  }}
  .cmd-title {{ font-size: 0.94rem; font-weight: 700; color: #ffffff; }}
  .cmd-right {{ display: flex; align-items: center; gap: 10px; }}
  .clock {{
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-variant-numeric: tabular-nums; font-size: 1.25rem; font-weight: 800;
    background: #1e293b; color: #f8fafc; border: 1px solid #475569;
    padding: 4px 12px; border-radius: 4px; min-width: 96px; text-align: center;
  }}
  .clock.warn {{ background: #7f1d1d; border-color: #ef4444; color: #fecaca; }}
  .btn {{
    cursor: pointer; border-radius: 4px; font-weight: 600; font-size: 0.82rem;
    padding: 6px 13px; border: 1px solid transparent; transition: background 0.12s;
  }}
  .btn-start {{ background: #2563eb; color: #ffffff; }}
  .btn-start:hover {{ background: #1d4ed8; }}
  .btn-stop {{ background: #dc2626; color: #ffffff; }}
  .btn-stop:hover {{ background: #b91c1c; }}
  .btn-ghost {{ background: #1e293b; color: #cbd5e1; border-color: #334155; }}
  .btn-ghost:hover {{ background: #334155; color: #ffffff; }}

  .sub-bar {{
    background: #f1f5f9; border-bottom: 1px solid #cbd5e1; padding: 8px 14px;
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px;
    font-size: 0.8rem; color: #334155;
  }}
  .targets-strip {{
    display: flex; align-items: center; gap: 10px; flex-wrap: wrap;
    padding: 8px 14px; background: #ffffff; border-bottom: 1px solid #e2e8f0;
  }}
  .t-label {{
    font-size: 0.74rem; font-weight: 700; text-transform: uppercase;
    letter-spacing: 0.04em; color: #475569;
  }}
  .t-box {{
    display: inline-flex; align-items: center; justify-content: center;
    width: 40px; height: 40px; border: 1.5px solid #0f172a; border-radius: 4px; background: #f8fafc;
  }}

  .canvas-area {{
    padding: 10px 12px; max-height: 520px; overflow-y: auto; background: #ffffff;
  }}
  .sheet-locked {{
    opacity: 0.25; filter: blur(3px); pointer-events: none;
  }}

  /* Grade Clássica AC / BPA */
  .std-row {{ display: flex; align-items: center; gap: 3px; margin-bottom: 3px; }}
  .rn {{
    width: 26px; font-size: 0.68rem; font-family: ui-monospace, monospace;
    color: #64748b; text-align: right; padding-right: 4px; flex-shrink: 0;
  }}
  .aa-target {{
    width: 34px; height: 32px; border: 1.5px solid #1d4ed8; background: #eff6ff;
    border-radius: 3px; display: flex; align-items: center; justify-content: center;
    margin-right: 6px; flex-shrink: 0;
  }}
  .cell {{
    width: 32px; height: 32px; border: 1px solid #e2e8f0; border-radius: 3px;
    display: flex; align-items: center; justify-content: center; cursor: pointer;
    position: relative; background: #ffffff; flex-shrink: 0;
  }}
  .cell:hover {{ border-color: #64748b; background: #f8fafc; }}
  /* Traço diagonal de caneta */
  .cell.st-1::after {{
    content: ""; position: absolute; width: 28px; height: 2.6px;
    background: #1d4ed8; transform: rotate(-48deg); border-radius: 2px; pointer-events: none;
  }}
  /* Círculo de anulação */
  .cell.st-2::before {{
    content: ""; position: absolute; width: 24px; height: 24px;
    border: 2px solid #64748b; border-radius: 50%; pointer-events: none;
  }}
  .cell.st-2::after {{
    content: ""; position: absolute; width: 24px; height: 2px;
    background: #94a3b8; transform: rotate(-48deg); pointer-events: none;
  }}

  /* Crivo pós-prova */
  .cell.cr-hit {{ background: #dcfce7 !important; border-color: #16a34a !important; }}
  .cell.cr-err {{ background: #fee2e2 !important; border-color: #dc2626 !important; }}
  .cell.cr-omp {{ background: #fef9c3 !important; border: 1.5px dashed #ca8a04 !important; }}

  /* Layout Serpenteado Rotas de Atenção (30 linhas x 8 colunas) */
  .rota-wrap {{ max-width: 560px; margin: 0 auto; }}
  .rota-row {{
    display: flex; align-items: center; justify-content: center; gap: 6px;
    padding: 3px 8px; position: relative;
  }}
  .rota-dir {{
    width: 48px; font-family: ui-monospace, monospace; font-size: 0.7rem;
    font-weight: 700; color: #475569; text-align: center; flex-shrink: 0;
  }}
  .rota-cell {{
    width: 40px; height: 40px; border: 1px solid #cbd5e1; border-radius: 50%;
    display: flex; align-items: center; justify-content: center; cursor: pointer;
    position: relative; background: #ffffff;
  }}
  .rota-cell:hover {{ border-color: #0f172a; background: #f8fafc; }}
  .rota-cell.gatilho {{
    border: 3px solid #2563eb !important; background: #eff6ff !important;
    box-shadow: 0 0 0 2px #bfdbfe;
  }}
  .rota-cell.st-1::after {{
    content: ""; position: absolute; width: 32px; height: 3px;
    background: #1d4ed8; transform: rotate(-45deg); border-radius: 2px; pointer-events: none;
  }}
  .rota-cell.st-2::before {{
    content: ""; position: absolute; width: 32px; height: 32px;
    border: 2px solid #64748b; border-radius: 50%; pointer-events: none;
  }}
  .rota-cell.cr-hit {{ background: #dcfce7 !important; border-color: #16a34a !important; }}
  .rota-cell.cr-err {{ background: #fee2e2 !important; border-color: #dc2626 !important; }}
  .rota-cell.cr-omp {{ background: #fef9c3 !important; border: 2px dashed #ca8a04 !important; }}
  .rota-conn {{
    display: flex; justify-content: space-between; padding: 0 58px;
    font-size: 0.75rem; font-weight: 800; color: #64748b; line-height: 1;
  }}

  /* Diferenciação TAC/TDO */
  .tdo-grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 6px; }}
  .tdo-item {{
    display: flex; align-items: center; justify-content: space-between;
    border: 1px solid #cbd5e1; border-radius: 4px; padding: 5px 8px; background: #fff;
  }}
  .tdo-pair {{
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-size: 0.84rem; font-weight: 600; color: #0f172a; letter-spacing: 0.03em;
  }}
  .tdo-btns {{ display: flex; gap: 4px; }}
  .tdo-b {{
    width: 30px; height: 26px; border: 1px solid #94a3b8; background: #f8fafc;
    border-radius: 3px; font-weight: 700; cursor: pointer; font-size: 0.84rem;
  }}
  .tdo-b.sel {{ background: #0f172a; color: #ffffff; border-color: #0f172a; }}
  .tdo-item.cr-hit {{ background: #dcfce7; border-color: #16a34a; }}
  .tdo-item.cr-err {{ background: #fee2e2; border-color: #dc2626; }}
  .tdo-item.cr-omp {{ background: #fef9c3; border-color: #ca8a04; }}

  /* Painel de Resultado */
  .res-panel {{
    display: none; border-top: 2px solid #0f172a; background: #f8fafc; padding: 12px 14px;
  }}
  .res-kpi-grid {{
    display: grid; grid-template-columns: repeat(auto-fit, minmax(112px, 1fr)); gap: 8px; margin: 8px 0;
  }}
  .kpi {{
    background: #ffffff; border: 1px solid #cbd5e1; border-radius: 4px; padding: 6px 10px;
  }}
  .kpi-lbl {{ font-size: 0.68rem; font-weight: 700; text-transform: uppercase; color: #64748b; }}
  .kpi-val {{
    font-size: 1.15rem; font-weight: 800; color: #0f172a;
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
  }}
  .proto-bar {{
    display: flex; gap: 6px; align-items: center; margin-top: 8px;
  }}
  .proto-in {{
    flex: 1; font-family: ui-monospace, monospace; font-size: 0.76rem;
    padding: 5px 8px; border: 1px solid #cbd5e1; border-radius: 4px; background: #ffffff; color: #0f172a;
  }}
</style>
</head>
<body>
<div class="ws">
  <div class="cmd-bar">
    <div class="cmd-left">
      <span class="code-pill" id="uiSigla"></span>
      <span class="cmd-title" id="uiNome"></span>
    </div>
    <div class="cmd-right">
      <div class="clock" id="uiClock">00:00</div>
      <button class="btn btn-start" id="btnStart" onclick="iniciarExame()">Iniciar Folha</button>
      <button class="btn btn-stop" id="btnStop" onclick="encerrarExame(false)" style="display:none;">Encerrar</button>
      <button class="btn btn-ghost" onclick="gerarNovaFolha()">Nova Semente</button>
    </div>
  </div>

  <div class="sub-bar">
    <div id="uiDesc"></div>
    <div id="uiRuleTag" style="font-weight:600;"></div>
  </div>

  <div class="targets-strip" id="targetsStrip"></div>

  <div class="canvas-area sheet-locked" id="canvasArea"></div>

  <div class="res-panel" id="resPanel">
    <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
      <strong id="resTitle" style="font-size:0.92rem;">Resultado da Folha</strong>
      <span id="resBadge" class="code-pill"></span>
    </div>
    <div class="res-kpi-grid" id="resKpis"></div>
    <div style="font-size:0.76rem; color:#475569; margin-bottom:4px;">
      Crivo ativo na folha acima: verde = acerto | vermelho = erro | amarelo tracejado = omissão até o último item percorrido.
    </div>
    <div class="proto-bar">
      <input type="text" class="proto-in" id="protoOut" readonly />
      <button class="btn btn-start" onclick="copiarCodigo(this)">Copiar Código</button>
    </div>
  </div>
</div>

<script>
const CFG = {config_js};
let rngState = CFG.seed || 20270117;
function rand() {{
  rngState = (rngState * 1664525 + 1013904223) % 4294967296;
  return rngState / 4294967296;
}}
function randInt(n) {{ return Math.floor(rand() * n); }}

// Símbolos vetoriais por família
function svgAcVetor(id, sz=24) {{
  // 18 variações de setas/triângulos inspiradas no paradigma clássico de Cambraia
  const rot = (id % 8) * 45;
  const variant = Math.floor(id / 8) % 3;
  let inner = '';
  if (variant === 0) {{
    // Seta sólida
    inner = '<polygon points="16,4 26,24 16,19 6,24" fill="#0f172a"/>';
  }} else if (variant === 1) {{
    // Seta vazada com haste interna
    inner = '<polygon points="16,4 26,24 16,19 6,24" fill="none" stroke="#0f172a" stroke-width="2.2"/><circle cx="16" cy="14" r="2.2" fill="#0f172a"/>';
  }} else {{
    // Seta bipartida
    inner = '<polygon points="16,4 26,24 16,19" fill="#0f172a"/><polygon points="16,4 16,19 6,24" fill="none" stroke="#0f172a" stroke-width="2"/>';
  }}
  return `<svg width="${{sz}}" height="${{sz}}" viewBox="0 0 32 32"><g transform="rotate(${{rot}} 16 16)">${{inner}}</g></svg>`;
}}

function svgBpa(id, sz=24) {{
  // 16 glifos abstratos de traços e arcos (paradigma BPA)
  const rot = (id % 4) * 90;
  const kind = Math.floor(id / 4) % 4;
  let g = '';
  if (kind === 0) {{
    g = '<path d="M8,22 L8,10 L24,10" fill="none" stroke="#0f172a" stroke-width="2.5" stroke-linecap="round"/><circle cx="19" cy="18" r="2.6" fill="#0f172a"/>';
  }} else if (kind === 1) {{
    g = '<path d="M8,10 L24,10 L24,22" fill="none" stroke="#0f172a" stroke-width="2.5" stroke-linecap="round"/><line x1="10" y1="18" x2="18" y2="18" stroke="#0f172a" stroke-width="2.5"/>';
  }} else if (kind === 2) {{
    g = '<rect x="8" y="8" width="16" height="16" fill="none" stroke="#0f172a" stroke-width="2.2"/><line x1="16" y1="8" x2="16" y2="18" stroke="#0f172a" stroke-width="2.2"/>';
  }} else {{
    g = '<circle cx="16" cy="16" r="8" fill="none" stroke="#0f172a" stroke-width="2.2"/><line x1="16" y1="5" x2="16" y2="15" stroke="#0f172a" stroke-width="2.4"/>';
  }}
  return `<svg width="${{sz}}" height="${{sz}}" viewBox="0 0 32 32"><g transform="rotate(${{rot}} 16 16)">${{g}}</g></svg>`;
}}

function svgRota(id, sz=28) {{
  // 8 símbolos internos circulares fiéis ao estilo Rotas de Atenção (┴, ┬, ┤, ├, 人, Φ, Y, ┼)
  const glyphs = [
    '<line x1="8" y1="21" x2="24" y2="21" stroke="#0f172a" stroke-width="2.4"/><line x1="16" y1="21" x2="16" y2="9" stroke="#0f172a" stroke-width="2.4"/>', // 0: ┴
    '<line x1="8" y1="11" x2="24" y2="11" stroke="#0f172a" stroke-width="2.4"/><line x1="16" y1="11" x2="16" y2="23" stroke="#0f172a" stroke-width="2.4"/>', // 1: ┬
    '<line x1="16" y1="8" x2="16" y2="16" stroke="#0f172a" stroke-width="2.3"/><line x1="16" y1="16" x2="9" y2="23" stroke="#0f172a" stroke-width="2.3"/><line x1="16" y1="16" x2="23" y2="23" stroke="#0f172a" stroke-width="2.3"/>', // 2: 人 invertido/Y inv
    '<circle cx="16" cy="16" r="5.5" fill="none" stroke="#0f172a" stroke-width="2.2"/><line x1="16" y1="7" x2="16" y2="25" stroke="#0f172a" stroke-width="2.2"/>', // 3: Φ
    '<line x1="9" y1="9" x2="16" y2="16" stroke="#0f172a" stroke-width="2.3"/><line x1="23" y1="9" x2="16" y2="16" stroke="#0f172a" stroke-width="2.3"/><line x1="16" y1="16" x2="16" y2="24" stroke="#0f172a" stroke-width="2.3"/>', // 4: Y
    '<line x1="21" y1="8" x2="21" y2="24" stroke="#0f172a" stroke-width="2.4"/><line x1="9" y1="16" x2="21" y2="16" stroke="#0f172a" stroke-width="2.4"/>', // 5: ┤
    '<line x1="11" y1="8" x2="11" y2="24" stroke="#0f172a" stroke-width="2.4"/><line x1="11" y1="16" x2="23" y2="16" stroke="#0f172a" stroke-width="2.4"/>', // 6: ├
    '<line x1="8" y1="16" x2="24" y2="16" stroke="#0f172a" stroke-width="2.2"/><line x1="16" y1="8" x2="16" y2="24" stroke="#0f172a" stroke-width="2.2"/>' // 7: ┼
  ];
  return `<svg width="${{sz}}" height="${{sz}}" viewBox="0 0 32 32">${{glyphs[id % 8]}}</svg>`;
}}

let items = []; // Em ordem de varredura (0..N-1)!
let targets = [];
let rowTargets = [];
let running = false;
let finished = false;
let timeLeft = CFG.tempoSeg;
let timerId = null;

function fmtClock(s) {{
  const m = Math.floor(Math.max(0, s) / 60);
  const sec = Math.max(0, s) % 60;
  return String(m).padStart(2, '0') + ':' + String(sec).padStart(2, '0');
}}

function beep(freq=740, dur=0.16) {{
  try {{
    const ctx = new (window.AudioContext || window.webkitAudioContext)();
    const o = ctx.createOscillator();
    const g = ctx.createGain();
    o.frequency.value = freq;
    o.connect(g); g.connect(ctx.destination);
    o.start();
    g.gain.exponentialRampToValueAtTime(0.0001, ctx.currentTime + dur);
    o.stop(ctx.currentTime + dur);
  }} catch(e) {{}}
}}

function buildData() {{
  items = [];
  targets = [];
  rowTargets = [];
  const sub = CFG.subtipo;
  const N = CFG.qtdItens;

  if (sub === 'diferenciacao') {{
    const chars = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
    for (let i = 0; i < N; i++) {{
      const len = 6 + (i % 3);
      let a = '';
      for (let k = 0; k < len; k++) a += chars[randInt(chars.length)];
      const isEq = rand() < 0.48;
      let b = a;
      if (!isEq) {{
        const pos = randInt(len);
        let rep = chars[randInt(chars.length)];
        if (rep === a[pos]) rep = chars[(chars.indexOf(rep) + 1) % chars.length];
        b = a.slice(0, pos) + rep + a.slice(pos + 1);
      }}
      items.push({{ idx: i, a, b, isTarget: isEq, state: 0 }}); // state: 0 none, 1 '=', 2 '≠'
    }}
    return;
  }}

  if (sub === 'rota_c' || sub === 'rota_d' || sub === 'rota_a') {{
    if (sub === 'rota_c') {{
      targets = [0]; // ┴
    }} else if (sub === 'rota_d') {{
      targets = [2, 3]; // 人 e Φ
    }} else {{
      targets = [0]; // inicial antes do 1º gatilho
    }}
    let activeTarget = targets[0];
    let nextTriggerAt = 0; // posição 0 já inicia com gatilho na Rota A
    for (let rIdx = 0; rIdx < N; rIdx++) {{
      if (sub === 'rota_a' && rIdx === nextTriggerAt) {{
        activeTarget = (rIdx === 0) ? (randInt(8)) : ((activeTarget + 1 + randInt(7)) % 8);
        nextTriggerAt = rIdx + 11 + randInt(7);
        items.push({{ routeIdx: rIdx, sym: activeTarget, isTrigger: true, isTarget: false, state: 0 }});
      }} else {{
        const wantTarget = rand() < 0.27;
        let sym = 0;
        if (sub === 'rota_c') {{
          sym = wantTarget ? targets[0] : (1 + randInt(7));
        }} else if (sub === 'rota_d') {{
          if (wantTarget) sym = targets[randInt(2)];
          else {{
            const pool = [0,1,4,5,6,7];
            sym = pool[randInt(pool.length)];
          }}
        }} else {{
          sym = wantTarget ? activeTarget : ((activeTarget + 1 + randInt(7)) % 8);
        }}
        const isT = (sub === 'rota_c') ? (sym === targets[0])
                  : (sub === 'rota_d') ? (targets.includes(sym))
                  : (sym === activeTarget);
        items.push({{ routeIdx: rIdx, sym, isTrigger: false, isTarget: isT, state: 0 }});
      }}
    }}
    return;
  }}

  // AC Vetor ou BPA-2 (AC, AD, AA)
  const poolSize = (sub === 'ac_vetor') ? 24 : 16;
  const numTargets = (sub === 'ac_vetor' || sub === 'dividida') ? 3 : 1;
  while (targets.length < numTargets) {{
    const cand = randInt(poolSize);
    if (!targets.includes(cand)) targets.push(cand);
  }}

  const rows = Math.ceil(N / CFG.cols);
  for (let r = 0; r < rows; r++) {{
    const rt = randInt(poolSize);
    rowTargets.push(rt);
    for (let c = 0; c < CFG.cols; c++) {{
      const idx = r * CFG.cols + c;
      if (idx >= N) break;
      const activeSet = (sub === 'alternada') ? [rt] : targets;
      const wantT = rand() < 0.25;
      let sym = activeSet[randInt(activeSet.length)];
      if (!wantT) {{
        do {{ sym = randInt(poolSize); }} while (activeSet.includes(sym));
      }}
      items.push({{ idx, row: r, col: c, sym, isTarget: activeSet.includes(sym), state: 0 }});
    }}
  }}
}}

function renderHeader() {{
  document.getElementById('uiSigla').textContent = CFG.sigla;
  document.getElementById('uiNome').textContent = CFG.nome;
  document.getElementById('uiDesc').textContent = CFG.descricao;
  document.getElementById('uiClock').textContent = fmtClock(timeLeft);
  document.getElementById('uiRuleTag').textContent = CFG.permitirAnulacao
    ? '1º clique: riscar (/) | 2º clique: circular/anular'
    : 'Modo Caneta Estrito: marcação definitiva sem anulação';

  const strip = document.getElementById('targetsStrip');
  const sub = CFG.subtipo;
  if (sub === 'diferenciacao') {{
    strip.innerHTML = '<span class="t-label">Instrução:</span><span style="font-size:0.8rem;">Clique em <strong>=</strong> para códigos idênticos e <strong>≠</strong> para códigos com qualquer diferença.</span>';
  }} else if (sub === 'alternada') {{
    strip.innerHTML = '<span class="t-label">Alvo Dinâmico:</span><span style="font-size:0.8rem;">Observe o quadro azul à esquerda de <strong>cada linha</strong> — o alvo muda a cada linha.</span>';
  }} else if (sub === 'rota_a') {{
    strip.innerHTML = '<span class="t-label">Regra da Rota A:</span><span style="font-size:0.8rem;">O símbolo com <strong>anel azul</strong> define o alvo ativo a partir dele (não risque o anel azul; risque os símbolos iguais a ele até o próximo anel azul).</span>';
  }} else {{
    const drawFn = (sub === 'ac_vetor') ? svgAcVetor : ((sub.startsWith('rota_')) ? svgRota : svgBpa);
    let html = '<span class="t-label">Modelos-Alvo para Cancelamento:</span>';
    targets.forEach(t => {{
      html += `<span class="t-box">${{drawFn(t, 28)}}</span>`;
    }});
    strip.innerHTML = html;
  }}
}}

function renderSheet() {{
  const area = document.getElementById('canvasArea');
  const sub = CFG.subtipo;

  if (sub === 'diferenciacao') {{
    let h = '<div class="tdo-grid">';
    items.forEach((it, i) => {{
      h += `<div class="tdo-item" id="tdo_${{i}}">
        <span class="tdo-pair"><span style="color:#94a3b8;font-size:0.72rem;margin-right:5px;">${{String(i+1).padStart(2,'0')}}</span>${{it.a}} &nbsp;|&nbsp; ${{it.b}}</span>
        <span class="tdo-btns">
          <button class="tdo-b" id="tdob1_${{i}}" onclick="clickTdo(${{i}}, 1)">=</button>
          <button class="tdo-b" id="tdob2_${{i}}" onclick="clickTdo(${{i}}, 2)">≠</button>
        </span>
      </div>`;
    }});
    h += '</div>';
    area.innerHTML = h;
    return;
  }}

  if (sub.startsWith('rota_')) {{
    const cols = 8;
    const rows = Math.ceil(items.length / cols);
    let h = '<div class="rota-wrap">';
    for (let r = 0; r < rows; r++) {{
      const leftToRight = (r % 2 === 0);
      const rowSlice = [];
      for (let c = 0; c < cols; c++) {{
        const rIdx = r * cols + c;
        if (rIdx < items.length) rowSlice.push(items[rIdx]);
      }}
      // Na linha par (r=1,3,5..), a rota vem da direita para a esquerda, então exibimos invertida na tela!
      const displayCells = leftToRight ? rowSlice : rowSlice.slice().reverse();
      const leftTag = (r === 0) ? 'INÍCIO →' : (leftToRight ? `L${{r+1}} →` : ((r === rows - 1) ? '← PARE' : '←'));
      const rightTag = (!leftToRight) ? `← L${{r+1}}` : ((r === rows - 1) ? 'PARE' : '→');

      h += `<div class="rota-row"><span class="rota-dir">${{leftTag}}</span>`;
      displayCells.forEach(it => {{
        const trigCls = it.isTrigger ? ' gatilho' : '';
        const titleTxt = it.isTrigger ? 'Gatilho: novo alvo ativo a partir daqui' : `Posição ${{it.routeIdx + 1}} da rota`;
        h += `<div class="rota-cell${{trigCls}}" id="cell_${{it.routeIdx}}" title="${{titleTxt}}" onclick="clickCell(${{it.routeIdx}})">${{svgRota(it.sym, 26)}}</div>`;
      }});
      h += `<span class="rota-dir">${{rightTag}}</span></div>`;

      if (r < rows - 1) {{
        if (leftToRight) {{
          h += '<div class="rota-conn"><span></span><span>↓ curva p/ esquerda</span></div>';
        }} else {{
          h += '<div class="rota-conn"><span>↓ curva p/ direita</span><span></span></div>';
        }}
      }}
    }}
    h += '</div>';
    area.innerHTML = h;
    return;
  }}

  // Grade padrão AC / BPA
  const drawFn = (sub === 'ac_vetor') ? svgAcVetor : svgBpa;
  const rows = Math.ceil(items.length / CFG.cols);
  let h = '';
  for (let r = 0; r < rows; r++) {{
    h += `<div class="std-row"><span class="rn">${{r+1}}</span>`;
    if (sub === 'alternada') {{
      h += `<span class="aa-target">${{drawFn(rowTargets[r], 24)}}</span>`;
    }}
    for (let c = 0; c < CFG.cols; c++) {{
      const idx = r * CFG.cols + c;
      if (idx >= items.length) break;
      h += `<div class="cell" id="cell_${{idx}}" onclick="clickCell(${{idx}})">${{drawFn(items[idx].sym, 22)}}</div>`;
    }}
    h += '</div>';
  }}
  area.innerHTML = h;
}}

function clickCell(idx) {{
  if (!running || finished) return;
  const it = items[idx];
  if (it.isTrigger) return; // Gatilho da Rota A é apenas marcador de troca
  if (it.state === 0) {{
    it.state = 1;
  }} else if (it.state === 1 && CFG.permitirAnulacao) {{
    it.state = 2;
  }} else if (it.state === 2 && CFG.permitirAnulacao) {{
    it.state = 1;
  }}
  const el = document.getElementById('cell_' + idx);
  el.classList.remove('st-1', 'st-2');
  if (it.state === 1) el.classList.add('st-1');
  if (it.state === 2) el.classList.add('st-2');
}}

function clickTdo(idx, val) {{
  if (!running || finished) return;
  const it = items[idx];
  if (!CFG.permitirAnulacao && it.state !== 0) return;
  it.state = (it.state === val) ? 0 : val;
  document.getElementById('tdob1_' + idx).classList.toggle('sel', it.state === 1);
  document.getElementById('tdob2_' + idx).classList.toggle('sel', it.state === 2);
}}

function iniciarExame() {{
  if (running) return;
  finished = false;
  running = true;
  timeLeft = CFG.tempoSeg;
  document.getElementById('canvasArea').classList.remove('sheet-locked');
  document.getElementById('btnStart').style.display = 'none';
  document.getElementById('btnStop').style.display = 'inline-block';
  document.getElementById('resPanel').style.display = 'none';
  beep(820, 0.14);

  timerId = setInterval(() => {{
    timeLeft--;
    const clk = document.getElementById('uiClock');
    clk.textContent = fmtClock(timeLeft);
    if (timeLeft <= 15) clk.classList.add('warn');
    if (timeLeft <= 0) {{
      encerrarExame(true);
    }}
  }}, 1000);
}}

function calcPct(pontos, maxEsp, eo) {{
  if (maxEsp <= 0) return 1;
  const r = pontos / Math.max(1, maxEsp);
  const tab = [[0.15,5],[0.24,15],[0.32,25],[0.37,30],[0.43,40],[0.50,50],[0.57,60],[0.64,70],[0.70,75],[0.76,85],[0.83,90],[0.90,95],[0.96,99]];
  let p = 1;
  for (const [lim, val] of tab) {{ if (r >= lim) p = val; }}
  if (eo >= 12) p = Math.max(1, p - 15);
  else if (eo >= 7) p = Math.max(1, p - 7);
  return p;
}}

function encerrarExame(porTempo) {{
  if (!running && finished) return;
  clearInterval(timerId);
  running = false;
  finished = true;
  document.getElementById('btnStop').style.display = 'none';
  document.getElementById('btnStart').style.display = 'inline-block';
  document.getElementById('btnStart').textContent = 'Refazer Folha';
  document.getElementById('btnStart').onclick = () => {{ buildData(); renderHeader(); renderSheet(); iniciarExame(); }};
  if (porTempo) beep(420, 0.35);

  let A = 0, E = 0, O = 0, lastReached = -1;
  const sub = CFG.subtipo;

  if (sub === 'diferenciacao') {{
    items.forEach((it, i) => {{ if (it.state !== 0) lastReached = i; }});
    items.forEach((it, i) => {{
      const el = document.getElementById('tdo_' + i);
      if (it.state === 0) {{
        if (i <= lastReached) {{ O++; el.classList.add('cr-omp'); }}
      }} else {{
        const choseEq = (it.state === 1);
        if (choseEq === it.isTarget) {{ A++; el.classList.add('cr-hit'); }}
        else {{ E++; el.classList.add('cr-err'); }}
      }}
    }});
  }} else {{
    // Em todas as grades e rotas, `items` já está na ordem exata de percurso (0..N-1)!
    items.forEach((it, i) => {{ if (it.state === 1 || it.state === 2) lastReached = i; }});
    items.forEach((it, i) => {{
      if (it.isTrigger) return;
      const el = document.getElementById('cell_' + i);
      if (it.state === 1) {{
        if (it.isTarget) {{ A++; el.classList.add('cr-hit'); }}
        else {{ E++; el.classList.add('cr-err'); }}
      }} else {{
        if (it.isTarget && i <= lastReached) {{
          O++; el.classList.add('cr-omp');
        }}
      }}
    }});
  }}

  const P = A - (E + O);
  const totalTargets = (sub === 'diferenciacao') ? items.length : items.filter(x => x.isTarget).length;
  const pct = calcPct(P, totalTargets, E + O);
  const qualOk = (sub === 'diferenciacao') ? (E <= 4) : true;
  const apto = (pct >= CFG.cortePercentil) && qualOk;

  document.getElementById('resPanel').style.display = 'block';
  const badge = document.getElementById('resBadge');
  badge.textContent = apto ? `APTO • P${{pct}}` : (!qualOk ? `REPROVADO QUALIDADE (E=${{E}}>4)` : `ABAIXO DO CORTE • P${{pct}}`);
  badge.style.background = apto ? '#065f46' : '#991b1b';
  badge.style.color = '#ffffff';

  document.getElementById('resKpis').innerHTML = `
    <div class="kpi"><div class="kpi-lbl">Acertos (A)</div><div class="kpi-val">${{A}}</div></div>
    <div class="kpi"><div class="kpi-lbl">Erros (E)</div><div class="kpi-val">${{E}}</div></div>
    <div class="kpi"><div class="kpi-lbl">Omissões (O)</div><div class="kpi-val">${{O}}</div></div>
    <div class="kpi"><div class="kpi-lbl">Pontos Líquidos</div><div class="kpi-val">${{P}}</div></div>
    <div class="kpi"><div class="kpi-lbl">Alcance</div><div class="kpi-val">${{lastReached + 1}}/${{items.length}}</div></div>
    <div class="kpi"><div class="kpi-lbl">Percentil Est.</div><div class="kpi-val">P${{pct}}</div></div>
  `;

  const det = `Alcance ${{lastReached+1}}/${{items.length}} | A=${{A}} E=${{E}} O=${{O}}`;
  const proto = `PSICO|ATENCAO|${{sub.toUpperCase()}}|NOME=${{CFG.sigla}}|CAT=CAPACIDADE ATENCIONAL|A=${{A}}|E=${{E}}|O=${{O}}|P=${{P}}|PCT=${{pct}}|QOK=${{qualOk?1:0}}|DET=${{det}}`;
  document.getElementById('protoOut').value = proto;
}}

function copiarCodigo(btn) {{
  const el = document.getElementById('protoOut');
  el.select();
  navigator.clipboard.writeText(el.value);
  const old = btn.textContent;
  btn.textContent = 'Copiado!';
  setTimeout(() => btn.textContent = old, 1400);
}}

function gerarNovaFolha() {{
  clearInterval(timerId);
  running = false; finished = false;
  rngState = (rngState + 9973) % 2147483647;
  timeLeft = CFG.tempoSeg;
  document.getElementById('uiClock').classList.remove('warn');
  document.getElementById('canvasArea').classList.add('sheet-locked');
  document.getElementById('btnStart').style.display = 'inline-block';
  document.getElementById('btnStart').textContent = 'Iniciar Folha';
  document.getElementById('btnStart').onclick = iniciarExame;
  document.getElementById('btnStop').style.display = 'none';
  document.getElementById('resPanel').style.display = 'none';
  buildData(); renderHeader(); renderSheet();
}}

buildData();
renderHeader();
renderSheet();
</script>
</body>
</html>"""

    components.html(html_app, height=690, scrolling=True)
    render_barra_sincronizacao(
        key_prefix=key_prefix,
        tipo_esperado="ATENCAO",
        corte_percentil=corte_percentil,
        modo_bateria=modo_bateria,
        on_registro_callback=on_registro_callback,
    )
