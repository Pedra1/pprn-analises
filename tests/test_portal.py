"""
Suíte de testes de regressão e fumaça do Portal PPRN.
"""

import io
from pathlib import Path
import pandas as pd
from PIL import Image
from pypdf import PdfReader, PdfWriter
from streamlit.testing.v1 import AppTest

APP_PATH = str(Path(__file__).resolve().parent.parent / "app.py")

from src.data_loader import carregar_dados
from src.investigacao_social.pdf_tools_is import (
    auditar_foto_bytes,
    auditar_pdf_bytes,
    gerar_pdf_documento_is,
    mesclar_pdfs_bytes,
)
from src.simulation import executar_simulacao_pos_bancas
from src.subjudice_logic import construir_classificacao_combinada
from src.tabs.tab_subjudice import _gerar_excel_combinado
from src.tabs.tab_vagas_chamadas import _gerar_excel_chamadas, calcular_fila_chamadas


def test_apptest_modulos_principais_sem_erro():
    for mod in ("resultados", "psicotecnico", "investigacao"):
        at = AppTest.from_file(APP_PATH, default_timeout=30)
        at.query_params["modulo"] = mod
        at.run()
        assert not at.exception, f"Exceção no módulo {mod}: {at.exception}"
        assert not at.error, f"Erro exibido no módulo {mod}: {at.error}"


def test_apptest_deeplink_inscricao():
    at = AppTest.from_file(APP_PATH, default_timeout=30)
    at.query_params["modulo"] = "resultados"
    at.query_params["inscricao"] = "2320032301"
    at.run()
    assert not at.exception, f"Exceção no deep-link de inscrição: {at.exception}"
    assert at.session_state["termo_busca_input"] == "2320032301"


def test_apptest_secoes_psico_e_is():
    for sec in ("baterias", "catalogo", "planilhas", "wordwall", "edital"):
        at = AppTest.from_file(APP_PATH, default_timeout=30)
        at.query_params["modulo"] = "psicotecnico"
        at.query_params["secao"] = sec
        at.run()
        assert not at.exception, f"Exceção em psicotecnico/{sec}: {at.exception}"

    for sec in ("checklist", "estados", "declaracoes", "orientacoes"):
        at = AppTest.from_file(APP_PATH, default_timeout=30)
        at.query_params["modulo"] = "investigacao"
        at.query_params["secao"] = sec
        at.run()
        assert not at.exception, f"Exceção em investigacao/{sec}: {at.exception}"


def test_excel_subjudice_respeita_recorte():
    dados = carregar_dados()
    df_base = dados[0] if isinstance(dados, tuple) else dados

    esperados = [
        ("etnico", "taf", False, 702, 579),
        ("etnico", "taf", True, 625, 521),
        ("etnico", "reserva_taf", False, 454, 331),
        ("etnico", "reserva_taf", True, 399, 295),
    ]
    for mod, esc, ativo, total_esp, pos_ellen in esperados:
        res_comb = construir_classificacao_combinada(
            df_base, modalidade=mod, escopo_etnico=esc, apenas_ativos_taf=ativo
        )
        df_comb = res_comb[0] if isinstance(res_comb, tuple) else res_comb
        df_export = pd.DataFrame({
            "Classificacao_Combinada": df_comb["Class_Combinada"].astype(int),
            "Classificacao_Combinada_Pre_TAF": df_comb["Class_Combinada_Pre_TAF"].astype(int),
            "Posicoes_Subidas_TAF": df_comb["Ganho_Combinado_TAF"].astype(int),
            "Classificacao_Geral": df_comb["Posição_Geral"].astype(int),
            "Posicao_Oficial_Cota_04_11": df_comb["Pos_Oficial_Display"],
            "Nome": df_comb["Nome"],
            "Inscricao": df_comb["Inscrição"].astype(str),
            "Nota_Objetiva": df_comb["Nota Objetiva"].astype(int),
            "Status_TAF_29_12": df_comb["Status_TAF"].astype(str),
            "Sub_Judice": df_comb["Is_Sub_Judice"].map({True: "SIM", False: "NÃO"}),
            "Condicao_Vinculo": df_comb["Condicao_Lista"],
            "Impacto_Simulacao": df_comb["Impacto_Display"],
            "Processo_TJRN": df_comb["Processo_Sub_Judice"].fillna("").astype(str),
        })
        xlsx_bytes = _gerar_excel_combinado(df_export)
        df_lido = pd.read_excel(io.BytesIO(xlsx_bytes))
        assert len(df_lido) == total_esp
        ellen = df_lido[df_lido["Inscricao"].astype(str) == "2320032301"]
        assert not ellen.empty
        assert int(ellen["Classificacao_Combinada"].iloc[0]) == pos_ellen


