# etl.py — Passo 1: Extract (simulado com nomes brasileiros)
# Objetivo: obter uma lista de usuários com id, name e news (vazio)

def extract():
    users = [
        {"id": 1, "name": "João", "news": []},
        {"id": 2, "name": "Maria", "news": []},
        {"id": 3, "name": "Carlos", "news": []},
        {"id": 4, "name": "Ana", "news": []},
        {"id": 5, "name": "Pedro", "news": []},
    ]
    return users

if __name__ == "__main__":
    users = extract()
   
# Passo 2: Transform
def personalize_investment_message(name):
    # Cria uma mensagem personalizada usando o nome do cliente
    return f"{name}, investir com disciplina e planejamento é essencial para garantir um futuro tranquilo."

def transform(users):
    for user in users:
        msg = personalize_investment_message(user["name"])
        user["news"].append(msg)
    return users

if __name__ == "__main__":
    users = extract()        # Passo 1
    users = transform(users) # Passo 2
    print("Transform OK:", users)
    # Passo 3: Load
import pandas as pd
import json

def load_to_csv(users, path="usuarios.csv"):
    # Cria uma tabela simples: id, name, primeira mensagem
    rows = []
    for u in users:
        rows.append({
            "id": u["id"],
            "name": u["name"],
            "news": u["news"][0] if u["news"] else ""
        })
    pd.DataFrame(rows).to_csv(path, index=False)
    print(f"Arquivo CSV salvo em: {path}")

def load_to_json(users, path="usuarios.json"):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(users, f, ensure_ascii=False, indent=2)
    print(f"Arquivo JSON salvo em: {path}")

if __name__ == "__main__":
    users = extract()        # Passo 1
    users = transform(users) # Passo 2
    load_to_csv(users)       # Passo 3 (CSV)
    load_to_json(users)      # Passo 3 (JSON)

