"""
Script CLI para incorporar o resultado oficial do TAF (CSV ou XLSX da Avalia)
ao dataset principal `pprn_dados.parquet`, preservando backup automático.

Uso:
    python scripts/integrar_resultado_taf.py caminho_resultado_taf.xlsx
    python scripts/integrar_resultado_taf.py caminho_resultado_taf.csv --parquet pprn_dados.parquet
"""

import argparse
import os
import shutil
import sys
import unicodedata

import pandas as pd


def _norm_col(nome: str) -> str:
    txt = "".join(
        c for c in unicodedata.normalize("NFD", str(nome)) if unicodedata.category(c) != "Mn"
    )
    return txt.upper().strip().replace(" ", "_")


def _norm_status(valor: object) -> str:
    if pd.isna(valor):
        return "NAO_CONVOCADO"
    txt = _norm_col(str(valor))
    if "INAPTO" in txt or "REPROV" in txt:
        return "INAPTO"
    if "AUSENT" in txt or "FALT" in txt or "ELIMIN" in txt:
        return "AUSENTE"
    if "APTO" in txt or "HABILIT" in txt:
        return "APTO"
    return txt or "INDEFINIDO"


def _carregar_tabela(caminho: str) -> pd.DataFrame:
    ext = os.path.splitext(caminho)[1].lower()
    if ext in (".xlsx", ".xls"):
        return pd.read_excel(caminho, dtype=str)
    if ext == ".csv":
        for sep in (";", ","):
            df = pd.read_csv(caminho, sep=sep, dtype=str)
            if len(df.columns) > 1:
                return df
        return pd.read_csv(caminho, dtype=str)
    raise ValueError(f"Formato não suportado: {ext}. Utilize .csv ou .xlsx.")


def _localizar_coluna(colunas: list[str], candidatos: tuple[str, ...]) -> str | None:
    norm_map = {_norm_col(c): c for c in colunas}
    for cand in candidatos:
        if cand in norm_map:
            return norm_map[cand]
    for norm_name, orig in norm_map.items():
        if any(cand in norm_name for cand in candidatos):
            return orig
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Integra o resultado oficial do TAF ao pprn_dados.parquet.")
    parser.add_argument("arquivo_taf", help="Arquivo .csv ou .xlsx com colunas de inscrição e status do TAF.")
    parser.add_argument("--parquet", default="pprn_dados.parquet", help="Caminho do arquivo Parquet principal.")
    parser.add_argument("--dry-run", action="store_true", help="Apenas mostra o resumo sem gravar alterações.")
    args = parser.parse_args()

    if not os.path.exists(args.arquivo_taf):
        print(f"Erro: arquivo não encontrado: {args.arquivo_taf}", file=sys.stderr)
        return 1
    if not os.path.exists(args.parquet):
        print(f"Erro: Parquet não encontrado: {args.parquet}", file=sys.stderr)
        return 1

    df_taf = _carregar_tabela(args.arquivo_taf)
    col_insc = _localizar_coluna(list(df_taf.columns), ("INSCRICAO", "NUM_INSCRICAO", "INSCRICAO_STR"))
    col_status = _localizar_coluna(list(df_taf.columns), ("STATUS_TAF", "RESULTADO_TAF", "SITUACAO", "RESULTADO", "STATUS"))

    if not col_insc or not col_status:
        print(
            f"Erro: não foi possível identificar as colunas de inscrição e status. Colunas encontradas: {list(df_taf.columns)}",
            file=sys.stderr,
        )
        return 1

    df_taf_norm = pd.DataFrame({
        "Inscrição_Key": df_taf[col_insc].astype(str).str.strip().str.replace(r"\.0$", "", regex=True),
        "Status_TAF": df_taf[col_status].apply(_norm_status),
    }).drop_duplicates(subset=["Inscrição_Key"], keep="last")

    df_base = pd.read_parquet(args.parquet)
    chaves_base = df_base["Inscrição"].astype(str).str.strip().str.replace(r"\.0$", "", regex=True)
    mapa_status = dict(zip(df_taf_norm["Inscrição_Key"], df_taf_norm["Status_TAF"]))

    df_base["Status_TAF"] = chaves_base.map(mapa_status).fillna("NAO_CONVOCADO")

    print("=== Resumo da Integração do TAF ===")
    print(f"Linhas no arquivo TAF: {len(df_taf_norm)}")
    print(f"Correspondências no Parquet: {int((df_base['Status_TAF'] != 'NAO_CONVOCADO').sum())}")
    print("\nContagem Geral:")
    print(df_base["Status_TAF"].value_counts().to_string())

    if "Modalidade_Concorrencia" in df_base.columns:
        print("\nContagem por Modalidade:")
        print(pd.crosstab(df_base["Modalidade_Concorrencia"], df_base["Status_TAF"]).to_string())

    if args.dry_run:
        print("\nDry-run concluído. Nenhum arquivo foi alterado.")
        return 0

    backup_path = f"{args.parquet}.bak"
    shutil.copy2(args.parquet, backup_path)
    df_base.to_parquet(args.parquet, index=False)
    print(f"\nBackup salvo em: {backup_path}")
    print(f"Arquivo atualizado: {args.parquet}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
