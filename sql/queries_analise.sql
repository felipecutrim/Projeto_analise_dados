-- Criação de Tabelas (DDL) e Consultas de Análise (DML)
-- Este arquivo contém exemplos de queries SQL que poderiam ser usadas em um banco de dados real.
-- O dataset CSV gerado pelo script Python pode ser carregado em tabelas com esta estrutura.

-- 1. Criação da Tabela de Vendas
CREATE TABLE Vendas (
    IDVenda INT PRIMARY KEY,
    DataVenda DATE,
    IDCliente INT,
    Produto VARCHAR(100),
    Categoria VARCHAR(50),
    PrecoUnitario DECIMAL(10, 2),
    Quantidade INT,
    ValorTotal DECIMAL(10, 2),
    Regiao VARCHAR(50),
    MetodoPagamento VARCHAR(50),
    CanalVenda VARCHAR(20)
);

-- 2. Consultas de Análise de Negócio

-- Pergunta 1: Qual o faturamento total por mês?
SELECT 
    strftime('%Y-%m', DataVenda) AS Mes,
    SUM(ValorTotal) AS FaturamentoTotal
FROM Vendas
GROUP BY 1
ORDER BY 1;

-- Pergunta 2: Quais são as categorias de produtos mais vendidas (em valor)?
SELECT 
    Categoria,
    SUM(ValorTotal) AS TotalVendas
FROM Vendas
GROUP BY Categoria
ORDER BY TotalVendas DESC;

-- Pergunta 3: Qual o ticket médio por Região?
SELECT 
    Regiao,
    AVG(ValorTotal) AS TicketMedio
FROM Vendas
GROUP BY Regiao
ORDER BY TicketMedio DESC;

-- Pergunta 4: Qual a performance de vendas por Canal?
SELECT 
    CanalVenda,
    COUNT(*) AS NumeroVendas,
    SUM(ValorTotal) AS TotalVendas
FROM Vendas
GROUP BY CanalVenda;
