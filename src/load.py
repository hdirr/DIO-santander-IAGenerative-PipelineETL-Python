"""
Módulo de Carregamento - Salva dados processados
"""
import pandas as pd
import json
import os

def salvar_csv(df: pd.DataFrame, caminho: str = "data/processed/usuarios_enriquecidos.csv"):
    """Salva em CSV"""
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    df.to_csv(caminho, index=False, encoding='utf-8')
    print(f"✅ CSV salvo: {caminho}")

def salvar_json(df: pd.DataFrame, caminho: str = "data/processed/usuarios_enriquecidos.json"):
    """Salva em JSON"""
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    df.to_json(caminho, orient='records', indent=2, force_ascii=False)
    print(f"✅ JSON salvo: {caminho}")

def salvar_excel(df: pd.DataFrame, caminho: str = "data/processed/relatorio_financeiro.xlsx"):
    """Salva em Excel com formatação"""
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    
    with pd.ExcelWriter(caminho, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Clientes', index=False)
        
        # Ajustar largura das colunas
        worksheet = writer.sheets['Clientes']
        for i, col in enumerate(df.columns):
            max_len = max(df[col].astype(str).map(len).max(), len(col)) + 2
            worksheet.column_dimensions[chr(65 + i)].width = min(max_len, 50)
    
    print(f"✅ Excel salvo: {caminho}")