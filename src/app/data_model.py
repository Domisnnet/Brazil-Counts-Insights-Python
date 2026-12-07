from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parents[2] / "data" / "raw" / "estados_ibge.csv"

def load_data() -> pd.DataFrame:
  if not DATA_PATH.exists(): raise FileNotFoundError(f"Arquivo não encontrado: {DATA_PATH}")
  df = pd.read_csv(DATA_PATH)
  df["populacao"] = pd.to_numeric(df["populacao"], errors="coerce")
  df = df.dropna(subset=["populacao"])
  df["populacao_mi"] = df["populacao"] / 1_000_000
  return df

def resumo_por_regiao(df: pd.DataFrame) -> pd.DataFrame: return (
  df.groupby("regiao", as_index=False)["populacao"] .sum() .sort_values("populacao", ascending=False)
)

def kpis(df: pd.DataFrame) -> dict:
  if df.empty: return {}
  maior = df.loc[df["populacao"].idxmax()]
  menor = df.loc[df["populacao"].idxmin()]
  regioes = resumo_por_regiao(df)
  return {
    "total": df["populacao"].sum(),
    "total_mi": df["populacao"].sum() / 1_000_000,
    "maior_estado": maior["estado"],
    "maior_pop": maior["populacao"],
    "menor_estado": menor["estado"],
    "menor_pop": menor["populacao"],
    "regiao_top": regioes.iloc[0]["regiao"],
    "regiao_top_pop": regioes.iloc[0]["populacao"],
    "num_estados": len(df),
    "num_regioes": df["regiao"].nunique()
  }
