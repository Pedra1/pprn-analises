"""
Processa o Edital de Resultado Preliminar do TAF (29/12/2026) e seu Anexo Único,
atualiza `pprn_dados.parquet` a partir do backup limpo `pprn_dados.parquet.bak_20dez`
com status do TAF, novas classificações pós-TAF e ganhos de posição REAIS causados
exclusivamente pelo TAF (comparados contra o Pré-TAF dos convocados regulares),
mantendo os Sub Judice liminares em tratamento separado.
"""

import os
import re
import shutil
import numpy as np
import pandas as pd
from pypdf import PdfReader


PASTA_ATUALIZACAO = "Atualização 29 de dezembro"
ANEXO_PDF = os.path.join(
    PASTA_ATUALIZACAO,
    "ANEXO ÚNICO - EDITAL DE RESULTADO PRELIMINAR DO TESTE DE APTIDÃO FÍSICA.pdf",
)
PARQUET_PATH = "pprn_dados.parquet"
BACKUP_PATH = "pprn_dados.parquet.bak_20dez"
MODALIDADES_REGULARES = {
    "Ampla Concorrência (AC)",
    "Cota Étnico-Racial (ÉT-R)",
    "Cota PCD (PCD)",
}


def extrair_anexo_taf(pdf_path: str) -> pd.DataFrame:
    reader = PdfReader(pdf_path)
    pat = re.compile(r"^(.+?)\s+(\d{10})\s+([A-ZÀ-Ú\s]+?)\s*$")
    rows = []
    unparsed = []

    for pno, page in enumerate(reader.pages, 1):
        txt = page.extract_text() or ""
        for raw_line in txt.splitlines():
            line = " ".join(raw_line.split())
            if not line or line.startswith(
                (
                    "GOVERNO DO ESTADO",
                    "SECRETARIA DE ESTADO",
                    "ANEXO ÚNICO",
                    "CONCURSO PÚBLICO",
                    "POLICIAL PENAL",
                    "Nome Inscrição",
                )
            ):
                continue
            m = pat.match(line)
            if m:
                nome, insc, res = m.groups()
                rows.append(
                    {
                        "Nome_PDF": nome.strip(),
                        "Inscricao": insc.strip(),
                        "Status_TAF_PDF": res.strip().upper(),
                        "SJ_No_PDF_TAF": "(SUB JUDICE)" in nome.upper(),
                    }
                )
            else:
                unparsed.append((pno, line))

    if unparsed:
        raise RuntimeError(f"Linhas não interpretadas no PDF ({len(unparsed)}): {unparsed[:5]}")

    df_taf = pd.DataFrame(rows)
    if len(df_taf) != 2071 or df_taf["Inscricao"].nunique() != 2071:
        raise RuntimeError(
            f"Contagem inesperada no Anexo Único: {len(df_taf)} linhas, {df_taf['Inscricao'].nunique()} únicas"
        )
    return df_taf


