"""
Módulo de Transformação - Enriquece e processa dados
"""
import pandas as pd
from datetime import datetime
from typing import List, Dict

def calcular_score_financeiro(balance: float, account_limit: float, card_limit: float) -> float:
    """
    Calcula score financeiro do cliente (0-1000)
    """
    total_disponivel = balance + account_limit + card_limit
    return min(round(total_disponivel / 10, 2), 1000)

def extrair_ultimos_digitos_cartao(card_number: str) -> str:
    """
    Extrai últimos 4 dígitos do cartão
    """
    return card_number[-4:] if card_number else "****"

def resumir_features(features: List[Dict]) -> str:
    """
    Cria resumo das features disponíveis
    """
    descricoes = [f["description"] for f in features if "description" in f]
    return ", ".join(descricoes[:3]) + ("..." if len(descricoes) > 3 else "")

def resumir_news(news: List[Dict]) -> str:
    """
    Cria resumo das notícias
    """
    if not news:
        return "Sem novidades"
    return news[0]["description"][:50] + "..." if len(news[0]["description"]) > 50 else news[0]["description"]

def transformar_usuario(usuario: Dict) -> Dict:
    """
    Aplica todas as transformações em um usuário
    """
    return {
        "id_cliente": usuario["id"],
        "nome": usuario["name"],
        "agencia": usuario["account"]["agency"],
        "conta": usuario["account"]["number"],
        "saldo_atual": usuario["account"]["balance"],
        "limite_conta": usuario["account"]["limit"],
        "limite_cartao": usuario["card"]["limit"],
        "total_disponivel": usuario["account"]["balance"] + usuario["account"]["limit"] + usuario["card"]["limit"],
        "score_financeiro": calcular_score_financeiro(
            usuario["account"]["balance"],
            usuario["account"]["limit"],
            usuario["card"]["limit"]
        ),
        "cartao_final": extrair_ultimos_digitos_cartao(usuario["card"]["number"]),
        "features_principais": resumir_features(usuario.get("features", [])),
        "ultima_noticia": resumir_news(usuario.get("news", [])),
        "data_processamento": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "categoria_cliente": "Premium" if usuario["account"]["balance"] > 2000 else "Standard"
    }

def transformar_dados(usuarios: List[Dict]) -> pd.DataFrame:
    """
    Transforma lista de usuários em DataFrame enriquecido
    """
    dados_transformados = [transformar_usuario(u) for u in usuarios]
    return pd.DataFrame(dados_transformados)