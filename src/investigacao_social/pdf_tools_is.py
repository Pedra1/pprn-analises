"""
Ferramentas em memória para geração, auditoria e mesclagem de documentos da Investigação Social.
Todos os arquivos enviados ficam apenas na memória RAM da sessão e não são gravados em disco.
"""

import io
from typing import Any

from fpdf import FPDF
from PIL import Image
from pypdf import PdfReader, PdfWriter


_MAPA_LATIN1 = {
    "—": "-",
    "–": "-",
    "―": "-",
    "−": "-",
    "“": '"',
    "”": '"',
    "„": '"',
    "‘": "'",
    "’": "'",
    "‚": "'",
    "•": "-",
    "·": "-",
    "…": "...",
    "≥": ">=",
    "≤": "<=",
    "≠": "!=",
    "×": "x",
    "\u00a0": " ",
    "\u200b": "",
}


def _sanitizar_latin1(texto: str) -> str:
    """Converte caracteres fora da faixa Latin-1 para equivalentes seguros no FPDF."""
    if not texto:
        return ""
    out = texto
    for orig, dest in _MAPA_LATIN1.items():
        if orig in out:
            out = out.replace(orig, dest)
    return out.encode("latin-1", "replace").decode("latin-1")


def gerar_pdf_documento_is(titulo: str, subtitulo: str, corpo: str) -> bytes:
    """
    Gera um PDF A4 formal, limpo e sem senha, pronto para assinatura digital
    no assinador.iti.br ou impressão e assinatura manual.
    """
    pdf = FPDF(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.set_margins(left=20, top=20, right=20)
    pdf.add_page()

    # Cabeçalho institucional discreto
    largura_util = 170
    if titulo:
        pdf.set_font("Helvetica", "B", 12)
        pdf.set_text_color(15, 23, 42)
        pdf.set_x(20)
        pdf.multi_cell(largura_util, 6.5, _sanitizar_latin1(titulo.strip()), align="C", new_x="LMARGIN", new_y="NEXT")
    if subtitulo:
        pdf.set_font("Helvetica", "", 9.5)
        pdf.set_text_color(71, 85, 105)
        pdf.set_x(20)
        pdf.multi_cell(largura_util, 5.2, _sanitizar_latin1(subtitulo.strip()), align="C", new_x="LMARGIN", new_y="NEXT")

    pdf.ln(3)
    pdf.set_draw_color(203, 213, 225)
    pdf.line(20, pdf.get_y(), 190, pdf.get_y())
    pdf.ln(6)

    # Corpo preservando parágrafos e linhas de assinatura
    pdf.set_font("Helvetica", "", 10.5)
    pdf.set_text_color(30, 41, 59)

    for linha in corpo.splitlines():
        linha_limpa = _sanitizar_latin1(linha.rstrip())
        if not linha_limpa.strip():
            pdf.ln(3.5)
            continue
        pdf.set_x(20)
        if set(linha_limpa.strip()) <= {"_", "-"} and len(linha_limpa.strip()) >= 12:
            pdf.ln(4)
            pdf.cell(largura_util, 5.5, linha_limpa, new_x="LMARGIN", new_y="NEXT", align="C")
            continue
        pdf.multi_cell(largura_util, 5.6, linha_limpa, align="L", new_x="LMARGIN", new_y="NEXT")

    return bytes(pdf.output())


def auditar_pdf_bytes(nome_arquivo: str, dados: bytes) -> dict[str, Any]:
    """
    Audita um arquivo PDF em memória verificando integridade, quantidade de páginas
    e se possui proteção por senha (criptografia).
    """
    tamanho_kb = round(len(dados) / 1024.0, 1)
    if not dados:
        return {
            "nome": nome_arquivo,
            "valido": False,
            "protegido_senha": False,
            "paginas": 0,
            "tamanho_kb": 0.0,
            "status": "ERRO",
            "mensagem": "Arquivo vazio.",
        }

    try:
        reader = PdfReader(io.BytesIO(dados))
    except Exception as exc:
        return {
            "nome": nome_arquivo,
            "valido": False,
            "protegido_senha": False,
            "paginas": 0,
            "tamanho_kb": tamanho_kb,
            "status": "ERRO",
            "mensagem": f"PDF inválido ou corrompido ({exc.__class__.__name__}).",
        }

    if reader.is_encrypted:
        # Tenta abrir com senha vazia (alguns PDFs têm restrição só de edição, sem senha de leitura)
        try:
            res = reader.decrypt("")
        except Exception:
            res = 0
        if res == 0:
            return {
                "nome": nome_arquivo,
                "valido": False,
                "protegido_senha": True,
                "paginas": 0,
                "tamanho_kb": tamanho_kb,
                "status": "BLOQUEADO",
                "mensagem": "PDF protegido por senha. Gere uma cópia sem senha (Imprimir > Salvar como PDF) antes do envio.",
            }

    try:
        paginas = len(reader.pages)
    except Exception as exc:
        return {
            "nome": nome_arquivo,
            "valido": False,
            "protegido_senha": False,
            "paginas": 0,
            "tamanho_kb": tamanho_kb,
            "status": "ERRO",
            "mensagem": f"Não foi possível ler as páginas ({exc.__class__.__name__}).",
        }

    if paginas == 0:
        return {
            "nome": nome_arquivo,
            "valido": False,
            "protegido_senha": False,
            "paginas": 0,
            "tamanho_kb": tamanho_kb,
            "status": "ERRO",
            "mensagem": "PDF sem páginas.",
        }

    msg = "Apto: abre direto sem senha."
    if tamanho_kb > 5120:
        msg = "Abre sem senha, mas arquivo acima de 5 MB (verifique limite no portal da banca)."

    return {
        "nome": nome_arquivo,
        "valido": True,
        "protegido_senha": False,
        "paginas": paginas,
        "tamanho_kb": tamanho_kb,
        "status": "OK",
        "mensagem": msg,
    }


def mesclar_pdfs_bytes(arquivos: list[tuple[str, bytes]]) -> tuple[bytes | None, list[str]]:
    """
    Mescla uma lista ordenada de (nome, bytes) em um único PDF sem senha.
    Retorna (bytes_pdf, lista_erros).
    """
    if not arquivos:
        return None, ["Nenhum arquivo informado."]

    erros: list[str] = []
    writer = PdfWriter()

    for nome, dados in arquivos:
        audit = auditar_pdf_bytes(nome, dados)
        if not audit["valido"]:
            erros.append(f"{nome}: {audit['mensagem']}")
            continue
        reader = PdfReader(io.BytesIO(dados))
        if reader.is_encrypted:
            reader.decrypt("")
        for page in reader.pages:
            writer.add_page(page)

    if erros:
        return None, erros

    buf = io.BytesIO()
    writer.write(buf)
    return buf.getvalue(), []


def auditar_foto_bytes(nome_arquivo: str, dados: bytes) -> dict[str, Any]:
    """
    Valida uma foto de rosto para a Investigação Social:
    formato (JPEG/PNG), tamanho <= 1.024 KB, resolução e luminosidade média das bordas.
    """
    tamanho_kb = round(len(dados) / 1024.0, 1)
    if not dados:
        return {
            "nome": nome_arquivo,
            "valido": False,
            "formato": "",
            "largura": 0,
            "altura": 0,
            "tamanho_kb": 0.0,
            "fundo_claro": False,
            "luminancia_bordas": 0.0,
            "alertas": ["Arquivo vazio."],
        }

    try:
        with Image.open(io.BytesIO(dados)) as img:
            formato = (img.format or "").upper()
            largura, altura = img.size
            rgb = img.convert("RGB")
            # Amostra faixas superiores e laterais (aprox. 8% das bordas)
            fx = max(1, int(largura * 0.08))
            fy = max(1, int(altura * 0.08))
            amostras = []
            for box in (
                (0, 0, largura, fy),
                (0, fy, fx, altura - fy),
                (largura - fx, fy, largura, altura - fy),
            ):
                if box[2] > box[0] and box[3] > box[1]:
                    crop = rgb.crop(box).resize((24, 24))
                    pixels = list(crop.get_flattened_data() if hasattr(crop, "get_flattened_data") else crop.getdata())
                    amostras.extend(pixels)
            if amostras:
                lum = sum(0.299 * r + 0.587 * g + 0.114 * b for r, g, b in amostras) / len(amostras)
            else:
                lum = 0.0
    except Exception as exc:
        return {
            "nome": nome_arquivo,
            "valido": False,
            "formato": "",
            "largura": 0,
            "altura": 0,
            "tamanho_kb": tamanho_kb,
            "fundo_claro": False,
            "luminancia_bordas": 0.0,
            "alertas": [f"Imagem inválida ou corrompida ({exc.__class__.__name__})."],
        }

    alertas: list[str] = []
    if formato not in ("JPEG", "JPG", "PNG"):
        alertas.append(f"Formato {formato or 'desconhecido'}; prefira JPG ou PNG.")
    if tamanho_kb > 1024.0:
        alertas.append(f"Tamanho acima do limite do edital ({tamanho_kb:.1f} KB > 1.024 KB).")
    if largura < 300 or altura < 300:
        alertas.append(f"Resolução baixa ({largura}x{altura} px); recomenda-se pelo menos 300x400 px.")

    fundo_claro = lum >= 205.0
    if not fundo_claro:
        alertas.append(
            f"Bordas parecem escuras ou coloridas (luminosidade média {lum:.0f}/255). Confira se o fundo está totalmente branco."
        )

    valido = tamanho_kb <= 1024.0 and formato in ("JPEG", "JPG", "PNG") and largura >= 200 and altura >= 200
    return {
        "nome": nome_arquivo,
        "valido": valido,
        "formato": formato,
        "largura": largura,
        "altura": altura,
        "tamanho_kb": tamanho_kb,
        "fundo_claro": fundo_claro,
        "luminancia_bordas": round(lum, 1),
        "alertas": alertas,
    }
