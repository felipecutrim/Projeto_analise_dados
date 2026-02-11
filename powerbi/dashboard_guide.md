# Guia para Criação do Dashboard no Power BI

## 1. Importação de Dados
1. Abra o Power BI Desktop.
2. Clique em **Obter Dados** -> **Texto/CSV**.
3. Selecione o arquivo gerado em `data/vendas_eletronicos.csv`.
4. Clique em **Transformar Dados** para abrir o Power Query Editor.
5. Verifique os tipos de dados (Data para `DataVenda`, Decimal para valores, Texto para categorias).
6. Clique em **Fechar e Aplicar**.

## 2. Modelagem de Dados e Medidas DAX
Crie uma nova tabela de medidas para organizar seu projeto.

### Medidas Sugeridas:
**Total Vendas:**
```DAX
Total Vendas = SUM('vendas_eletronicos'[ValorTotal])
```

**Ticket Médio:**
```DAX
Ticket Medio = AVERAGE('vendas_eletronicos'[ValorTotal])
```

**Quantidade Vendida:**
```DAX
Qtd Vendida = SUM('vendas_eletronicos'[Quantidade])
```

**Vendas Ano Anterior (SPLY):**
```DAX
Vendas LY = CALCULATE([Total Vendas], SAMEPERIODLASTYEAR('vendas_eletronicos'[DataVenda]))
```

## 3. Visualizações Recomendadas

### Página 1: Visão Geral (Executiva)
- **Cartões (KPIs):** Faturamento Total, Ticket Médio, Total de Pedidos.
- **Gráfico de Linha:** Faturamento por Mês (Eixo X: Mês, Eixo Y: Total Vendas).
- **Gráfico de Barras:** Faturamento por Categoria de Produto.
- **Mapa:** Faturamento por Região.

### Página 2: Detalhes do Produto
- **Matriz:** Detalhamento por Produto, Categoria, Preço Unitário e Quantidade Vendida.
- **Gráfico de Rosca:** Distribuição de Vendas por Método de Pagamento.
- **Filtros (Slicers):** Ano, Mês, Região.

## 4. Publicação
1. Salve o arquivo como `Vendas_Eletronicos_Dashboard.pbix`.
2. Publique no seu workspace do Power BI Service (se tiver conta).
3. Tire prints das telas e salve na pasta `images/` do repositório para adicionar ao README do GitHub.
