import json

notas = [{"id": 1, "texto": "Revisão de funções", "revisada": False}]

texto_json = json.dumps(notas, ensure_ascii=False, indent=2)  # Python -> texto
de_volta = json.loads(texto_json)                                   # texto -> Python
print(de_volta[0]["texto"])