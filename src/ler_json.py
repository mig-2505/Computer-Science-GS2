import json

def ler_json(caminho="data/habilidades.json"):
    with open(caminho, 'r', encoding="utf-8") as f:
        return json.load(f)