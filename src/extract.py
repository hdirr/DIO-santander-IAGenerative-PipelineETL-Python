"""
Módulo de Extração - Lê dados da API ou arquivos locais
"""
import json
import os
import requests
from typing import List, Dict, Optional

def extrair_dados_api(usuario_id: int = 1) -> Optional[Dict]:
    """
    Tenta extrair dados da API Santander
    """
    try:
        url = f"https://digitalinnovationone.github.io/santander-dev-week-2023-api/mockup/{usuario_id}.json"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    except:
        print(f"⚠️ API indisponível. Usando dados locais.")
        return None

def extrair_dados_locais(caminho_arquivo: str) -> Dict:
    """
    Extrai dados de arquivo JSON local
    """
    with open(caminho_arquivo, 'r', encoding='utf-8') as f:
        return json.load(f)

def extrair_multiplos_usuarios(quantidade: int = 3) -> List[Dict]:
    """
    Extrai dados de múltiplos usuários (simulados)
    """
    usuarios = []
    
    # Dados simulados baseados no modelo da API
    nomes = ["Devweekerson", "Maria Silva", "João Santos", "Ana Oliveira", "Carlos Souza"]
    
    for i in range(1, quantidade + 1):
        usuario = {
            "id": i,
            "name": random.choice(nomes),
            "account": {
                "id": i,
                "number": f"{random.randint(10,99)}.{random.randint(100000,999999)}-{random.randint(0,9)}",
                "agency": "2030",
                "balance": round(random.uniform(100, 5000), 2),
                "limit": 1000.00
            },
            "card": {
                "id": i,
                "number": f"xxxx xxxx xxxx {random.randint(1000,9999)}",
                "limit": random.choice([1000, 2000, 5000])
            },
            "features": [
                {"id": 1, "description": "PIX"},
                {"id": 2, "description": "Pagar"},
                {"id": 3, "description": "Transferir"}
            ],
            "news": [
                {"id": 1, "description": "Novidade 1 para você!"},
                {"id": 2, "description": "Oferta especial!"}
            ]
        }
        usuarios.append(usuario)
    
    return usuarios