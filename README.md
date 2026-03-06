# 🏦 Santander Dev Week - Projeto ETL

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Pandas](https://img.shields.io/badge/Pandas-2.0-green)
![Status](https://img.shields.io/badge/Status-Concluído-success)

## 📋 Sobre o Projeto
Este projeto implementa um pipeline ETL (Extração, Transformação e Carregamento) utilizando dados da **API Santander Dev Week**. O objetivo é processar informações de clientes, enriquecê-las com métricas financeiras e gerar relatórios em múltiplos formatos.

## 🏗️ Arquitetura do Projeto
📦 santander-devweek-etl
├── 📂 data/ # Dados brutos e processados
├── 📂 src/ # Código fonte modular
│ ├── extract.py # Extração de dados
│ ├── transform.py # Transformações e regras de negócio
│ └── load.py # Carregamento em múltiplos formatos
└── main.py # Orquestrador ETL

## 🔄 Fluxo ETL

### 1️⃣ Extração
- **Fonte Principal**: API Santander Dev Week
- **Fallback**: Dados simulados (caso API indisponível)
- **Formato**: JSON estruturado

### 2️⃣ Transformação
- Cálculo de **score financeiro** (0-1000)
- Classificação de clientes (**Premium/Standard**)
- Resumo de features e notícias
- Enriquecimento com metadados

### 3️⃣ Carregamento
- 📄 **CSV** - Para análise em planilhas
- 📋 **JSON** - Para integração com outros sistemas
- 📊 **Excel** - Relatório formatado

## 📊 Exemplo de Dados Transformados

| nome | saldo | score | categoria | cartão |
|------|-------|-------|-----------|---------|
| Devweekerson | R$ 624,12 | 362.4 | Standard | 1111 |
| Maria Silva | R$ 3.450,00 | 845.0 | Premium | 4321 |

## 🚀 Como Executar

``bash``
# Clone o repositório
git clone https://github.com/hdirr/DIO-santander-IAGenerative-PipelineETL-Python.git

# Instale dependências
pip install -r requirements.txt

# Execute o ETL
python main.py