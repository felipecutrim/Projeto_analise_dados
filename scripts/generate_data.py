import pandas as pd
import numpy as np
import random
from faker import Faker
from datetime import datetime, timedelta

# Configuração
fake = Faker('pt_BR')
random.seed(42)
np.random.seed(42)

def generate_sales_data(num_records=1000):
    """Gera um dataset fictício de vendas de eletrônicos."""
    
    products = [
        {'id': 1, 'name': 'Smartphone X', 'category': 'Celulares', 'price': 2500.00},
        {'id': 2, 'name': 'Notebook Pro', 'category': 'Informática', 'price': 4500.00},
        {'id': 3, 'name': 'Smart TV 55"', 'category': 'TV e Vídeo', 'price': 3200.00},
        {'id': 4, 'name': 'Fone Bluetooth', 'category': 'Áudio', 'price': 350.00},
        {'id': 5, 'name': 'Tablet Air', 'category': 'Informática', 'price': 1800.00},
        {'id': 6, 'name': 'Console Game Station', 'category': 'Games', 'price': 3800.00},
        {'id': 7, 'name': 'Câmera DSLR', 'category': 'Fotografia', 'price': 5200.00},
        {'id': 8, 'name': 'Smartwatch Fit', 'category': 'Wearables', 'price': 900.00},
    ]
    
    regions = ['Sudeste', 'Sul', 'Nordeste', 'Centro-Oeste', 'Norte']
    payment_methods = ['Cartão de Crédito', 'Pix', 'Boleto', 'Cartão de Débito']
    
    data = []
    
    start_date = datetime(2023, 1, 1)
    end_date = datetime(2023, 12, 31)
    
    for _ in range(num_records):
        product = random.choice(products)
        quantity = random.randint(1, 3)
        region = random.choices(regions, weights=[0.45, 0.20, 0.20, 0.10, 0.05])[0]
        payment = random.choice(payment_methods)
        
        # Data aleatória dentro do ano
        days_diff = (end_date - start_date).days
        random_days = random.randint(0, days_diff)
        sale_date = start_date + timedelta(days=random_days)
        
        # Cliente fictício
        customer_id = random.randint(1000, 5000)
        
        row = {
            'DataVenda': sale_date,
            'IDCliente': customer_id,
            'Produto': product['name'],
            'Categoria': product['category'],
            'PrecoUnitario': product['price'],
            'Quantidade': quantity,
            'ValorTotal': product['price'] * quantity,
            'Regiao': region,
            'MetodoPagamento': payment,
            'CanalVenda': random.choice(['App', 'Site', 'Loja Física'])
        }
        data.append(row)
        
    df = pd.DataFrame(data)
    return df

if __name__ == "__main__":
    print("Gerando dados de vendas...")
    df_sales = generate_sales_data(5000)
    
    output_path = r"C:\Users\User\.gemini\antigravity\scratch\portfolio_data_analysis\data\vendas_eletronicos.csv"
    df_sales.to_csv(output_path, index=False, encoding='utf-8')
    print(f"Dados salvos em: {output_path}")
    print(df_sales.head())
