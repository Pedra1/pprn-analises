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
from src.subjudice_logic import construir_classificacao_combinada
from src.tabs.tab_subjudice import _gerar_excel_combinado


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
        ("etnico", "taf", 776, 596),
        ("etnico", "reserva_taf", 447, 330),
    ]
    for mod, esc, total_esp, pos_ellen in esperados:
        res_comb = construir_classificacao_combinada(df_base, modalidade=mod, escopo_etnico=esc)
        df_comb = res_comb[0] if isinstance(res_comb, tuple) else res_comb
        df_export = pd.DataFrame({
            "Classificacao_Combinada": df_comb["Class_Combinada"].astype(int),
            "Classificacao_Geral": df_comb["Posição_Geral"].astype(int),
            "Posicao_Oficial_Cota_04_11": df_comb["Pos_Oficial_Display"],
            "Nome": df_comb["Nome"],
            "Inscricao": df_comb["Inscrição"].astype(str),
            "Nota_Objetiva": df_comb["Nota Objetiva"].astype(int),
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
