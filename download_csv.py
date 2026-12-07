import pandas as pd
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent / "data" / "raw" / "estados_ibge.csv"
# Fonte: https://www.ibge.gov.br/cidades-e-estados
DADOS = [
  {
    "estado": "São Paulo", "sigla": "SP", "capital": "São Paulo", "regiao": "Sudeste", "populacao": 44411238
  },
  {
    "estado": "Minas Gerais", "sigla": "MG", "capital": "Belo Horizonte", "regiao": "Sudeste", "populacao": 20538718
  },
  {
    "estado": "Rio de Janeiro", "sigla": "RJ", "capital": "Rio de Janeiro", "regiao": "Sudeste", "populacao": 16055174
  },
  {
    "estado": "Bahia", "sigla": "BA", "capital": "Salvador", "regiao": "Nordeste", "populacao": 14141626
  },
  {
    "estado": "Paraná", "sigla": "PR", "capital": "Curitiba", "regiao": "Sul", "populacao": 11443258},
  {
    "estado": "Rio Grande do Sul", "sigla": "RS", "capital": "Porto Alegre", "regiao": "Sul", "populacao": 10882965
  },
  {
    "estado": "Pernambuco", "sigla": "PE", "capital": "Recife", "regiao": "Nordeste", "populacao": 9058931
  },
  {
    "estado": "Ceará", "sigla": "CE", "capital": "Fortaleza", "regiao": "Nordeste", "populacao": 8791688
  },
  {
    "estado": "Pará", "sigla": "PA", "capital": "Belém", "regiao": "Norte", "populacao": 8127132
  },
  {
    "estado": "Santa Catarina", "sigla": "SC", "capital": "Florianópolis", "regiao": "Sul", "populacao": 7610361
  },
  {
    "estado": "Goiás", "sigla": "GO", "capital": "Goiânia", "regiao": "Centro-Oeste", "populacao": 7056495
  },
  {
    "estado": "Maranhão", "sigla": "MA", "capital": "São Luís", "regiao": "Nordeste", "populacao": 6775152
  },
  {
    "estado": "Paraíba", "sigla": "PB", "capital": "João Pessoa", "regiao": "Nordeste", "populacao": 3974687
  },
  {
    "estado": "Espírito Santo", "sigla": "ES", "capital": "Vitória", "regiao": "Sudeste", "populacao": 3833682
  },
  {
    "estado": "Amazonas", "sigla": "AM", "capital": "Manaus", "regiao": "Norte", "populacao": 3941613
  },
  {
    "estado": "Rio Grande do Norte", "sigla": "RN", "capital": "Natal", "regiao": "Nordeste", "populacao": 3302729
  },
  {
    "estado": "Alagoas", "sigla": "AL", "capital": "Maceió", "regiao": "Nordeste", "populacao": 3127683
  },
  {
    "estado": "Piauí", "sigla": "PI", "capital": "Teresina", "regiao": "Nordeste", "populacao": 3269200
  },
  {
    "estado": "Mato Grosso", "sigla": "MT", "capital": "Cuiabá", "regiao": "Centro-Oeste", "populacao": 3658649
  },
  {
    "estado": "Distrito Federal", "sigla": "DF", "capital": "Brasília", "regiao": "Centro-Oeste", "populacao": 2817381
  },
  {
    "estado": "Mato Grosso do Sul", "sigla": "MS", "capital": "Campo Grande", "regiao": "Centro-Oeste", "populacao": 2757013
  },
  {
    "estado": "Sergipe", "sigla": "SE", "capital": "Aracaju", "regiao": "Nordeste", "populacao": 2209558
  },
  {
    "estado": "Rondônia", "sigla": "RO", "capital": "Porto Velho", "regiao": "Norte", "populacao": 1581196
  },
  {
    "estado": "Tocantins", "sigla": "TO", "capital": "Palmas", "regiao": "Norte", "populacao": 1511460
  },
  {
    "estado": "Acre", "sigla": "AC", "capital": "Rio Branco", "regiao": "Norte", "populacao": 830018
  },
  {
    "estado": "Amapá", "sigla": "AP", "capital": "Macapá", "regiao": "Norte", "populacao": 733759
  },
  {
    "estado": "Roraima", "sigla": "RR", "capital": "Boa Vista", "regiao": "Norte", "populacao": 636707
  }
]

def gerar_csv():
  DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
  df = pd.DataFrame(DADOS)
  df.to_csv(DATA_PATH, index=False, encoding="utf-8")
  print(f"✅ CSV gerado com sucesso em: {DATA_PATH}")
  print(f"{len(df)} estados • Total: {df['populacao'].sum() / 1_000_000:.1f} milhões de habitantes")

if __name__ == "__main__": gerar_csv()