def test_ranking_pos_taf_regulares_e_separacao_subjudice():
    df_base = carregar_dados()
    assert "Pos_Geral_Pos_TAF" in df_base.columns
    assert "Pos_Geral_Pre_TAF" in df_base.columns
    assert "Status_TAF" in df_base.columns

    # Regulares ativos: exatamente 1.590, numerados 1..1590 sem lacunas e ganho real no TAF [0, 294]
    reg_ativos = df_base.dropna(subset=["Pos_Geral_Pos_TAF"]).sort_values("Pos_Geral_Pos_TAF")
    assert len(reg_ativos) == 1590
    assert list(reg_ativos["Pos_Geral_Pos_TAF"].astype(int)) == list(range(1, 1591))
    assert reg_ativos["Ganho_Geral_Pos_TAF"].between(0, 294).all()

    # Ampla habilitada (>= 119 pts): 975 ativos, ganho [0, 120]
    amp_ativos = df_base.dropna(subset=["Pos_Ampla_Pos_TAF"])
    assert len(amp_ativos) == 975
    assert amp_ativos["Ganho_Ampla_Pos_TAF"].between(0, 120).all()

    # Nenhum Sub Judice liminar pode ocupar a classificação regular
    sj = df_base[df_base["Is_Sub_Judice"].fillna(False)]
    assert len(sj) == 186
    assert sj["Pos_Geral_Pos_TAF"].isna().all()
    assert int((sj["Status_TAF"] == "APTO").sum()) == 158  # +2 fora da lista objetiva = 160

    # Cota Étnica pós-TAF: apenas >= 114 pts (474 ativos de 524 pré-TAF), ganho [0, 50]
    etn_ativos = df_base.dropna(subset=["Pos_Etnico_Pos_TAF"])
    assert len(etn_ativos) == 474
    assert (etn_ativos["Nota Objetiva"] >= 114).all()
    assert etn_ativos["Ganho_Etnico_Pos_TAF"].between(0, 50).all()

    # Cota PCD pós-TAF: 385 ativos, ganho [0, 149]
    pcd_ativos = df_base.dropna(subset=["Pos_PCD_Pos_TAF"])
    assert len(pcd_ativos) == 385
    assert pcd_ativos["Ganho_PCD_Pos_TAF"].between(0, 149).all()

    assert int((df_base["Status_TAF"] == "GESTANTE").sum()) == 5
    assert int(df_base["Vaga_Imediata_Pos_TAF"].sum()) == 200

    # Simulador em modo real pós-TAF com 0% de atrito adicional bate 100% com a fila real
    _, res_real, _, _, _ = executar_simulacao_pos_bancas(
        df_base,
        modo="real_bancas",
        taxa_reversao_etnico_pct=0,
        taxa_reversao_pcd_pct=0,
        taxa_taf_pct=0,
        usar_taf_real=True,
    )
    assert res_real["total_aptos_taf"] == 1590
    assert res_real["ultimo_ampla_orig"] == 149
    assert res_real["ultimo_etnico_orig"] == 67
    assert res_real["ultimo_pcd_orig"] == 25


def test_pdf_tools_geracao_auditoria_e_mesclagem():
    pdf1 = gerar_pdf_documento_is(
        "DECLARAÇÃO DE TESTE — EDITAL Nº 002/2026",
        'Subitem 17.3.1, alínea "k" • Texto com travessão — e aspas “curvas”',
        "Parágrafo com caracteres especiais: ≥ 90 dias, ≤ 1 MB, – ok.\n\n________________________________________\nNOME TESTE",
    )
    aud1 = auditar_pdf_bytes("decl_k.pdf", pdf1)
    assert aud1["valido"] is True
    assert aud1["protegido_senha"] is False
    assert aud1["paginas"] == 1

    # PDF protegido por senha deve ser bloqueado
    writer_enc = PdfWriter()
    for p in PdfReader(io.BytesIO(pdf1)).pages:
        writer_enc.add_page(p)
    writer_enc.encrypt("1234")
    buf_enc = io.BytesIO()
    writer_enc.write(buf_enc)
    aud_enc = auditar_pdf_bytes("protegido.pdf", buf_enc.getvalue())
    assert aud_enc["valido"] is False
    assert aud_enc["protegido_senha"] is True
    assert aud_enc["status"] == "BLOQUEADO"

    # Mesclagem de 2 PDFs válidos resulta em 2 páginas sem senha
    merged, erros = mesclar_pdfs_bytes([("p1.pdf", pdf1), ("p2.pdf", pdf1)])
    assert not erros
    assert merged is not None
    aud_m = auditar_pdf_bytes("merged.pdf", merged)
    assert aud_m["valido"] is True
    assert aud_m["paginas"] == 2

    # Mesclagem deve recusar PDF protegido por senha
    merged_err, erros_enc = mesclar_pdfs_bytes([("p1.pdf", pdf1), ("enc.pdf", buf_enc.getvalue())])
    assert merged_err is None
    assert len(erros_enc) == 1


