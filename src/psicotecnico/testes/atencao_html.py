"""
Estação HTML5 / SVG / JS de Baixa Latência para Testes Cronometrados de Atenção e Velocidade (12 modalidades):
1. AC Clássico — Setas e Vetores (21×21 = 441 estímulos, 5m00s, 3 alvos fixos)
2. BPA-2 AC — Atenção Concentrada (400 estímulos, 2m00s, 1 alvo fixo)
3. BPA-2 AD — Atenção Dividida (400 estímulos, 4m00s, 3 alvos simultâneos)
4. BPA-2 AA — Atenção Alternada (400 estímulos, 2m30s, alvo variável por linha)
5. Rotas de Atenção — Rota C (Concentrada Serpenteada 30×8 = 240, 2m00s)
6. Rotas de Atenção — Rota D (Dividida Serpenteada 30×8 = 240, 3m30s)
7. Rotas de Atenção — Rota A (Alternada por Gatilho Azul na Rota, 240, 2m30s)
8. TEADI — Atenção Dividida Serpenteada Horizontal (30×15 = 450 cruzes c/ pontos, 3 alvos, 5m00s)
9. TEACO-FF — Atenção Concentrada Serpenteada VERTICAL (colunas ↓/↑, 1 cruz c/ 4 pontos, 4m00s)
10. Toulouse-Piéron — Quadrados Orientados em 8 Direções (400 estímulos, 3 alvos, 5m00s)
11. BETA-III Códigos — Velocidade de Processamento (legenda 1..9 <-> 9 símbolos, 2m00s, teclado 1..9)
12. TAC / TES / TDO — Diferenciação Perceptual de Pares (= ou ≠, 80 pares, 2m00s, alerta E > 4)

Recursos: Linha de Treino Prévio interativa opcional, bloqueio no término do tempo, crivo visual
célula a célula e gravação automática no histórico do navegador (localStorage).
"""

import json
import streamlit as st
from src.utils_ui import render_html_embed