def main() -> int:
    df_taf = extrair_anexo_taf(ANEXO_PDF)
    print(f"Extraídos {len(df_taf)} registros únicos do Anexo Único (0 linhas perdidas).")

    if not os.path.exists(BACKUP_PATH):
        shutil.copy2(PARQUET_PATH, BACKUP_PATH)
        print(f"Backup criado: {BACKUP_PATH}")

    # Sempre parte do snapshot limpo de 20/12 para garantir idempotência exata
    df = pd.read_parquet(BACKUP_PATH).copy()
    insc_key = df["Inscrição"].astype(str).str.strip()

    mapa_status = dict(zip(df_taf["Inscricao"], df_taf["Status_TAF_PDF"]))
    mapa_sj_pdf = dict(zip(df_taf["Inscricao"], df_taf["SJ_No_PDF_TAF"]))

    df["Status_TAF"] = insc_key.map(mapa_status).fillna("NAO_CONVOCADO")
    df["Ativo_Pos_TAF"] = df["Status_TAF"].isin(["APTO", "GESTANTE"])
    df["SJ_No_PDF_TAF"] = insc_key.map(mapa_sj_pdf).fillna(False).astype(bool)

    # Identifica os 9 novos liminares fora da lista regular marcados (Sub Judice) no Anexo Único
    is_regular_conv = df["Modalidade_Convocacao_TAF"].isin(MODALIDADES_REGULARES)
    is_sj_prev = df["Is_Sub_Judice"].fillna(False).astype(bool)
    novos_sj_mask = (~is_regular_conv) & df["SJ_No_PDF_TAF"] & (~is_sj_prev)
    qtd_novos_sj = int(novos_sj_mask.sum())
    print(f"Novos Sub Judice liminares na base (ausentes até 20/12): {qtd_novos_sj}")
    if qtd_novos_sj > 0:
        df.loc[novos_sj_mask, "Is_Sub_Judice"] = True
        df.loc[novos_sj_mask, "Convocado_TAF_Oficial"] = True
        df.loc[novos_sj_mask, "Tipo_Sub_Judice"] = "Liminar TAF (Anexo Único 29/12)"
        df.loc[novos_sj_mask, "Data_Edital_Sub_Judice"] = "29/12/2026"
        df.loc[novos_sj_mask, "Processo_Sub_Judice"] = df.loc[
            novos_sj_mask, "Processo_Sub_Judice"
        ].replace("", "Consta no Anexo Único (29/12)")

    df["Is_Sub_Judice"] = df["Is_Sub_Judice"].fillna(False).astype(bool)

    # Regulares convocados (1.884) e regulares ativos pós-TAF (1.590) — sem Sub Judice liminares
    mask_reg_all = is_regular_conv & (~df["Is_Sub_Judice"])
    mask_reg_ativo = mask_reg_all & df["Ativo_Pos_TAF"]

    df_reg_all = df[mask_reg_all].sort_values(by="Posição_Geral", ascending=True)
    df_reg_ativo = df[mask_reg_ativo].sort_values(by="Posição_Geral", ascending=True)
    assert len(df_reg_all) == 1884, f"Esperado 1884 regulares, obtido {len(df_reg_all)}"
    assert len(df_reg_ativo) == 1590, f"Esperado 1590 regulares ativos, obtido {len(df_reg_ativo)}"

    # Limpa colunas pós-TAF e pré-TAF antes de recalcular
    for col in (
        "Pos_Geral_Pre_TAF",
        "Pos_Geral_Pos_TAF",
        "Ganho_Geral_Pos_TAF",
        "Pos_Ampla_Pre_TAF",
        "Pos_Ampla_Pos_TAF",
        "Ganho_Ampla_Pos_TAF",
        "Pos_Etnico_Pos_TAF",
        "Ganho_Etnico_Pos_TAF",
        "Pos_PCD_Pos_TAF",
        "Ganho_PCD_Pos_TAF",
    ):
        df[col] = np.nan

    df["Vaga_Imediata_Pos_TAF"] = False
    df["Modalidade_Vaga_Pos_TAF"] = "Fora da Lista Regular Pós-TAF"
    df.loc[mask_reg_all & (~df["Ativo_Pos_TAF"]), "Modalidade_Vaga_Pos_TAF"] = "Eliminado / Ausente no TAF (Preliminar)"
    df.loc[df["Is_Sub_Judice"], "Modalidade_Vaga_Pos_TAF"] = "Sub Judice (Análise Separada)"

    # 1. Posição Geral Pré-TAF (1..1884) e Pós-TAF (1..1590) com ganho REAL no TAF
    df.loc[df_reg_all.index, "Pos_Geral_Pre_TAF"] = np.arange(1, len(df_reg_all) + 1)
    idx_geral = df_reg_ativo.index
    pos_geral_nova = np.arange(1, len(idx_geral) + 1)
    df.loc[idx_geral, "Pos_Geral_Pos_TAF"] = pos_geral_nova
    df.loc[idx_geral, "Ganho_Geral_Pos_TAF"] = (
        df.loc[idx_geral, "Pos_Geral_Pre_TAF"].astype(float) - pos_geral_nova
    )

    # 2. Posição Ampla (habilitados no corte >= 119 pts: 1095 pré-TAF -> 975 ativos pós-TAF)
    df_amp_pre = df_reg_all[df_reg_all["Nota Objetiva"] >= 119]
    df_amp_ativo = df_reg_ativo[df_reg_ativo["Nota Objetiva"] >= 119]
    df.loc[df_amp_pre.index, "Pos_Ampla_Pre_TAF"] = np.arange(1, len(df_amp_pre) + 1)
    idx_amp = df_amp_ativo.index
    pos_amp_nova = np.arange(1, len(idx_amp) + 1)
    df.loc[idx_amp, "Pos_Ampla_Pos_TAF"] = pos_amp_nova
    df.loc[idx_amp, "Ganho_Ampla_Pos_TAF"] = (
        df.loc[idx_amp, "Pos_Ampla_Pre_TAF"].astype(float) - pos_amp_nova
    )

    # 3. Posição Cota Étnica Pós-TAF (APENAS cotistas que atingiram o corte ÉT-R >= 114 pts: 524 -> 474)
    df_etn_pre = df_reg_all[
        df_reg_all["Cota_Etnico_Apta_Definitivo"].fillna(False) & (df_reg_all["Nota Objetiva"] >= 114)
    ]
    df_etn_ativo = df_reg_ativo[
        df_reg_ativo["Cota_Etnico_Apta_Definitivo"].fillna(False) & (df_reg_ativo["Nota Objetiva"] >= 114)
    ]
    assert len(df_etn_pre) == 524, f"Esperado 524 étnicos >=114 pré-TAF, obtido {len(df_etn_pre)}"
    assert len(df_etn_ativo) == 474, f"Esperado 474 étnicos >=114 ativos, obtido {len(df_etn_ativo)}"
    idx_etn = df_etn_ativo.index
    pos_etn_nova = np.arange(1, len(idx_etn) + 1)
    df.loc[idx_etn, "Pos_Etnico_Pos_TAF"] = pos_etn_nova
    df.loc[idx_etn, "Ganho_Etnico_Pos_TAF"] = (
        df.loc[idx_etn, "Nova_Pos_Lista_Etnico_Definitivo"].astype(float) - pos_etn_nova
    )

    # 4. Posição Cota PCD Pós-TAF (todos PCDs deferidos: 534 -> 385 ativos)
    df_pcd_ativo = df_reg_ativo[df_reg_ativo["Cota_PCD_Apta_Definitivo"].fillna(False)]
    assert len(df_pcd_ativo) == 385, f"Esperado 385 PCDs ativos, obtido {len(df_pcd_ativo)}"
    idx_pcd = df_pcd_ativo.index
    pos_pcd_nova = np.arange(1, len(idx_pcd) + 1)
    df.loc[idx_pcd, "Pos_PCD_Pos_TAF"] = pos_pcd_nova
    df.loc[idx_pcd, "Ganho_PCD_Pos_TAF"] = (
        df.loc[idx_pcd, "Nova_Pos_Lista_PCD_Definitivo"].astype(float) - pos_pcd_nova
    )

    # 5. Vagas Imediatas Pós-TAF (200 vagas: 140 AC + 40 ÉT-R + 20 PCD, com absorção na AC)
    df.loc[idx_geral, "Modalidade_Vaga_Pos_TAF"] = "Cadastro de Reserva Pós-TAF"
    idx_140_ac = idx_amp[:140]
    df.loc[idx_140_ac, "Vaga_Imediata_Pos_TAF"] = True
    df.loc[idx_140_ac, "Modalidade_Vaga_Pos_TAF"] = "Vaga Imediata — Ampla (140 vagas)"

    set_140_ac = set(idx_140_ac)
    idx_40_etn = [i for i in idx_etn if i not in set_140_ac][:40]
    df.loc[idx_40_etn, "Vaga_Imediata_Pos_TAF"] = True
    df.loc[idx_40_etn, "Modalidade_Vaga_Pos_TAF"] = "Vaga Imediata — Cota Étnica (40 vagas)"

    set_ocupadas = set_140_ac.union(idx_40_etn)
    idx_20_pcd = [i for i in idx_pcd if i not in set_ocupadas][:20]
    df.loc[idx_20_pcd, "Vaga_Imediata_Pos_TAF"] = True
    df.loc[idx_20_pcd, "Modalidade_Vaga_Pos_TAF"] = "Vaga Imediata — Cota PCD (20 vagas)"

    # Asserções forenses estritas
    assert (df.loc[idx_geral, "Ganho_Geral_Pos_TAF"].between(0, 294)).all(), "Ganho geral fora de [0, 294]!"
    assert (df.loc[idx_amp, "Ganho_Ampla_Pos_TAF"].between(0, 120)).all(), "Ganho ampla fora de [0, 120]!"
    assert (df.loc[idx_etn, "Ganho_Etnico_Pos_TAF"].between(0, 50)).all(), "Ganho étnico fora de [0, 50]!"
    assert (df.loc[idx_pcd, "Ganho_PCD_Pos_TAF"].between(0, 149)).all(), "Ganho PCD fora de [0, 149]!"
    assert df.loc[df["Is_Sub_Judice"], "Pos_Geral_Pos_TAF"].isna().all(), "Sub Judice não deve ocupar Pos_Geral_Pos_TAF!"
    assert int(df["Vaga_Imediata_Pos_TAF"].sum()) == 200, "Total de vagas imediatas deve ser 200!"

    df.to_parquet(PARQUET_PATH, index=False)
    print(f"Parquet atualizado: {PARQUET_PATH}")

    # Exportação das 4 planilhas Excel oficiais auditadas
    out_geral = df.loc[idx_geral, [
        "Pos_Geral_Pos_TAF", "Pos_Geral_Pre_TAF", "Ganho_Geral_Pos_TAF",
        "Posição_Geral", "Nome", "Inscrição", "Nota Objetiva",
        "Modalidade_Convocacao_TAF", "Status_TAF", "Modalidade_Vaga_Pos_TAF", "SJ_No_PDF_TAF",
    ]].copy()
    out_geral.columns = [
        "Pos_Geral_Pos_TAF", "Pos_Pre_TAF_1884", "Posicoes_Subidas_TAF",
        "Pos_Objetiva_Geral", "Nome", "Inscricao", "Nota_Objetiva",
        "Modalidade_Convocacao", "Status_TAF", "Enquadramento_200_Vagas", "Marcado_SJ_Adaptacao_PDF",
    ]
    for c in ("Pos_Geral_Pos_TAF", "Pos_Pre_TAF_1884", "Posicoes_Subidas_TAF", "Pos_Objetiva_Geral"):
        out_geral[c] = out_geral[c].astype(int)
    out_geral.to_excel(os.path.join(PASTA_ATUALIZACAO, "Classificacao_Pos_TAF_Geral_Regulares_29_12.xlsx"), index=False)

    out_etn = df.loc[idx_etn, [
        "Pos_Etnico_Pos_TAF", "Nova_Pos_Lista_Etnico_Definitivo", "Ganho_Etnico_Pos_TAF",
        "Pos_Geral_Pos_TAF", "Nome", "Inscrição", "Nota Objetiva",
        "Status_TAF", "Modalidade_Vaga_Pos_TAF",
    ]].copy()
    out_etn.columns = [
        "Pos_Etnico_Pos_TAF", "Pos_Etnico_Anterior", "Posicoes_Subidas_Cota",
        "Pos_Geral_Pos_TAF", "Nome", "Inscricao", "Nota_Objetiva",
        "Status_TAF", "Enquadramento_200_Vagas",
    ]
    for c in ("Pos_Etnico_Pos_TAF", "Pos_Etnico_Anterior", "Posicoes_Subidas_Cota", "Pos_Geral_Pos_TAF"):
        out_etn[c] = out_etn[c].astype(int)
    out_etn.to_excel(os.path.join(PASTA_ATUALIZACAO, "Classificacao_Pos_TAF_Cota_Etnica_29_12.xlsx"), index=False)

    out_pcd = df.loc[idx_pcd, [
        "Pos_PCD_Pos_TAF", "Nova_Pos_Lista_PCD_Definitivo", "Ganho_PCD_Pos_TAF",
        "Pos_Geral_Pos_TAF", "Nome", "Inscrição", "Nota Objetiva",
        "Status_TAF", "Modalidade_Vaga_Pos_TAF",
    ]].copy()
    out_pcd.columns = [
        "Pos_PCD_Pos_TAF", "Pos_PCD_Anterior", "Posicoes_Subidas_PCD",
        "Pos_Geral_Pos_TAF", "Nome", "Inscricao", "Nota_Objetiva",
        "Status_TAF", "Enquadramento_200_Vagas",
    ]
    for c in ("Pos_PCD_Pos_TAF", "Pos_PCD_Anterior", "Posicoes_Subidas_PCD", "Pos_Geral_Pos_TAF"):
        out_pcd[c] = out_pcd[c].astype(int)
    out_pcd.to_excel(os.path.join(PASTA_ATUALIZACAO, "Classificacao_Pos_TAF_Cota_PCD_29_12.xlsx"), index=False)

    # Sub Judice liminares (186 na base + 2 fora da lista objetiva original = 188)
    df_sj_base = df[df["Is_Sub_Judice"]].sort_values(by="Posição_Geral", ascending=True).copy()
    out_sj = df_sj_base[[
        "Posição_Geral", "Nome", "Inscrição", "Nota Objetiva",
        "Modalidade_Concorrencia", "Status_TAF", "Processo_Sub_Judice", "Tipo_Sub_Judice",
    ]].copy()
    out_sj.columns = [
        "Pos_Geral_Objetiva", "Nome", "Inscricao", "Nota_Objetiva",
        "Modalidade", "Status_TAF", "Processo_TJRN", "Tipo_Sub_Judice",
    ]
    extras = df_taf[~df_taf["Inscricao"].isin(set(insc_key))].copy()
    if not extras.empty:
        df_extras = pd.DataFrame({
            "Pos_Geral_Objetiva": [np.nan] * len(extras),
            "Nome": extras["Nome_PDF"].str.replace(r"\s*\(Sub Judice\)\s*$", "", regex=True).values,
            "Inscricao": extras["Inscricao"].values,
            "Nota_Objetiva": [np.nan] * len(extras),
            "Modalidade": ["Fora da Lista Objetiva Original"] * len(extras),
            "Status_TAF": extras["Status_TAF_PDF"].values,
            "Processo_TJRN": ["Consta no Anexo Único (29/12)"] * len(extras),
            "Tipo_Sub_Judice": ["Liminar TAF (Fora da base 18.945)"] * len(extras),
        })
        out_sj = pd.concat([out_sj, df_extras], ignore_index=True)
    out_sj.to_excel(os.path.join(PASTA_ATUALIZACAO, "Resultado_TAF_Sub_Judice_29_12.xlsx"), index=False)

    print("=== RESUMO FINAL AUDITADO ===")
    print(f"Regulares ativos: {len(idx_geral)} (ganho TAF real: {int(df.loc[idx_geral, 'Ganho_Geral_Pos_TAF'].min())}..+{int(df.loc[idx_geral, 'Ganho_Geral_Pos_TAF'].max())})")
    print(f"Ampla >=119 ativos: {len(idx_amp)} (ganho TAF real: {int(df.loc[idx_amp, 'Ganho_Ampla_Pos_TAF'].min())}..+{int(df.loc[idx_amp, 'Ganho_Ampla_Pos_TAF'].max())})")
    print(f"Cotistas Étnicos >=114 ativos: {len(idx_etn)} (ganho TAF real: {int(df.loc[idx_etn, 'Ganho_Etnico_Pos_TAF'].min())}..+{int(df.loc[idx_etn, 'Ganho_Etnico_Pos_TAF'].max())})")
    print(f"Cotistas PCD ativos: {len(idx_pcd)} (ganho TAF real: {int(df.loc[idx_pcd, 'Ganho_PCD_Pos_TAF'].min())}..+{int(df.loc[idx_pcd, 'Ganho_PCD_Pos_TAF'].max())})")
    print(f"Último 140º AC pós-TAF: {int(df.loc[idx_140_ac[-1], 'Posição_Geral'])}º geral ({int(df.loc[idx_140_ac[-1], 'Nota Objetiva'])} pts)")
    print(f"Último 40º Cota Étnica pós-TAF: {int(df.loc[idx_40_etn[-1], 'Nova_Pos_Lista_Etnico_Definitivo'])}º cota ({int(df.loc[idx_40_etn[-1], 'Nota Objetiva'])} pts)")
    print(f"Último 20º PCD pós-TAF: {int(df.loc[idx_20_pcd[-1], 'Nova_Pos_Lista_PCD_Definitivo'])}º PCD ({int(df.loc[idx_20_pcd[-1], 'Nota Objetiva'])} pts)")
    print(f"Sub Judice liminares na base: {int(df['Is_Sub_Judice'].sum())} (+{len(extras)} fora da base = {int(df['Is_Sub_Judice'].sum()) + len(extras)})")
    print("Status_TAF Sub Judice (base):", df.loc[df["Is_Sub_Judice"], "Status_TAF"].value_counts().to_dict())
    print("Vagas imediatas preenchidas:", df["Modalidade_Vaga_Pos_TAF"].value_counts().to_dict())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
