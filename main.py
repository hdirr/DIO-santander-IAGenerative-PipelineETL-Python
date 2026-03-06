"""
ETL Completo - Santander Dev Week
"""
from src.extract import extrair_dados_api, extrair_dados_locais, extrair_multiplos_usuarios
from src.transform import transformar_dados
from src.load import salvar_csv, salvar_json, salvar_excel
import pandas as pd

def executar_etl():
    """
    Fluxo completo do ETL
    """
    print("\n" + "="*60)
    print("🏦 SANTANDER DEV WEEK - PROJETO ETL")
    print("="*60)
    
    # 1️⃣ EXTRAÇÃO
    print("\n📥 ETAPA 1: EXTRAÇÃO")
    print("-"*40)
    
    # Tenta API, se falhar usa dados locais simulados
    usuario_api = extrair_dados_api(1)
    
    if usuario_api:
        print("✅ Dados extraídos da API com sucesso!")
        usuarios = [usuario_api]
    else:
        print("📁 Usando dados simulados (fallback)")
        usuarios = extrair_multiplos_usuarios(5)
    
    print(f"📊 Total: {len(usuarios)} cliente(s)")
    
    # 2️⃣ TRANSFORMAÇÃO
    print("\n⚙️ ETAPA 2: TRANSFORMAÇÃO")
    print("-"*40)
    
    df_transformado = transformar_dados(usuarios)
    print("✅ Dados transformados com enriquecimento:")
    print(f"   • Score financeiro calculado")
    print(f"   • Categoria do cliente definida")
    print(f"   • Features e notícias resumidas")
    
    # 3️⃣ CARREGAMENTO
    print("\n📤 ETAPA 3: CARREGAMENTO")
    print("-"*40)
    
    salvar_csv(df_transformado)
    salvar_json(df_transformado)
    salvar_excel(df_transformado)
    
    # 4️⃣ RELATÓRIO
    print("\n📊 RELATÓRIO FINAL")
    print("-"*40)
    print(f"🏦 Clientes processados: {len(df_transformado)}")
    print(f"💰 Saldo total: R$ {df_transformado['saldo_atual'].sum():,.2f}")
    print(f"📈 Score médio: {df_transformado['score_financeiro'].mean():.1f}")
    print(f"⭐ Clientes Premium: {(df_transformado['categoria_cliente'] == 'Premium').sum()}")
    
    print("\n" + "="*60)
    print("✅ ETL CONCLUÍDO COM SUCESSO!")
    print("="*60)
    
    return df_transformado

if __name__ == "__main__":
    df_resultado = executar_etl()
    
    # Mostra preview
    print("\n🔍 Preview dos dados processados:")
    print(df_resultado.head(3).to_string(index=False))