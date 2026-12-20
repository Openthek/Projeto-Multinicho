import json
import datetime
import os

# Configurações
DATA_FILE = "data/investments_data.json"

def update_market_data():
    # Simulação de coleta de dados (Aqui seria integrada com APIs reais de mercado)
    # O agente identifica os 20 investimentos mais realizados
    top_investments = (
        "Os 20 investimentos mais realizados este mês são: "
        "Tesouro Selic, CDB 110% CDI, LCI, LCA, FIIs de Papel, Bitcoin, Ethereum, "
        "Ações de Dividendos, ETFs de S&P 500, Fundos Imobiliários de Tijolo, "
        "Tesouro IPCA, Debêntures Incentivadas, Small Caps, Fundos Multimercados, "
        "ETFs de Ibovespa, Crowdfunding, Previdência Privada, Ações de Crescimento, "
        "Criptoativos de Nicho e Fundos de Ações."
    )

    # Dados atualizados da tabela
    investimentos = [
        {"ativo": "Tesouro Selic", "rendimento": "~0,8% ao mês", "risco": "Baixo", "isencao": "Sim", "garantia": "Governo"},
        {"ativo": "Tesouro IPCA+", "rendimento": "~0,6% + Inflação", "risco": "Baixo", "isencao": "Sim", "garantia": "Governo"},
        {"ativo": "CDB 110% CDI", "rendimento": "~0,88% ao mês", "risco": "Baixo", "isencao": "Não", "garantia": "Sim"},
        {"ativo": "LCI / LCA", "rendimento": "~0,85% ao mês", "risco": "Baixo", "isencao": "Sim", "garantia": "Sim"},
        {"ativo": "FIIs (Papel/Tijolo)", "rendimento": "~0,85% a 1% ao mês", "risco": "Médio", "isencao": "Sim (Dividendos)", "garantia": "Não"},
        {"ativo": "Ações (Blue Chips)", "rendimento": "Variável (Dividendos)", "risco": "Alto", "isencao": "Não", "garantia": "Não"},
        {"ativo": "ETFs (IVVB11 / BOVA11)", "rendimento": "Variável (Mercado)", "risco": "Alto", "isencao": "Não", "garantia": "Não"},
        {"ativo": "Cripto (Bitcoin / ETH)", "rendimento": "Alta Volatilidade", "risco": "Muito Alto", "isencao": "Não", "garantia": "Não"},
        {"ativo": "Debêntures Incentivadas", "rendimento": "~1,2% ao mês", "risco": "Médio", "isencao": "Sim", "garantia": "Não"},
        {"ativo": "Small Caps", "rendimento": "Variável", "risco": "Alto", "isencao": "Não", "garantia": "Não"}
    ]

    data = {
        "tendencias": top_investments,
        "investimentos": investimentos,
        "ultima_atualizacao": datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    }

    # Salva o arquivo
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
    
    print(f"Dados de mercado atualizados com sucesso em {data['ultima_atualizacao']}")

if __name__ == "__main__":
    update_market_data()