SUBTIPOS_ATENCAO_INFO = {
    "ac_vetor": {
        "nome": "AC Clássico — Setas e Vetores (21×21)",
        "sigla": "AC-VET",
        "tempo_padrao": 300,
        "itens_padrao": 441,
        "cols": 21,
        "familia": "Paradigma Cambraia (AC)",
        "descricao": "Grade 21×21 de pontas de seta orientadas. Risque linha por linha todas as ocorrências iguais aos 3 modelos do topo (5 min).",
    },
    "concentrada": {
        "nome": "BPA-2 • Atenção Concentrada (1 Alvo Fixo)",
        "sigla": "BPA-AC",
        "tempo_padrao": 120,
        "itens_padrao": 400,
        "cols": 20,
        "familia": "Paradigma Rueda (BPA-2)",
        "descricao": "Varredura contínua linha a linha (20×20). Risque todas as figuras idênticas ao modelo-alvo do topo em 2 minutos.",
    },
    "dividida": {
        "nome": "BPA-2 • Atenção Dividida (3 Alvos Simultâneos)",
        "sigla": "BPA-AD",
        "tempo_padrao": 240,
        "itens_padrao": 400,
        "cols": 20,
        "familia": "Paradigma Rueda (BPA-2)",
        "descricao": "Busque e risque simultaneamente qualquer ocorrência dos 3 modelos-alvo apresentados no topo (4 minutos).",
    },
    "alternada": {
        "nome": "BPA-2 • Atenção Alternada (Alvo por Linha)",
        "sigla": "BPA-AA",
        "tempo_padrao": 150,
        "itens_padrao": 400,
        "cols": 20,
        "familia": "Paradigma Rueda (BPA-2)",
        "descricao": "A cada nova linha horizontal, observe o modelo-alvo exclusivo à esquerda e risque as ocorrências iguais apenas naquela linha (2m30s).",
    },
    "rota_c": {
        "nome": "Rotas de Atenção — Rota C (Concentrada Serpenteada)",
        "sigla": "ROTA-C",
        "tempo_padrao": 120,
        "itens_padrao": 240,
        "cols": 8,
        "familia": "Paradigma Rotas de Atenção",
        "descricao": "Siga rigorosamente o trajeto contínuo em zigue-zague (linha ímpar →, curva, linha par ←) riscando o símbolo-alvo fixo.",
    },
    "rota_d": {
        "nome": "Rotas de Atenção — Rota D (Dividida Serpenteada)",
        "sigla": "ROTA-D",
        "tempo_padrao": 210,
        "itens_padrao": 240,
        "cols": 8,
        "familia": "Paradigma Rotas de Atenção",
        "descricao": "Percorra o trajeto serpenteado contínuo de 240 posições cancelando simultaneamente os 2 símbolos-alvo do cabeçalho.",
    },
    "rota_a": {
        "nome": "Rotas de Atenção — Rota A (Alternada por Gatilho)",
        "sigla": "ROTA-A",
        "tempo_padrao": 150,
        "itens_padrao": 240,
        "cols": 8,
        "familia": "Paradigma Rotas de Atenção",
        "descricao": "Siga a rota serpenteada. Todo símbolo com ANEL AZUL (gatilho) define o novo alvo a ser riscado até o próximo gatilho azul.",
    },
    "teadi": {
        "nome": "TEADI — Atenção Dividida (Serpenteada Horizontal → / ←)",
        "sigla": "TEADI",
        "tempo_padrao": 300,
        "itens_padrao": 450,
        "cols": 15,
        "familia": "Paradigma Rueda (TEADI)",
        "descricao": "Grade 30×15 de cruzes com pontos. Comece da esquerda para a direita na 1ª linha e volte da direita para a esquerda na 2ª linha, riscando os 3 modelos em 5 minutos.",
    },
    "teaco_ff": {
        "nome": "TEACO-FF — Atenção Concentrada (Serpenteada VERTICAL ↓ / ↑)",
        "sigla": "TEACO-FF",
        "tempo_padrao": 240,
        "itens_padrao": 360,
        "cols": 18,
        "familia": "Paradigma Rueda & Sisto (TEACO-FF)",
        "descricao": "Varredura VERTICAL contínua: percorra a 1ª coluna de cima para baixo (↓), volte na 2ª coluna de baixo para cima (↑) e assim por diante, riscando o modelo-alvo em 4 minutos.",
    },
    "toulouse": {
        "nome": "Toulouse-Piéron — Quadrados Orientados (8 Direções)",
        "sigla": "TOULOUSE",
        "tempo_padrao": 300,
        "itens_padrao": 400,
        "cols": 20,
        "familia": "Paradigma Toulouse-Piéron",
        "descricao": "Clássico teste de cancelamento de quadradinhos com haste externa orientada em 8 direções (N, NE, L, SE, S, SO, O, NO). Risque os 3 modelos em 5 minutos.",
    },
    "beta3_cod": {
        "nome": "BETA-III Códigos — Velocidade de Processamento (1 a 9)",
        "sigla": "BETA-COD",
        "tempo_padrao": 120,
        "itens_padrao": 120,
        "cols": 10,
        "familia": "Paradigma BETA-III (Códigos)",
        "descricao": "Consulte a legenda fixa no topo (9 símbolos ↔ números 1 a 9) e digite rapidamente no teclado (ou no teclado numérico da tela) o código correspondente a cada símbolo em 2 minutos.",
    },
    "diferenciacao": {
        "nome": "TAC / TES / TDO — Diferenciação Rápida de Pares",
        "sigla": "TAC-TDO",
        "tempo_padrao": 120,
        "itens_padrao": 80,
        "cols": 2,
        "familia": "Paradigma Velocidade Perceptual",
        "descricao": "Compare os dois códigos de cada par e assinale '=' (idênticos) ou '≠' (diferentes). Critério policial de qualidade: mantenha no máximo 4 erros.",
    },
    "d2_r": {
        "nome": "Teste d2-R — Atenção Concentrada Revisada (Letra 'd' com 2 Traços)",
        "sigla": "D2-R",
        "tempo_padrao": 240,
        "itens_padrao": 420,
        "cols": 21,
        "familia": "Paradigma Brickenkamp (d2-R)",
        "descricao": "Risque toda letra 'd' acompanhada de EXATAMENTE 2 traços (2 acima, 2 abaixo ou 1 acima e 1 abaixo). Ignore qualquer 'p' e qualquer 'd' com 1, 3 ou 4 traços.",
    },
    "tealt": {
        "nome": "TEALT — Teste de Atenção Alternada (Modelo Exclusivo por Linha)",
        "sigla": "TEALT",
        "tempo_padrao": 150,
        "itens_padrao": 352,
        "cols": 16,
        "familia": "Paradigma Rueda (TEALT)",
        "descricao": "Em cada linha horizontal (16 estímulos), observe a cruz com pontos destacada à esquerda e cancele todas as ocorrências iguais naquela linha em 2m30s (meta >= 100 pts).",
    },
    "tecon": {
        "nome": "TECON — Atenção Concentrada Complexa (Duplo Atributo Visual)",
        "sigla": "TECON",
        "tempo_padrao": 210,
        "itens_padrao": 360,
        "cols": 18,
        "familia": "Paradigma Atenção Complexa (TECON 1/2/3)",
        "descricao": "Localize e risque os 2 símbolos compostos do topo combinando contorno externo e elemento interno em 3m30s (meta policial > 80 pontos líquidos).",
    },
    "fdt_flex": {
        "nome": "FDT / TEDIF — Cinco Dígitos e Flexibilidade Inibitória (Teclado 1–5)",
        "sigla": "FDT-5D",
        "tempo_padrao": 120,
        "itens_padrao": 100,
        "cols": 10,
        "familia": "Paradigma Sedó (FDT / Stroop Numérico)",
        "descricao": "Quadro BRANCO: digite QUANTOS algarismos há na caixa (ex.: '4 4 4' -> 3). Quadro com BORDA AZUL: alterne a regra e digite QUAL É o algarismo escrito (ex.: '4 4 4' -> 4).",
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
        (0.15, 5), (0.24, 15), (0.32, 25), (0.37, 30), (0.43, 40),
        (0.50, 50), (0.57, 60), (0.64, 70), (0.70, 75), (0.76, 85),
        (0.83, 90), (0.90, 95), (0.96, 99),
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
    """Salva o resultado decodificado na sessão Python e dispara callback de bateria se ativo."""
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
    """
    No Catálogo isolado, o histórico é salvo automaticamente no navegador (zero copy-paste).
    Na Bateria Sequencial (modo_bateria=True), exibe a barra compacta de avanço de etapa.
    """
    if not modo_bateria:
        st.caption(
            "Resultado salvo automaticamente em Histórico da Sessão assim que você conclui a folha."
        )
        return

    with st.container():
        c_in, c_btn = st.columns([3.4, 1.2])
        with c_in:
            cod = st.text_input(
                "Código de avanço da bateria:",
                placeholder=f"Cole o código PSICO|{tipo_esperado.upper()}|... gerado ao concluir a folha",
                key=f"{key_prefix}_sync_input",
                label_visibility="collapsed",
            )
        with c_btn:
            if st.button("Confirmar e Avançar Etapa", key=f"{key_prefix}_sync_btn", type="primary", width="stretch"):
                parsed = parse_protocolo_psico(cod)
                if not parsed:
                    st.error("Cole um código válido iniciado por PSICO| gerado ao encerrar o teste.")
                else:
                    registrar_resultado_simulado(
                        parsed,
                        corte_percentil=corte_percentil,
                        on_registro_callback=on_registro_callback,
                    )


def render_simulador_atencao(
    subtipo: str = "concentrada",
    tempo_seg: int | None = None,
    qtd_itens: int | None = None,
    permitir_anulacao: bool = True,
    corte_percentil: int = 30,
    seed: int = 20270117,
    key_prefix: str = "att_solo",
    modo_bateria: bool = False,
    on_registro_callback=None,
):
    """Renderiza a folha interativa HTML5/SVG para todas as 12 modalidades de Atenção e Velocidade."""
    info = SUBTIPOS_ATENCAO_INFO.get(subtipo, SUBTIPOS_ATENCAO_INFO["concentrada"])
    t_final = int(tempo_seg if tempo_seg is not None else info["tempo_padrao"])
    q_final = int(qtd_itens if qtd_itens is not None else info["itens_padrao"])

    if subtipo in ("rota_c", "rota_d", "rota_a"):
        q_final = max(80, min(320, (q_final // 8) * 8))
    elif subtipo == "teaco_ff":
        q_final = max(180, min(450, (q_final // 18) * 18))

    config_js = json.dumps({
        "subtipo": subtipo,
        "nome": info["nome"],
        "sigla": info["sigla"],
        "familia": info["familia"],
        "descricao": info["descricao"],
        "tempoSeg": t_final,
        "qtdItens": q_final,
        "cols": int(info["cols"]),
        "permitirAnulacao": bool(permitir_anulacao),
        "cortePercentil": int(corte_percentil),
        "seed": int(seed),
        "modoBateria": bool(modo_bateria),
    })

    html_template = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<style>
  * { box-sizing: border-box; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }
  body { margin: 0; padding: 4px; background: #f8fafc; color: #0f172a; user-select: none; }
  .ws { background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; overflow: hidden; }
  .cmd-bar {
    background: #0f172a; color: #f8fafc; padding: 10px 14px;
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px;
  }
  .cmd-left { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }
  .code-pill {
    background: #1e293b; color: #93c5fd; border: 1px solid #334155;
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-size: 0.74rem; font-weight: 700; padding: 3px 8px; border-radius: 4px;
  }
  .cmd-title { font-size: 0.93rem; font-weight: 700; color: #ffffff; }
  .cmd-right { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
  .clock {
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-variant-numeric: tabular-nums; font-size: 1.22rem; font-weight: 800;
    background: #1e293b; color: #f8fafc; border: 1px solid #475569;
    padding: 4px 12px; border-radius: 4px; min-width: 94px; text-align: center;
  }
  .clock.warn { background: #7f1d1d; border-color: #ef4444; color: #fecaca; }
  .btn {
    cursor: pointer; border-radius: 4px; font-weight: 600; font-size: 0.81rem;
    padding: 6px 12px; border: 1px solid transparent;
  }
  .btn-start { background: #2563eb; color: #ffffff; }
  .btn-start:hover { background: #1d4ed8; }
  .btn-stop { background: #dc2626; color: #ffffff; }
  .btn-ghost { background: #1e293b; color: #cbd5e1; border-color: #334155; }
  .btn-ghost:hover { background: #334155; color: #ffffff; }

  .sub-bar {
    background: #f1f5f9; border-bottom: 1px solid #cbd5e1; padding: 7px 14px;
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px;
    font-size: 0.79rem; color: #334155;
  }
  .targets-strip {
    display: flex; align-items: center; gap: 10px; flex-wrap: wrap;
    padding: 8px 14px; background: #ffffff; border-bottom: 1px solid #e2e8f0;
  }
  .t-label { font-size: 0.74rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.04em; color: #475569; }
  .t-box {
    display: inline-flex; align-items: center; justify-content: center;
    width: 40px; height: 40px; border: 1.5px solid #0f172a; border-radius: 4px; background: #f8fafc;
  }

  /* Linha de Treino Prévio Interativa */
  .warmup-strip {
    display: none; background: #eff6ff; border-bottom: 1px solid #bfdbfe; padding: 8px 14px;
  }
  .warmup-row { display: flex; align-items: center; gap: 5px; flex-wrap: wrap; margin-top: 5px; }

  .canvas-area { padding: 10px 12px; max-height: 510px; overflow-y: auto; background: #ffffff; }
  .sheet-locked { opacity: 0.25; filter: blur(3px); pointer-events: none; }

  .std-row { display: flex; align-items: center; gap: 3px; margin-bottom: 3px; }
  .rn { width: 32px; font-size: 0.68rem; font-family: ui-monospace, monospace; color: #64748b; text-align: right; padding-right: 4px; flex-shrink: 0; }
  .aa-target {
    width: 34px; height: 32px; border: 1.5px solid #1d4ed8; background: #eff6ff;
    border-radius: 3px; display: flex; align-items: center; justify-content: center; margin-right: 6px; flex-shrink: 0;
  }
  .cell {
    width: 34px; height: 34px; border: 1px solid #e2e8f0; border-radius: 3px;
    display: flex; align-items: center; justify-content: center; cursor: pointer;
    position: relative; background: #ffffff; flex-shrink: 0;
  }
  .cell:hover { border-color: #475569; background: #f8fafc; }
  .cell.st-1::after {
    content: ""; position: absolute; width: 28px; height: 2.6px;
    background: #1d4ed8; transform: rotate(-48deg); border-radius: 2px; pointer-events: none;
  }
  .cell.st-2::before {
    content: ""; position: absolute; width: 24px; height: 24px;
    border: 2px solid #64748b; border-radius: 50%; pointer-events: none;
  }
  .cell.st-2::after {
    content: ""; position: absolute; width: 24px; height: 2px;
    background: #94a3b8; transform: rotate(-48deg); pointer-events: none;
  }
  .cell.cr-hit { background: #dcfce7 !important; border-color: #16a34a !important; }
  .cell.cr-err { background: #fee2e2 !important; border-color: #dc2626 !important; }
  .cell.cr-omp { background: #fef9c3 !important; border: 1.5px dashed #ca8a04 !important; }

  /* Rotas de Atenção */
  .rota-wrap { max-width: 560px; margin: 0 auto; }
  .rota-row { display: flex; align-items: center; justify-content: center; gap: 6px; padding: 3px 8px; }
  .rota-dir { width: 48px; font-family: ui-monospace, monospace; font-size: 0.7rem; font-weight: 700; color: #475569; text-align: center; flex-shrink: 0; }
  .rota-cell {
    width: 40px; height: 40px; border: 1px solid #cbd5e1; border-radius: 50%;
    display: flex; align-items: center; justify-content: center; cursor: pointer; position: relative; background: #fff;
  }
  .rota-cell.gatilho { border: 3px solid #2563eb !important; background: #eff6ff !important; box-shadow: 0 0 0 2px #bfdbfe; }
  .rota-cell.st-1::after { content: ""; position: absolute; width: 32px; height: 3px; background: #1d4ed8; transform: rotate(-45deg); border-radius: 2px; pointer-events: none; }
  .rota-cell.st-2::before { content: ""; position: absolute; width: 32px; height: 32px; border: 2px solid #64748b; border-radius: 50%; pointer-events: none; }
  .rota-cell.cr-hit { background: #dcfce7 !important; border-color: #16a34a !important; }
  .rota-cell.cr-err { background: #fee2e2 !important; border-color: #dc2626 !important; }
  .rota-cell.cr-omp { background: #fef9c3 !important; border: 2px dashed #ca8a04 !important; }
  .rota-conn { display: flex; justify-content: space-between; padding: 0 58px; font-size: 0.74rem; font-weight: 800; color: #64748b; line-height: 1; }

  /* TEACO-FF Varredura Vertical */
  .v-head-row { display: flex; gap: 4px; margin-bottom: 4px; padding-left: 4px; }
  .v-head { width: 34px; text-align: center; font-family: ui-monospace, monospace; font-size: 0.72rem; font-weight: 800; color: #1d4ed8; }
  .v-grid { display: flex; gap: 4px; padding-left: 4px; }
  .v-col { display: flex; flex-direction: column; gap: 3px; }

  /* BETA-III Códigos */
  .cod-key-strip { display: flex; gap: 6px; flex-wrap: wrap; }
  .cod-pair { border: 1.5px solid #0f172a; border-radius: 4px; overflow: hidden; width: 42px; text-align: center; }
  .cod-sym { background: #f8fafc; height: 30px; display: flex; align-items: center; justify-content: center; border-bottom: 1px solid #cbd5e1; }
  .cod-num { background: #0f172a; color: #ffffff; font-family: ui-monospace, monospace; font-weight: 800; font-size: 0.85rem; padding: 2px 0; }
  .cod-grid { display: grid; grid-template-columns: repeat(10, minmax(46px, 1fr)); gap: 6px; margin-bottom: 10px; }
  .cod-cell {
    border: 1.5px solid #cbd5e1; border-radius: 4px; text-align: center; cursor: pointer; background: #fff;
  }
  .cod-cell.cur { border: 2px solid #2563eb; box-shadow: 0 0 0 2px #bfdbfe; }
  .cod-cell-ans {
    height: 26px; display: flex; align-items: center; justify-content: center;
    font-family: ui-monospace, monospace; font-weight: 800; font-size: 0.92rem; color: #0f172a; border-top: 1px solid #e2e8f0;
  }
  .cod-cell.cr-hit { background: #dcfce7; border-color: #16a34a; }
  .cod-cell.cr-err { background: #fee2e2; border-color: #dc2626; }
  .keypad { display: flex; gap: 5px; justify-content: center; flex-wrap: wrap; padding: 8px; background: #f1f5f9; border-top: 1px solid #cbd5e1; }
  .kp-b { width: 42px; height: 36px; border: 1px solid #94a3b8; border-radius: 4px; background: #ffffff; font-family: ui-monospace, monospace; font-weight: 800; font-size: 1rem; cursor: pointer; }
  .kp-b:hover { background: #0f172a; color: #ffffff; }

  /* Diferenciação TAC/TDO */
  .tdo-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 6px; }
  .tdo-item { display: flex; align-items: center; justify-content: space-between; border: 1px solid #cbd5e1; border-radius: 4px; padding: 5px 8px; background: #fff; }
  .tdo-pair { font-family: ui-monospace, Consolas, monospace; font-size: 0.84rem; font-weight: 600; color: #0f172a; }
  .tdo-btns { display: flex; gap: 4px; }
  .tdo-b { width: 30px; height: 26px; border: 1px solid #94a3b8; background: #f8fafc; border-radius: 3px; font-weight: 700; cursor: pointer; }
  .tdo-b.sel { background: #0f172a; color: #ffffff; border-color: #0f172a; }
  .tdo-item.cr-hit { background: #dcfce7; border-color: #16a34a; }
  .tdo-item.cr-err { background: #fee2e2; border-color: #dc2626; }
  .tdo-item.cr-omp { background: #fef9c3; border-color: #ca8a04; }

  .res-panel { display: none; border-top: 2px solid #0f172a; background: #f8fafc; padding: 12px 14px; }
  .res-kpi-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(112px, 1fr)); gap: 8px; margin: 8px 0; }
  .kpi { background: #ffffff; border: 1px solid #cbd5e1; border-radius: 4px; padding: 6px 10px; }
  .kpi-lbl { font-size: 0.68rem; font-weight: 700; text-transform: uppercase; color: #64748b; }
  .kpi-val { font-size: 1.15rem; font-weight: 800; color: #0f172a; font-family: ui-monospace, monospace; }
  .proto-bar { display: flex; gap: 6px; align-items: center; margin-top: 8px; }
  .proto-in { flex: 1; font-family: ui-monospace, monospace; font-size: 0.76rem; padding: 5px 8px; border: 1px solid #cbd5e1; border-radius: 4px; background: #fff; }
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
      <button class="btn btn-ghost" id="btnWarmup" onclick="toggleWarmup()">Treino Prévio</button>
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
  <div class="warmup-strip" id="warmupStrip"></div>

  <div class="canvas-area sheet-locked" id="canvasArea"></div>
  <div class="keypad" id="betaKeypad" style="display:none;"></div>

  <div class="res-panel" id="resPanel">
    <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
      <strong id="resTitle" style="font-size:0.92rem;">Resultado da Folha (Salvo Automaticamente no Histórico)</strong>
      <span id="resBadge" class="code-pill"></span>
    </div>
    <div class="res-kpi-grid" id="resKpis"></div>
    <div style="font-size:0.76rem; color:#475569; margin-bottom:4px;">
      Crivo ativo na folha acima: verde = acerto | vermelho = erro | amarelo tracejado = omissão até o último item percorrido.
    </div>
    <div class="proto-bar" id="protoBar">
      <input type="text" class="proto-in" id="protoOut" readonly />
      <button class="btn btn-start" onclick="copiarCodigo(this)">Copiar Código</button>
    </div>
  </div>
</div>

<script>
const CFG = __CFG_JSON__;
let rngState = CFG.seed || 20270117;
function rand() { rngState = (rngState * 1664525 + 1013904223) % 4294967296; return rngState / 4294967296; }
function randInt(n) { return Math.floor(rand() * n); }

function saveAutoHist(sigla, cat, P, pct, apto, det) {
  try {
    const KEY = 'pprn_psico_auto_hist_v2';
    const arr = JSON.parse(localStorage.getItem(KEY) || '[]');
    arr.push({
      data: new Date().toLocaleString('pt-BR', {day:'2-digit',month:'2-digit',hour:'2-digit',minute:'2-digit'}),
      sigla, cat, P, pct, apto, det
    });
    localStorage.setItem(KEY, JSON.stringify(arr.slice(-100)));
  } catch(e) {}
}

// Símbolos vetoriais
function svgAcVetor(id, sz=24) {
  const rot = (id % 8) * 45, v = Math.floor(id / 8) % 3;
  let inner = v === 0
    ? '<polygon points="16,4 26,24 16,19 6,24" fill="#0f172a"/>'
    : (v === 1
      ? '<polygon points="16,4 26,24 16,19 6,24" fill="none" stroke="#0f172a" stroke-width="2.2"/><circle cx="16" cy="14" r="2.2" fill="#0f172a"/>'
      : '<polygon points="16,4 26,24 16,19" fill="#0f172a"/><polygon points="16,4 16,19 6,24" fill="none" stroke="#0f172a" stroke-width="2"/>');
  return `<svg width="${sz}" height="${sz}" viewBox="0 0 32 32"><g transform="rotate(${rot} 16 16)">${inner}</g></svg>`;
}

function svgBpa(id, sz=24) {
  const rot = (id % 4) * 90, kind = Math.floor(id / 4) % 4;
  let g = kind === 0
    ? '<path d="M8,22 L8,10 L24,10" fill="none" stroke="#0f172a" stroke-width="2.5" stroke-linecap="round"/><circle cx="19" cy="18" r="2.6" fill="#0f172a"/>'
    : (kind === 1
      ? '<path d="M8,10 L24,10 L24,22" fill="none" stroke="#0f172a" stroke-width="2.5" stroke-linecap="round"/><line x1="10" y1="18" x2="18" y2="18" stroke="#0f172a" stroke-width="2.5"/>'
      : (kind === 2
        ? '<rect x="8" y="8" width="16" height="16" fill="none" stroke="#0f172a" stroke-width="2.2"/><line x1="16" y1="8" x2="16" y2="18" stroke="#0f172a" stroke-width="2.2"/>'
        : '<circle cx="16" cy="16" r="8" fill="none" stroke="#0f172a" stroke-width="2.2"/><line x1="16" y1="5" x2="16" y2="15" stroke="#0f172a" stroke-width="2.4"/>'));
  return `<svg width="${sz}" height="${sz}" viewBox="0 0 32 32"><g transform="rotate(${rot} 16 16)">${g}</g></svg>`;
}

function svgRota(id, sz=28) {
  const glyphs = [
    '<line x1="8" y1="21" x2="24" y2="21" stroke="#0f172a" stroke-width="2.4"/><line x1="16" y1="21" x2="16" y2="9" stroke="#0f172a" stroke-width="2.4"/>',
    '<line x1="8" y1="11" x2="24" y2="11" stroke="#0f172a" stroke-width="2.4"/><line x1="16" y1="11" x2="16" y2="23" stroke="#0f172a" stroke-width="2.4"/>',
    '<line x1="16" y1="8" x2="16" y2="16" stroke="#0f172a" stroke-width="2.3"/><line x1="16" y1="16" x2="9" y2="23" stroke="#0f172a" stroke-width="2.3"/><line x1="16" y1="16" x2="23" y2="23" stroke="#0f172a" stroke-width="2.3"/>',
    '<circle cx="16" cy="16" r="5.5" fill="none" stroke="#0f172a" stroke-width="2.2"/><line x1="16" y1="7" x2="16" y2="25" stroke="#0f172a" stroke-width="2.2"/>',
    '<line x1="9" y1="9" x2="16" y2="16" stroke="#0f172a" stroke-width="2.3"/><line x1="23" y1="9" x2="16" y2="16" stroke="#0f172a" stroke-width="2.3"/><line x1="16" y1="16" x2="16" y2="24" stroke="#0f172a" stroke-width="2.3"/>',
    '<line x1="21" y1="8" x2="21" y2="24" stroke="#0f172a" stroke-width="2.4"/><line x1="9" y1="16" x2="21" y2="16" stroke="#0f172a" stroke-width="2.4"/>',
    '<line x1="11" y1="8" x2="11" y2="24" stroke="#0f172a" stroke-width="2.4"/><line x1="11" y1="16" x2="23" y2="16" stroke="#0f172a" stroke-width="2.4"/>',
    '<line x1="8" y1="16" x2="24" y2="16" stroke="#0f172a" stroke-width="2.2"/><line x1="16" y1="8" x2="16" y2="24" stroke="#0f172a" stroke-width="2.2"/>'
  ];
  return `<svg width="${sz}" height="${sz}" viewBox="0 0 32 32">${glyphs[id % 8]}</svg>`;
}

// TEADI / TEACO-FF: Cruz central com combinações de pontos nos 4 quadrantes (16 variações)
function svgCruzPontos(id, sz=24) {
  const m = id % 16; // bits 0..3 = TL, TR, BR, BL; id 15 = todos os 4 pontos (clássico TEACO-FF!)
  let g = '<line x1="16" y1="6" x2="16" y2="26" stroke="#0f172a" stroke-width="2.1"/><line x1="6" y1="16" x2="26" y2="16" stroke="#0f172a" stroke-width="2.1"/>';
  if (m & 1) g += '<circle cx="11" cy="11" r="2.1" fill="#0f172a"/>';
  if (m & 2) g += '<circle cx="21" cy="11" r="2.1" fill="#0f172a"/>';
  if (m & 4) g += '<circle cx="21" cy="21" r="2.1" fill="#0f172a"/>';
  if (m & 8) g += '<circle cx="11" cy="21" r="2.1" fill="#0f172a"/>';
  return `<svg width="${sz}" height="${sz}" viewBox="0 0 32 32">${g}</svg>`;
}

// Toulouse-Piéron: Quadrado central com haste externa em 8 direções (N, NE, E, SE, S, SW, W, NW)
function svgToulouse(id, sz=24) {
  const d = id % 8;
  const stems = [
    '<line x1="16" y1="10" x2="16" y2="3" stroke="#0f172a" stroke-width="2.4"/>', // N
    '<line x1="22" y1="10" x2="27" y2="5" stroke="#0f172a" stroke-width="2.4"/>', // NE
    '<line x1="22" y1="16" x2="29" y2="16" stroke="#0f172a" stroke-width="2.4"/>', // E
    '<line x1="22" y1="22" x2="27" y2="27" stroke="#0f172a" stroke-width="2.4"/>', // SE
    '<line x1="16" y1="22" x2="16" y2="29" stroke="#0f172a" stroke-width="2.4"/>', // S
    '<line x1="10" y1="22" x2="5" y2="27" stroke="#0f172a" stroke-width="2.4"/>', // SW
    '<line x1="10" y1="16" x2="3" y2="16" stroke="#0f172a" stroke-width="2.4"/>', // W
    '<line x1="10" y1="10" x2="5" y2="5" stroke="#0f172a" stroke-width="2.4"/>'   // NW
  ];
  return `<svg width="${sz}" height="${sz}" viewBox="0 0 32 32"><rect x="10" y="10" width="12" height="12" fill="none" stroke="#0f172a" stroke-width="2.3"/>${stems[d]}</svg>`;
}

// BETA-III Códigos: 9 símbolos simples (1..9)
function svgBetaCod(id, sz=22) {
  const syms = [
    '<line x1="6" y1="16" x2="26" y2="16" stroke="#0f172a" stroke-width="2.6"/>', // 1: —
    '<polyline points="7,22 16,9 25,22" fill="none" stroke="#0f172a" stroke-width="2.5"/>', // 2: ^
    '<rect x="9" y="9" width="14" height="14" fill="none" stroke="#0f172a" stroke-width="2.3"/>', // 3: □
    '<circle cx="16" cy="16" r="7" fill="none" stroke="#0f172a" stroke-width="2.3"/>', // 4: O
    '<line x1="9" y1="9" x2="23" y2="23" stroke="#0f172a" stroke-width="2.4"/><line x1="23" y1="9" x2="9" y2="23" stroke="#0f172a" stroke-width="2.4"/>', // 5: X
    '<line x1="16" y1="7" x2="16" y2="25" stroke="#0f172a" stroke-width="2.4"/><line x1="7" y1="16" x2="25" y2="16" stroke="#0f172a" stroke-width="2.4"/>', // 6: +
    '<polyline points="8,10 16,23 24,10" fill="none" stroke="#0f172a" stroke-width="2.5"/>', // 7: V
    '<line x1="8" y1="12" x2="24" y2="12" stroke="#0f172a" stroke-width="2.4"/><line x1="8" y1="20" x2="24" y2="20" stroke="#0f172a" stroke-width="2.4"/>', // 8: =
    '<polygon points="16,7 25,16 16,25 7,16" fill="none" stroke="#0f172a" stroke-width="2.3"/>' // 9: ◇
  ];
  return `<svg width="${sz}" height="${sz}" viewBox="0 0 32 32">${syms[id % 9]}</svg>`;
}

// Teste d2-R: ids 0,1,2 = 'd' com 2 traços (ALVOS); ids 3..13 = distratores ('d' c/ 1,3,4 traços ou 'p' c/ 1..4 traços)
const D2_SPECS = [
  ['d', 2, 0], ['d', 0, 2], ['d', 1, 1], // 0, 1, 2 -> ALVOS (d + 2 traços)
  ['d', 1, 0], ['d', 0, 1], ['d', 2, 1], ['d', 1, 2], ['d', 2, 2],
  ['p', 2, 0], ['p', 0, 2], ['p', 1, 1], ['p', 1, 0], ['p', 0, 1], ['p', 2, 2]
];
function svgD2(id, sz=26) {
  const [ch, topN, botN] = D2_SPECS[id % D2_SPECS.length];
  let marks = '';
  if (topN === 1) marks += '<line x1="16" y1="2" x2="16" y2="7.5" stroke="#0f172a" stroke-width="2"/>';
  else if (topN === 2) marks += '<line x1="13.2" y1="2" x2="13.2" y2="7.5" stroke="#0f172a" stroke-width="1.9"/><line x1="18.8" y1="2" x2="18.8" y2="7.5" stroke="#0f172a" stroke-width="1.9"/>';
  if (botN === 1) marks += '<line x1="16" y1="24.5" x2="16" y2="30" stroke="#0f172a" stroke-width="2"/>';
  else if (botN === 2) marks += '<line x1="13.2" y1="24.5" x2="13.2" y2="30" stroke="#0f172a" stroke-width="1.9"/><line x1="18.8" y1="24.5" x2="18.8" y2="30" stroke="#0f172a" stroke-width="1.9"/>';
  return `<svg width="${sz}" height="${sz}" viewBox="0 0 32 32">${marks}<text x="16" y="20.5" text-anchor="middle" font-family="ui-monospace,Consolas,monospace" font-weight="800" font-size="14.5" fill="#0f172a">${ch}</text></svg>`;
}

// TECON: 16 símbolos compostos (4 contornos externos × 4 núcleos internos)
function svgTecon(id, sz=24) {
  const out = id % 4, inn = Math.floor(id / 4) % 4;
  let g = out === 0 ? '<circle cx="16" cy="16" r="10" fill="none" stroke="#0f172a" stroke-width="2.2"/>'
        : (out === 1 ? '<rect x="6" y="6" width="20" height="20" fill="none" stroke="#0f172a" stroke-width="2.2"/>'
        : (out === 2 ? '<polygon points="16,4 28,16 16,28 4,16" fill="none" stroke="#0f172a" stroke-width="2.2"/>'
        : '<polygon points="16,5 27,25 5,25" fill="none" stroke="#0f172a" stroke-width="2.2"/>'));
  if (inn === 0) g += '<circle cx="16" cy="17" r="3.1" fill="#0f172a"/>';
  else if (inn === 1) g += '<line x1="10" y1="16" x2="22" y2="16" stroke="#0f172a" stroke-width="2.3"/>';
  else if (inn === 2) g += '<line x1="16" y1="10" x2="16" y2="22" stroke="#0f172a" stroke-width="2.3"/>';
  else g += '<circle cx="16" cy="17" r="3.3" fill="none" stroke="#0f172a" stroke-width="1.9"/>';
  return `<svg width="${sz}" height="${sz}" viewBox="0 0 32 32">${g}</svg>`;
}

function getDrawFn(sub) {
  if (sub === 'ac_vetor') return svgAcVetor;
  if (sub.startsWith('rota_')) return svgRota;
  if (sub === 'teadi' || sub === 'teaco_ff' || sub === 'tealt') return svgCruzPontos;
  if (sub === 'toulouse') return svgToulouse;
  if (sub === 'beta3_cod') return svgBetaCod;
  if (sub === 'd2_r') return svgD2;
  if (sub === 'tecon') return svgTecon;
  return svgBpa;
}

let items = [];
let targets = [];
let rowTargets = [];
let codCur = 0;
let running = false;
let finished = false;
let timeLeft = CFG.tempoSeg;
let timerId = null;

function fmtClock(s) {
  return String(Math.floor(Math.max(0, s) / 60)).padStart(2, '0') + ':' + String(Math.max(0, s) % 60).padStart(2, '0');
}

function beep(freq=740, dur=0.14) {
  try {
    const ctx = new (window.AudioContext || window.webkitAudioContext)();
    const o = ctx.createOscillator(), g = ctx.createGain();
    o.frequency.value = freq; o.connect(g); g.connect(ctx.destination);
    o.start(); g.gain.exponentialRampToValueAtTime(0.0001, ctx.currentTime + dur); o.stop(ctx.currentTime + dur);
  } catch(e) {}
}

function buildData() {
  items = []; targets = []; rowTargets = []; codCur = 0;
  const sub = CFG.subtipo, N = CFG.qtdItens;

  if (sub === 'beta3_cod') {
    for (let i = 0; i < N; i++) {
      const sym = randInt(9);
      items.push({ idx: i, sym, ans: sym + 1, userVal: null });
    }
    return;
  }

  if (sub === 'fdt_flex') {
    for (let i = 0; i < N; i++) {
      const qty = 1 + randInt(5); // 1..5 símbolos
      let dig = 1 + randInt(5);
      if (dig === qty) dig = (dig % 5) + 1; // garante conflito Stroop (ex.: '4 4 4')
      const isBlueRead = (i % 4 === 2); // 25% quadros azuis -> ler o dígito; 75% brancos -> contar quantidade
      const txt = Array(qty).fill(String(dig)).join(' ');
      items.push({ idx: i, txt, isBlueRead, ans: isBlueRead ? dig : qty, userVal: null });
    }
    return;
  }

  if (sub === 'd2_r') {
    targets = [0, 1, 2]; // As 3 formas de 'd' com 2 traços
    const rows = Math.ceil(N / CFG.cols);
    for (let r = 0; r < rows; r++) {
      for (let c = 0; c < CFG.cols; c++) {
        const idx = r * CFG.cols + c;
        if (idx >= N) break;
        const wantT = rand() < 0.44; // proporção clássica d2-R (~43–45% alvos)
        const sym = wantT ? randInt(3) : (3 + randInt(11));
        items.push({ idx, row: r, col: c, sym, isTarget: sym <= 2, state: 0 });
      }
    }
    return;
  }

  if (sub === 'diferenciacao') {
    const chars = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
    for (let i = 0; i < N; i++) {
      const len = 6 + (i % 3);
      let a = ''; for (let k = 0; k < len; k++) a += chars[randInt(chars.length)];
      const isEq = rand() < 0.48;
      let b = a;
      if (!isEq) {
        const pos = randInt(len);
        let rep = chars[randInt(chars.length)];
        if (rep === a[pos]) rep = chars[(chars.indexOf(rep) + 1) % chars.length];
        b = a.slice(0, pos) + rep + a.slice(pos + 1);
      }
      items.push({ idx: i, a, b, isTarget: isEq, state: 0 });
    }
    return;
  }

  if (sub.startsWith('rota_')) {
    targets = sub === 'rota_c' ? [0] : (sub === 'rota_d' ? [2, 3] : [0]);
    let activeTarget = targets[0], nextTriggerAt = 0;
    for (let rIdx = 0; rIdx < N; rIdx++) {
      if (sub === 'rota_a' && rIdx === nextTriggerAt) {
        activeTarget = (rIdx === 0) ? randInt(8) : ((activeTarget + 1 + randInt(7)) % 8);
        nextTriggerAt = rIdx + 11 + randInt(7);
        items.push({ routeIdx: rIdx, sym: activeTarget, isTrigger: true, isTarget: false, state: 0 });
      } else {
        const wantT = rand() < 0.27;
        let sym = 0;
        if (sub === 'rota_c') sym = wantT ? targets[0] : (1 + randInt(7));
        else if (sub === 'rota_d') sym = wantT ? targets[randInt(2)] : [0,1,4,5,6,7][randInt(6)];
        else sym = wantT ? activeTarget : ((activeTarget + 1 + randInt(7)) % 8);
        const isT = (sub === 'rota_c') ? (sym === targets[0]) : (sub === 'rota_d' ? targets.includes(sym) : (sym === activeTarget));
        items.push({ routeIdx: rIdx, sym, isTrigger: false, isTarget: isT, state: 0 });
      }
    }
    return;
  }

  if (sub === 'teaco_ff') {
    targets = [15]; // Cruz com 4 pontos (clássico TEACO-FF)
    for (let i = 0; i < N; i++) {
      const wantT = rand() < 0.28;
      const sym = wantT ? 15 : randInt(15);
      items.push({ idx: i, sym, isTarget: sym === 15, state: 0 });
    }
    return;
  }

  const poolSize = (sub === 'ac_vetor') ? 24 : (sub === 'toulouse' ? 8 : 16);
  const numT = (sub === 'ac_vetor' || sub === 'dividida' || sub === 'teadi' || sub === 'toulouse') ? 3 : (sub === 'tecon' ? 2 : 1);
  if (sub === 'teadi') targets = [0, 15, 3];
  else {
    while (targets.length < numT) {
      const cand = randInt(poolSize);
      if (!targets.includes(cand)) targets.push(cand);
    }
  }

  const rows = Math.ceil(N / CFG.cols);
  for (let r = 0; r < rows; r++) {
    const rt = randInt(poolSize);
    rowTargets.push(rt);
    for (let c = 0; c < CFG.cols; c++) {
      const idx = r * CFG.cols + c;
      if (idx >= N) break;
      const activeSet = (sub === 'alternada' || sub === 'tealt') ? [rt] : targets;
      const wantT = rand() < 0.25;
      let sym = activeSet[randInt(activeSet.length)];
      if (!wantT) { do { sym = randInt(poolSize); } while (activeSet.includes(sym)); }
      items.push({ idx, row: r, col: c, sym, isTarget: activeSet.includes(sym), state: 0 });
    }
  }
}

function toggleWarmup() {
  const el = document.getElementById('warmupStrip');
  if (el.style.display === 'block') { el.style.display = 'none'; return; }
  el.style.display = 'block';
  const sub = CFG.subtipo;
  if (sub === 'beta3_cod' || sub === 'fdt_flex' || sub === 'diferenciacao') {
    el.innerHTML = '<div style="font-size:0.78rem;color:#1e3a8a;"><strong>Treino rápido:</strong> Nesta modalidade você pode usar cliques ou as teclas numéricas do teclado assim que clicar em <em>Iniciar Folha</em>.</div>';
    return;
  }
  const drawFn = getDrawFn(sub);
  const activeSet = (sub === 'alternada' || sub === 'tealt') ? [rowTargets[0]] : targets;
  let h = '<div style="font-size:0.76rem;color:#1e3a8a;font-weight:700;">LINHA DE TREINO PRÉVIO (clique nos alvos iguais ao modelo — feedback instantâneo antes de valer):</div><div class="warmup-row">';
  for (let k = 0; k < 12; k++) {
    const isT = (k % 3 === 1);
    const sym = isT ? activeSet[k % activeSet.length] : ((activeSet[0] + k + 1) % 8);
    h += `<div class="cell" onclick="this.style.background=${isT}?'#dcfce7':'#fee2e2';this.style.borderColor=${isT}?'#16a34a':'#dc2626'">${drawFn(sym, 22)}</div>`;
  }
  h += '</div>';
  el.innerHTML = h;
}

function renderHeader() {
  document.getElementById('uiSigla').textContent = CFG.sigla;
  document.getElementById('uiNome').textContent = CFG.nome;
  document.getElementById('uiDesc').textContent = CFG.descricao;
  document.getElementById('uiClock').textContent = fmtClock(timeLeft);
  document.getElementById('uiRuleTag').textContent = (CFG.subtipo === 'beta3_cod' || CFG.subtipo === 'fdt_flex')
    ? (CFG.subtipo === 'fdt_flex' ? 'Digite 1–5 no teclado (Branco=Qtd | Azul=Dígito)' : 'Digite 1–9 no teclado ou clique abaixo')
    : (CFG.permitirAnulacao ? '1º clique: riscar (/) | 2º clique: anular' : 'Modo Caneta Estrito: sem anulação');

  const strip = document.getElementById('targetsStrip');
  const sub = CFG.subtipo;
  if (sub === 'beta3_cod') {
    let h = '<span class="t-label">Legenda Fixa:</span><div class="cod-key-strip">';
    for (let k = 0; k < 9; k++) h += `<div class="cod-pair"><div class="cod-sym">${svgBetaCod(k, 20)}</div><div class="cod-num">${k+1}</div></div>`;
    h += '</div>';
    strip.innerHTML = h;
  } else if (sub === 'fdt_flex') {
    strip.innerHTML = '<span class="t-label">Regra Dupla FDT:</span><span style="font-size:0.8rem;">Caixa <strong>BRANCA</strong> = conte <strong>QUANTOS</strong> números existem (ex.: <code>4 4 4</code> ➔ <strong>3</strong>) &nbsp;|&nbsp; Caixa <strong style="color:#1d4ed8;">BORDA AZUL</strong> = leia <strong>QUAL É</strong> o número (ex.: <code style="border:1.5px solid #2563eb;padding:1px 4px;background:#eff6ff;">4 4 4</code> ➔ <strong>4</strong>).</span>';
  } else if (sub === 'diferenciacao') {
    strip.innerHTML = '<span class="t-label">Regra:</span><span style="font-size:0.8rem;">Marque <strong>=</strong> para idênticos e <strong>≠</strong> para diferentes (máximo tolerável de 4 erros).</span>';
  } else if (sub === 'alternada' || sub === 'tealt') {
    strip.innerHTML = '<span class="t-label">Alvo Dinâmico por Linha:</span><span style="font-size:0.8rem;">Observe o modelo destacado no quadro azul à esquerda de cada linha horizontal.</span>';
  } else if (sub === 'd2_r') {
    let html = '<span class="t-label">Alvos d2-R (todo "d" com 2 traços):</span>';
    [0, 1, 2].forEach(t => { html += `<span class="t-box">${svgD2(t, 28)}</span>`; });
    html += '<span style="font-size:0.78rem;color:#475569;">(Ignore qualquer <strong>p</strong> e qualquer <strong>d</strong> com 1, 3 ou 4 traços)</span>';
    strip.innerHTML = html;
  } else if (sub === 'rota_a') {
    strip.innerHTML = '<span class="t-label">Regra da Rota A:</span><span style="font-size:0.8rem;">O símbolo em <strong>anel azul</strong> define o novo alvo até o próximo anel azul.</span>';
  } else {
    const drawFn = getDrawFn(sub);
    let html = '<span class="t-label">Modelos-Alvo:</span>';
    targets.forEach(t => { html += `<span class="t-box">${drawFn(t, 28)}</span>`; });
    strip.innerHTML = html;
  }
}

function renderSheet() {
  const area = document.getElementById('canvasArea');
  const sub = CFG.subtipo;
  document.getElementById('betaKeypad').style.display = (sub === 'beta3_cod' || sub === 'fdt_flex') ? 'flex' : 'none';

  if (sub === 'beta3_cod' || sub === 'fdt_flex') {
    let h = '<div class="cod-grid">';
    items.forEach((it, i) => {
      let cls = 'cod-cell' + (i === codCur && running ? ' cur' : '');
      if (finished && it.userVal !== null) cls += (it.userVal === it.ans ? ' cr-hit' : ' cr-err');
      const boxStyle = (sub === 'fdt_flex' && it.isBlueRead) ? 'background:#eff6ff;border-bottom:2px solid #2563eb;outline:2px solid #2563eb;' : '';
      const topHtml = (sub === 'fdt_flex')
        ? `<div style="padding:6px 2px;font-family:ui-monospace,monospace;font-weight:800;font-size:0.78rem;letter-spacing:-0.5px;${boxStyle}">${it.txt}</div>`
        : `<div style="padding:4px 0;">${svgBetaCod(it.sym, 22)}</div>`;
      h += `<div class="${cls}" id="cod_${i}" onclick="selectCod(${i})">${topHtml}<div class="cod-cell-ans">${it.userVal ?? ''}</div></div>`;
    });
    h += '</div>';
    area.innerHTML = h;
    let kp = '';
    const maxD = (sub === 'fdt_flex') ? 5 : 9;
    for (let d = 1; d <= maxD; d++) kp += `<button class="kp-b" onclick="inputCod(${d})">${d}</button>`;
    document.getElementById('betaKeypad').innerHTML = kp;
    return;
  }

  if (sub === 'diferenciacao') {
    let h = '<div class="tdo-grid">';
    items.forEach((it, i) => {
      h += `<div class="tdo-item" id="tdo_${i}"><span class="tdo-pair"><span style="color:#94a3b8;font-size:0.72rem;margin-right:5px;">${String(i+1).padStart(2,'0')}</span>${it.a} | ${it.b}</span>
        <span class="tdo-btns"><button class="tdo-b" id="tdob1_${i}" onclick="clickTdo(${i},1)">=</button><button class="tdo-b" id="tdob2_${i}" onclick="clickTdo(${i},2)">≠</button></span></div>`;
    });
    area.innerHTML = h + '</div>';
    return;
  }

  if (sub.startsWith('rota_')) {
    const cols = 8, rows = Math.ceil(items.length / cols);
    let h = '<div class="rota-wrap">';
    for (let r = 0; r < rows; r++) {
      const ltr = (r % 2 === 0);
      const slice = items.slice(r * cols, (r + 1) * cols);
      const disp = ltr ? slice : slice.slice().reverse();
      h += `<div class="rota-row"><span class="rota-dir">${r===0?'INÍCIO →':(ltr?`L${r+1} →`:(r===rows-1?'← PARE':'←'))}</span>`;
      disp.forEach(it => {
        h += `<div class="rota-cell${it.isTrigger?' gatilho':''}" id="cell_${it.routeIdx}" onclick="clickCell(${it.routeIdx})">${svgRota(it.sym, 26)}</div>`;
      });
      h += `<span class="rota-dir">${!ltr?`← L${r+1}`:(r===rows-1?'PARE':'→')}</span></div>`;
      if (r < rows - 1) h += ltr ? '<div class="rota-conn"><span></span><span>↓ curva</span></div>' : '<div class="rota-conn"><span>↓ curva</span><span></span></div>';
    }
    area.innerHTML = h + '</div>';
    return;
  }

  if (sub === 'teaco_ff') {
    // Varredura VERTICAL serpenteada: col 0 (↓), col 1 (↑), col 2 (↓)...
    const cols = CFG.cols, rows = Math.ceil(items.length / cols);
    let hdr = '<div class="v-head-row">';
    for (let c = 0; c < cols; c++) hdr += `<div class="v-head">${c+1}${c%2===0?'↓':'↑'}</div>`;
    hdr += '</div><div class="v-grid">';
    for (let c = 0; c < cols; c++) {
      const down = (c % 2 === 0);
      hdr += '<div class="v-col">';
      for (let r = 0; r < rows; r++) {
        const orderInCol = down ? r : (rows - 1 - r);
        const idx = c * rows + orderInCol;
        if (idx < items.length) {
          hdr += `<div class="cell" id="cell_${idx}" onclick="clickCell(${idx})">${svgCruzPontos(items[idx].sym, 22)}</div>`;
        }
      }
      hdr += '</div>';
    }
    area.innerHTML = hdr + '</div>';
    return;
  }

  // Grade padrão (AC, BPA-2, Toulouse, TEADI serpenteado horizontal → / ←)
  const drawFn = getDrawFn(sub);
  const rows = Math.ceil(items.length / CFG.cols);
  let h = '';
  for (let r = 0; r < rows; r++) {
    const isTeadiRev = (sub === 'teadi' && r % 2 === 1);
    const slice = items.slice(r * CFG.cols, (r + 1) * CFG.cols);
    const disp = isTeadiRev ? slice.slice().reverse() : slice;
    const tagL = (sub === 'teadi') ? (isTeadiRev ? `←` : `${r+1}→`) : `${r+1}`;
    h += `<div class="std-row"><span class="rn">${tagL}</span>`;
    if (sub === 'alternada' || sub === 'tealt') h += `<span class="aa-target">${drawFn(rowTargets[r], 24)}</span>`;
    disp.forEach(it => {
      h += `<div class="cell" id="cell_${it.idx}" onclick="clickCell(${it.idx})">${drawFn(it.sym, 22)}</div>`;
    });
    if (sub === 'teadi' && isTeadiRev) h += `<span class="rn" style="text-align:left;padding-left:4px;">←${r+1}</span>`;
    h += '</div>';
  }
  area.innerHTML = h;
}

function selectCod(i) { if (!running || finished) return; codCur = i; renderSheet(); }
function inputCod(d) {
  if (!running || finished || codCur >= items.length) return;
  items[codCur].userVal = d;
  codCur = Math.min(items.length - 1, codCur + 1);
  renderSheet();
}
document.addEventListener('keydown', (e) => {
  if ((CFG.subtipo === 'beta3_cod' || CFG.subtipo === 'fdt_flex') && running && !finished) {
    const n = parseInt(e.key, 10);
    const maxK = CFG.subtipo === 'fdt_flex' ? 5 : 9;
    if (n >= 1 && n <= maxK) inputCod(n);
    else if (e.key === 'Backspace' && codCur > 0) { codCur--; items[codCur].userVal = null; renderSheet(); }
  }
});

function clickCell(idx) {
  if (!running || finished) return;
  const it = items[idx];
  if (it.isTrigger) return;
  if (it.state === 0) it.state = 1;
  else if (it.state === 1 && CFG.permitirAnulacao) it.state = 2;
  else if (it.state === 2 && CFG.permitirAnulacao) it.state = 1;
  const el = document.getElementById('cell_' + idx);
  el.classList.remove('st-1', 'st-2');
  if (it.state === 1) el.classList.add('st-1');
  if (it.state === 2) el.classList.add('st-2');
}

function clickTdo(idx, val) {
  if (!running || finished) return;
  const it = items[idx];
  if (!CFG.permitirAnulacao && it.state !== 0) return;
  it.state = (it.state === val) ? 0 : val;
  document.getElementById('tdob1_' + idx).classList.toggle('sel', it.state === 1);
  document.getElementById('tdob2_' + idx).classList.toggle('sel', it.state === 2);
}

function iniciarExame() {
  if (running) return;
  finished = false; running = true; timeLeft = CFG.tempoSeg;
  document.getElementById('warmupStrip').style.display = 'none';
  document.getElementById('canvasArea').classList.remove('sheet-locked');
  document.getElementById('btnStart').style.display = 'none';
  document.getElementById('btnStop').style.display = 'inline-block';
  document.getElementById('resPanel').style.display = 'none';
  if (CFG.subtipo === 'beta3_cod' || CFG.subtipo === 'fdt_flex') renderSheet();
  beep(820, 0.14);

  timerId = setInterval(() => {
    timeLeft--;
    const clk = document.getElementById('uiClock');
    clk.textContent = fmtClock(timeLeft);
    if (timeLeft <= 15) clk.classList.add('warn');
    if (timeLeft <= 0) encerrarExame(true);
  }, 1000);
}

function calcPct(pontos, maxEsp, eo) {
  if (maxEsp <= 0) return 1;
  const r = pontos / Math.max(1, maxEsp);
  const tab = [[0.15,5],[0.24,15],[0.32,25],[0.37,30],[0.43,40],[0.50,50],[0.57,60],[0.64,70],[0.70,75],[0.76,85],[0.83,90],[0.90,95],[0.96,99]];
  let p = 1;
  for (const [lim, val] of tab) { if (r >= lim) p = val; }
  if (eo >= 12) p = Math.max(1, p - 15);
  else if (eo >= 7) p = Math.max(1, p - 7);
  return p;
}

function encerrarExame(porTempo) {
  if (!running && finished) return;
  clearInterval(timerId);
  running = false; finished = true;
  document.getElementById('btnStop').style.display = 'none';
  document.getElementById('btnStart').style.display = 'inline-block';
  document.getElementById('btnStart').textContent = 'Refazer Folha';
  document.getElementById('btnStart').onclick = () => { buildData(); renderHeader(); renderSheet(); iniciarExame(); };
  if (porTempo) beep(420, 0.3);

  let A = 0, E = 0, O = 0, lastReached = -1;
  const sub = CFG.subtipo;

  if (sub === 'beta3_cod' || sub === 'fdt_flex') {
    items.forEach((it, i) => { if (it.userVal !== null) lastReached = i; });
    items.forEach((it, i) => {
      if (it.userVal === null) { if (i <= lastReached) O++; }
      else if (it.userVal === it.ans) A++;
      else E++;
    });
    renderSheet();
  } else if (sub === 'diferenciacao') {
    items.forEach((it, i) => { if (it.state !== 0) lastReached = i; });
    items.forEach((it, i) => {
      const el = document.getElementById('tdo_' + i);
      if (it.state === 0) { if (i <= lastReached) { O++; el.classList.add('cr-omp'); } }
      else if ((it.state === 1) === it.isTarget) { A++; el.classList.add('cr-hit'); }
      else { E++; el.classList.add('cr-err'); }
    });
  } else {
    items.forEach((it, i) => { if (it.state === 1 || it.state === 2) lastReached = i; });
    items.forEach((it, i) => {
      if (it.isTrigger) return;
      const el = document.getElementById('cell_' + i);
      if (it.state === 1) {
        if (it.isTarget) { A++; el.classList.add('cr-hit'); }
        else { E++; el.classList.add('cr-err'); }
      } else if (it.isTarget && i <= lastReached) {
        O++; el.classList.add('cr-omp');
      }
    });
  }

  const P = (sub === 'beta3_cod' || sub === 'fdt_flex') ? Math.max(0, A - E) : (A - (E + O));
  const maxRef = (sub === 'diferenciacao' || sub === 'beta3_cod' || sub === 'fdt_flex') ? items.length : items.filter(x => x.isTarget).length;
  const pct = calcPct(P, maxRef, E + O);
  const qualOk = (sub === 'diferenciacao') ? (E <= 4) : true;
  const apto = (pct >= CFG.cortePercentil) && qualOk;

  document.getElementById('resPanel').style.display = 'block';
  const badge = document.getElementById('resBadge');
  badge.textContent = apto ? `APTO • P${pct}` : (!qualOk ? `QUALIDADE (E=${E}>4)` : `ABAIXO DO CORTE • P${pct}`);
  badge.style.background = apto ? '#065f46' : '#991b1b';
  badge.style.color = '#ffffff';

  document.getElementById('resKpis').innerHTML = `
    <div class="kpi"><div class="kpi-lbl">Acertos (A)</div><div class="kpi-val">${A}</div></div>
    <div class="kpi"><div class="kpi-lbl">Erros (E)</div><div class="kpi-val">${E}</div></div>
    <div class="kpi"><div class="kpi-lbl">Omissões (O)</div><div class="kpi-val">${O}</div></div>
    <div class="kpi"><div class="kpi-lbl">Pontos Líquidos</div><div class="kpi-val">${P}</div></div>
    <div class="kpi"><div class="kpi-lbl">Alcance</div><div class="kpi-val">${lastReached + 1}/${items.length}</div></div>
    <div class="kpi"><div class="kpi-lbl">Percentil Est.</div><div class="kpi-val">P${pct}</div></div>
  `;

  const det = `Alcance ${lastReached+1}/${items.length} | A=${A} E=${E} O=${O}`;
  saveAutoHist(CFG.sigla, 'CAPACIDADE ATENCIONAL', P, pct, apto, det);

  const proto = `PSICO|ATENCAO|${sub.toUpperCase()}|NOME=${CFG.sigla}|CAT=CAPACIDADE ATENCIONAL|A=${A}|E=${E}|O=${O}|P=${P}|PCT=${pct}|QOK=${qualOk?1:0}|DET=${det}`;
  document.getElementById('protoOut').value = proto;
  document.getElementById('protoBar').style.display = CFG.modoBateria ? 'flex' : 'none';
}

function copiarCodigo(btn) {
  const el = document.getElementById('protoOut');
  el.select(); navigator.clipboard.writeText(el.value);
  const old = btn.textContent; btn.textContent = 'Copiado!';
  setTimeout(() => btn.textContent = old, 1400);
}

function gerarNovaFolha() {
  clearInterval(timerId); running = false; finished = false;
  rngState = (rngState + 9973) % 2147483647; timeLeft = CFG.tempoSeg;
  document.getElementById('uiClock').classList.remove('warn');
  document.getElementById('canvasArea').classList.add('sheet-locked');
  document.getElementById('btnStart').style.display = 'inline-block';
  document.getElementById('btnStart').textContent = 'Iniciar Folha';
  document.getElementById('btnStart').onclick = iniciarExame;
  document.getElementById('btnStop').style.display = 'none';
  document.getElementById('resPanel').style.display = 'none';
  buildData(); renderHeader(); renderSheet();
}

buildData();
renderHeader();
renderSheet();
</script>
</body>
</html>"""

    html_app = html_template.replace("__CFG_JSON__", config_js)
    render_html_embed(html_app, height=695, scrolling=True)
    render_barra_sincronizacao(
        key_prefix=key_prefix,
        tipo_esperado="ATENCAO",
        corte_percentil=corte_percentil,
        modo_bateria=modo_bateria,
        on_registro_callback=on_registro_callback,
    )
