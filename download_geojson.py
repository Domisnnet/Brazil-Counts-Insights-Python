import json
import sys
from pathlib import Path
import requests

GEOJSON_PATH = Path(__file__).resolve().parent / "data" / "raw" / "br_states.geojson"
FONTES = [
  "https://raw.githubusercontent.com/giuliano-macedo/geodata-br-states/main/geojson/br_states.json",

  # Fallback: GeoJSON do IBGE via API pública
  "https://raw.githubusercontent.com/codeforamerica/click_that_hood/master/public/data/brazil-states.geojson",

  # Fallback 2: repo com malha oficial do IBGE
  "https://raw.githubusercontent.com/tbrugz/geodata-br/master/geojson/geojs-100-mun.json"
]

def normalizar_geojson(data: dict) -> dict:
  chaves_sigla = ["sigla", "SIGLA", "uf", "UF", "abbrev", "abbreviation", "codigo", "CD_UF"]
  for feature in data.get("features", []):
    props = feature.get("properties", {})
    sigla = None
    for chave in chaves_sigla:
      if chave in props and props[chave]: sigla = str(props[chave]).upper()
      break
    if sigla and sigla not in ("", "NONE"):
      props["sigla"] = sigla
      props["SIGLA"] = sigla
      feature["properties"] = props
  return data

def baixar_geojson() -> bool:
  if GEOJSON_PATH.exists(): print(f"✅ GeoJSON já existe em: {GEOJSON_PATH}")
  return True
  GEOJSON_PATH.parent.mkdir(parents=True, exist_ok=True)
  for url in FONTES:
    try:
      print(f"⬇️  Tentando baixar: {url}")
      resp = requests.get(url, timeout=30)
      resp.raise_for_status()
      data = resp.json()
      if "features" not in data or len(data["features"]) == 0:
        print(f"⚠️  GeoJSON vazio em {url}, tentando próxima fonte...")
        continue
      data = normalizar_geojson(data)
      with open(GEOJSON_PATH, "w", encoding="utf-8") as f: json.dump(data, f, ensure_ascii=False)
      tamanho_kb = GEOJSON_PATH.stat().st_size / 1024
      print(f"✅ GeoJSON salvo em: {GEOJSON_PATH} ({tamanho_kb:.1f} KB)")
      print(f"   Estados encontrados: {len(data['features'])}")
      return True
    except requests.RequestException as e: print(f"❌ Falha ao baixar {url}: {e}")
    except (ValueError, KeyError) as e: print(f"❌ Erro ao processar JSON de {url}: {e}")
  print("❌ Todas as fontes falharam. Verifique sua conexão.")
  return False

if __name__ == "__main__":
  sucesso = baixar_geojson()
  sys.exit(0 if sucesso else 1)