def test_auditoria_foto():
    # Foto branca válida e leve
    img_ok = Image.new("RGB", (400, 500), (255, 255, 255))
    buf_ok = io.BytesIO()
    img_ok.save(buf_ok, format="JPEG", quality=85)
    info_ok = auditar_foto_bytes("foto_ok.jpg", buf_ok.getvalue())
    assert info_ok["valido"] is True
    assert info_ok["fundo_claro"] is True
    assert not info_ok["alertas"]

    # Foto acima de 1 MB (PNG ruído grande ou payload > 1024 KB)
    img_dark = Image.new("RGB", (600, 600), (20, 20, 20))
    buf_dark = io.BytesIO()
    img_dark.save(buf_dark, format="JPEG", quality=80)
    info_dark = auditar_foto_bytes("foto_escura.jpg", buf_dark.getvalue())
    assert info_dark["fundo_claro"] is False
    assert any("escuras" in a for a in info_dark["alertas"])

    # Simula arquivo > 1 MB
    padded = buf_ok.getvalue() + b"\x00" * (1100 * 1024)
    info_big = auditar_foto_bytes("foto_grande.jpg", padded)
    assert info_big["valido"] is False
    assert any("1.024 KB" in a for a in info_big["alertas"])


def test_aba_vagas_imediatas_e_fila_chamadas():
    df_base = carregar_dados()
    df_fila, df_cortes, resumo = calcular_fila_chamadas(
        df_base, incluir_gestantes=True, alternancia_pcd="edital"
    )

    assert resumo["total_ativos"] == 1590
    assert resumo["total_cr"] == 1390
    assert resumo["etn_absorvidos_200"] == 24
    assert resumo["pcd_absorvidos_200"] == 2
    assert resumo["corte_ac_200"] == 128
    assert resumo["corte_etn_200"] == 125
    assert resumo["corte_pcd_200"] == 118

    # Valida integridade das 200 vagas imediatas (140 AC + 40 ÉT-R + 20 PcD)
    df_200 = df_fila[df_fila["Faixa"] == "200 Vagas Imediatas"]
    assert len(df_200) == 200
    assert int((df_200["Lista_Cod"] == "AC").sum()) == 140
    assert int((df_200["Lista_Cod"] == "ETN").sum()) == 40
    assert int((df_200["Lista_Cod"] == "PCD").sum()) == 20

    # Valida posição auditada de Pedro Nildo (36º de 40 na Cota Étnico-Racial)
    pedro = df_fila[df_fila["Inscrição_Str"] == "2320000136"].iloc[0]
    assert pedro["Faixa"] == "200 Vagas Imediatas"
    assert pedro["Lista_Cod"] == "ETN"
    assert int(pedro["Pos_Na_Lista"]) == 36

    # Valida intercalação do CR (203/208 ÉT-R, 204/214 PcD pelo Subitem 6.1.1)
    assert df_fila[df_fila["Chamada_Global"] == 203].iloc[0]["Lista_Cod"] == "ETN"
    assert df_fila[df_fila["Chamada_Global"] == 204].iloc[0]["Lista_Cod"] == "PCD"
    assert df_fila[df_fila["Chamada_Global"] == 208].iloc[0]["Lista_Cod"] == "ETN"

    # Valida exportação Excel multi-aba
    xlsx_bytes = _gerar_excel_chamadas(df_fila, df_cortes)
    xl = pd.ExcelFile(io.BytesIO(xlsx_bytes))
    assert set(xl.sheet_names) == {
        "Vagas_Imediatas_200",
        "Cadastro_Reserva_201+",
        "Cortes_por_Cenario",
    }
    assert len(pd.read_excel(io.BytesIO(xlsx_bytes), sheet_name="Vagas_Imediatas_200")) == 200
